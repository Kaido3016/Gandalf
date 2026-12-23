"""Typed authorization policy for desktop tools."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ToolRisk(str, Enum):
    LOW = "low"
    DESTRUCTIVE = "destructive"
    EXTERNAL = "external"


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    risk: ToolRisk
    requires_confirmation: bool = False


TOOL_DEFINITIONS = {
    "open_app": ToolDefinition("open_app", ToolRisk.LOW),
    "close_window": ToolDefinition("close_window", ToolRisk.DESTRUCTIVE, True),
    "send_whatsapp": ToolDefinition("send_whatsapp", ToolRisk.EXTERNAL, True),
}


def authorize_tool(name: str, *, confirmed: bool = False) -> bool:
    """Deny unknown tools and require explicit confirmation for sensitive actions."""
    definition = TOOL_DEFINITIONS.get(name)
    return bool(definition and (not definition.requires_confirmation or confirmed))
