#!/usr/bin/env python3
"""Backward-compatible entrypoint. Prefer ``vga_agent.py`` for new integrations."""

from __future__ import annotations

import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).with_name("vga_agent.py")), run_name="__main__")
