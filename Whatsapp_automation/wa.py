"""Optional WhatsApp automation adapter with explicit send confirmation."""

from __future__ import annotations

import os
import time
from datetime import datetime, timedelta
from pathlib import Path

import pywhatkit as kit

from TextToSpeech.Fast_DF_TTS import speak
from core.tool_policy import authorize_tool

RUNTIME_INPUT = Path(".runtime") / "input.txt"
RECIPIENT = os.getenv("GANDALF_WHATSAPP_RECIPIENT", "")
ALLOW_SEND = os.getenv("GANDALF_ALLOW_WHATSAPP_SEND", "false").lower() == "true"


def _read_input() -> str:
    try:
        return RUNTIME_INPUT.read_text(encoding="utf-8").strip().lower()
    except FileNotFoundError:
        return ""


def _clear_input() -> None:
    RUNTIME_INPUT.parent.mkdir(parents=True, exist_ok=True)
    RUNTIME_INPUT.write_text("", encoding="utf-8")


def _wait_for_confirmation(timeout: float = 60.0) -> bool:
    """Require an explicit voice confirmation before scheduling an external message."""
    _clear_input()
    speak("Say confirm send to send the message, or cancel to discard it.")
    deadline = time.monotonic() + timeout
    previous = ""
    while time.monotonic() < deadline:
        current = _read_input()
        if current and current != previous:
            previous = current
            if current == "confirm send":
                return authorize_tool("send_whatsapp", confirmed=True)
            if current in {"cancel", "cancel send"}:
                return False
        time.sleep(0.15)
    speak("Confirmation timed out. The message was not sent.")
    return False


def send_msg_wa() -> bool:
    """Send only when configured, enabled, and explicitly confirmed by voice."""
    if not ALLOW_SEND:
        speak("WhatsApp sending is disabled. Enable GANDALF_ALLOW_WHATSAPP_SEND to use it.")
        return False
    if not RECIPIENT:
        speak("WhatsApp is not configured. Set GANDALF_WHATSAPP_RECIPIENT first.")
        return False

    speak("Who do you want to send the message to?")
    previous = ""
    while True:
        current = _read_input()
        if current and current != previous:
            previous = current
            if current.startswith(("send to", "send tu")):
                speak("What is the message?")
                _clear_input()
                break
        time.sleep(0.15)

    previous = ""
    while True:
        current = _read_input()
        if current and current != previous:
            previous = current
            if current.startswith("message is"):
                message = current.replace("message is", "", 1).strip()
                if not message:
                    speak("The message is empty.")
                    return False
                speak(f"Message draft: {message}")
                if not _wait_for_confirmation():
                    speak("Message cancelled. Nothing was sent.")
                    return False
                try:
                    scheduled = datetime.now() + timedelta(minutes=1)
                    kit.sendwhatmsg(RECIPIENT, message, scheduled.hour, scheduled.minute)
                    speak("Message scheduled successfully.")
                    return True
                except Exception as exc:
                    print(f"WhatsApp automation error: {exc}")
                    speak("I couldn't schedule the WhatsApp message.")
                    return False
        time.sleep(0.15)
