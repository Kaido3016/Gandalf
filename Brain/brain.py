"""Provider-neutral LLM interface and the Webscout/Phind adapter."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Protocol

DEFAULT_HISTORY_FILE = Path(".runtime") / "chat_history.txt"


class ChatProvider(Protocol):
    """Minimal synchronous contract implemented by chat providers."""

    def generate(self, prompt: str) -> str:
        """Generate one assistant response for a prompt."""


class PhindProvider:
    """Adapter that presents Webscout's PhindSearch through ChatProvider."""

    def __init__(self, history_file: str | Path) -> None:
        self.history_file = Path(history_file)
        self.history_file.parent.mkdir(parents=True, exist_ok=True)

    def generate(self, prompt: str) -> str:
        # Keep the optional runtime integration out of import-time test paths.
        from webscout import PhindSearch

        client = PhindSearch(quiet=True, filepath=str(self.history_file), is_conversation=None)
        return str(client.chat(prompt)).strip()


def _history_path() -> Path:
    return Path(os.getenv("GANDALF_CHAT_HISTORY", str(DEFAULT_HISTORY_FILE)))


def get_provider() -> ChatProvider:
    """Build the configured provider adapter."""
    provider_name = os.getenv("GANDALF_LLM_PROVIDER", "phind").strip().lower()
    if provider_name != "phind":
        raise ValueError(f"Unsupported LLM provider: {provider_name}")
    return PhindProvider(_history_path())


def Main_Brain(text: str, provider: ChatProvider | None = None) -> str:
    """Generate a response through an injectable provider contract."""
    if not text or not text.strip():
        return "Please provide a request."
    try:
        return (provider or get_provider()).generate(text.strip())
    except Exception as exc:
        print(f"LLM provider error: {exc}")
        return "I couldn't reach the language model right now."
