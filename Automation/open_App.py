"""Allowlisted Windows application launcher."""

from __future__ import annotations

import subprocess

from core.tool_policy import authorize_tool

APPLICATION_ALLOWLIST = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "calc": "calc.exe",
    "paint": "mspaint.exe",
    "mspaint": "mspaint.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "chrome": "chrome.exe",
    "edge": "msedge.exe",
    "visual studio code": "code",
    "vscode": "code",
}


def open_App(text: str) -> bool:
    """Launch an allowlisted application without shell interpretation."""
    target = " ".join(text.strip().lower().split())
    executable = APPLICATION_ALLOWLIST.get(target)
    if not executable or not authorize_tool("open_app"):
        return False
    try:
        subprocess.Popen([executable], shell=False)
        return True
    except OSError as exc:
        print(f"Application launch error: {exc}")
        return False
