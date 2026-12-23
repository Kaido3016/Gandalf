from core.tool_policy import TOOL_DEFINITIONS, ToolRisk, authorize_tool


def test_unknown_tools_are_denied():
    assert not authorize_tool("run_arbitrary_command")


def test_destructive_tools_require_confirmation():
    assert not authorize_tool("close_window")
    assert authorize_tool("close_window", confirmed=True)
    assert TOOL_DEFINITIONS["close_window"].risk is ToolRisk.DESTRUCTIVE


def test_low_risk_allowlisted_tool_does_not_need_confirmation():
    assert authorize_tool("open_app")
