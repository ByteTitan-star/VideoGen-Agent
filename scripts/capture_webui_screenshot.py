"""Capture real WebUI / API screenshots for README documentation."""

from __future__ import annotations

import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEBUI_OUTPUT = ROOT / "docs" / "webui.jpg"
API_OUTPUT = ROOT / "docs" / "api.jpg"
WEBUI_PORT = int(os.getenv("VGA_WEBUI_PORT", "8502"))
API_PORT = int(os.getenv("VGA_API_PORT", "8088"))


def wait_for_server(url: str, timeout_seconds: int = 120) -> None:
    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=3) as response:
                if response.status < 500:
                    return
        except (urllib.error.URLError, TimeoutError):
            time.sleep(1)
    raise RuntimeError(f"Server did not become ready at {url}")


def terminate(proc: subprocess.Popen) -> None:
    proc.terminate()
    try:
        proc.wait(timeout=15)
    except subprocess.TimeoutExpired:
        proc.kill()


def capture_webui() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)
    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(ROOT / "webui" / "Main.py"),
        "--server.address=127.0.0.1",
        f"--server.port={WEBUI_PORT}",
        "--browser.gatherUsageStats=False",
        "--logger.hideWelcomeMessage=True",
        "--server.showEmailPrompt=False",
        "--server.enableCORS=true",
        "--client.toolbarMode=minimal",
    ]
    proc = subprocess.Popen(
        command,
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    url = f"http://127.0.0.1:{WEBUI_PORT}"
    try:
        wait_for_server(url)
        time.sleep(6)

        from playwright.sync_api import sync_playwright

        WEBUI_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1600, "height": 1100})
            # Mark the one-time onboarding tour done before the first paint.
            page.add_init_script(
                """
                (() => {
                  const keys = [
                    'vga-onboarding-v1',
                    'streamlit-tour-vga-onboarding-v1',
                    'stTour-vga-onboarding-v1',
                  ];
                  for (const key of keys) {
                    localStorage.setItem(key, 'true');
                  }
                })();
                """
            )
            page.goto(url, wait_until="domcontentloaded", timeout=120_000)
            page.wait_for_selector("text=VideoGen-Agent", timeout=120_000)
            page.wait_for_timeout(8000)
            # Dismiss leftover tour UI if it still appears.
            for _ in range(4):
                done = page.locator(
                    "button:has-text('完成'), button:has-text('Done'), "
                    ".driver-popover-next-btn, .driver-popover-done-btn"
                )
                if done.count() == 0:
                    break
                try:
                    done.first.click(timeout=1500)
                    page.wait_for_timeout(800)
                except Exception:
                    break
            page.evaluate(
                """() => {
                    document.querySelectorAll(
                      '.driver-overlay, .driver-popover, .driver-active-element'
                    ).forEach((el) => el.remove());
                    window.scrollTo(0, 0);
                    document.querySelectorAll('*').forEach((el) => {
                      if (el.scrollTop) el.scrollTop = 0;
                    });
                }"""
            )
            page.wait_for_timeout(1500)
            # Prefer the branded top bar in frame if the pipeline heading is present.
            try:
                page.get_by_text("Agent", exact=False).first.scroll_into_view_if_needed(
                    timeout=3000
                )
            except Exception:
                pass
            page.wait_for_timeout(500)
            page.screenshot(
                path=str(WEBUI_OUTPUT),
                full_page=False,
                type="jpeg",
                quality=90,
                timeout=60_000,
            )
            browser.close()
        print(f"captured {WEBUI_OUTPUT}")
    finally:
        terminate(proc)


def capture_api() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)

    command = [
        sys.executable,
        "-m",
        "uvicorn",
        "app.asgi:app",
        "--host",
        "127.0.0.1",
        "--port",
        str(API_PORT),
        "--log-level",
        "warning",
    ]
    proc = subprocess.Popen(
        command,
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    docs_url = f"http://127.0.0.1:{API_PORT}/docs"
    try:
        wait_for_server(docs_url, timeout_seconds=180)
        time.sleep(3)

        from playwright.sync_api import sync_playwright

        API_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1280, "height": 1600})
            page.goto(docs_url, wait_until="networkidle", timeout=120_000)
            page.wait_for_timeout(2500)
            page.screenshot(
                path=str(API_OUTPUT),
                full_page=False,
                type="jpeg",
                quality=90,
                timeout=60_000,
            )
            browser.close()
        print(f"captured {API_OUTPUT}")
    finally:
        terminate(proc)


def main() -> None:
    target = (sys.argv[1] if len(sys.argv) > 1 else "all").lower()
    if target in {"all", "webui"}:
        capture_webui()
    if target in {"all", "api"}:
        capture_api()


if __name__ == "__main__":
    main()
