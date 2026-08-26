"""Capture a real WebUI screenshot for README documentation."""

from __future__ import annotations

import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs" / "webui.jpg"
PORT = int(os.getenv("VGA_WEBUI_PORT", "8502"))


def wait_for_server(url: str, timeout_seconds: int = 120) -> None:
    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=3) as response:
                if response.status < 500:
                    return
        except (urllib.error.URLError, TimeoutError):
            time.sleep(1)
    raise RuntimeError(f"Streamlit did not become ready at {url}")


def main() -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT)

    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(ROOT / "webui" / "Main.py"),
        "--server.address=127.0.0.1",
        f"--server.port={PORT}",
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

    url = f"http://127.0.0.1:{PORT}"
    try:
        wait_for_server(url)
        time.sleep(8)

        from playwright.sync_api import sync_playwright

        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.goto(url, wait_until="networkidle", timeout=120_000)
            page.wait_for_timeout(5000)
            page.screenshot(path=str(OUTPUT), full_page=True, type="jpeg", quality=90)
            browser.close()
        print(f"captured {OUTPUT}")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=15)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    main()
