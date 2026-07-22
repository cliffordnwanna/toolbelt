"""
Minimal "act or escalate, never guess" agent scaffold. The escalation path
is a first-class function, not a fallback string the model can choose to
skip.
"""
from dataclasses import dataclass
from typing import Callable


@dataclass
class EscalationNeeded(Exception):
    reason: str


class Agent:
    """
    Every registered action must either:
      (a) succeed and return a real result, or
      (b) raise EscalationNeeded with a specific reason.
    There is no third path where the agent guesses. This is enforced here
    in code, not just requested in a prompt — architecture beats
    instructions for anything safety-critical.
    """

    def __init__(self):
        self._tools: dict[str, Callable] = {}

    def register_tool(self, name: str, fn: Callable):
        self._tools[name] = fn

    def run(self, tool_name: str, *args, **kwargs):
        if tool_name not in self._tools:
            # Unknown tool is itself an escalation case, not a guess
            raise EscalationNeeded(f"No tool registered for '{tool_name}'")

        try:
            return {"status": "done", "result": self._tools[tool_name](*args, **kwargs)}
        except EscalationNeeded:
            raise
        except Exception as exc:
            # Any unexpected failure escalates rather than the agent
            # improvising a workaround
            raise EscalationNeeded(f"Tool '{tool_name}' failed: {exc}")


def ask_human_for_help(reason: str) -> dict:
    """
    Stub for the demo — in the real thing this would post to Slack, open a
    ticket, etc. The point is this is a literal function call, on equal
    footing with any other tool, not implicit behavior.
    """
    print(f"[ESCALATION] {reason}")
    return {"status": "escalated", "reason": reason}


# Example usage:
#
# agent = Agent()
# agent.register_tool("get_balance", lambda user_id: 1042.50)
#
# try:
#     result = agent.run("get_balance", user_id="abc123")
# except EscalationNeeded as e:
#     result = ask_human_for_help(e.reason)
