"""
Doer/Watcher split — a common safe-automation pattern. The watcher runs
independently and never blocks or slows the doer's primary output; it's a
parallel safety check, not a gate in the critical path (unless the task
specifically calls for blocking, which is a decision worth narrating out
loud, not defaulting into).
"""
from dataclasses import dataclass
from typing import Callable


@dataclass
class WatcherVerdict:
    flagged: bool
    reason: str | None = None


def run_doer_watcher(
    doer_fn: Callable[[str], str],
    watcher_fn: Callable[[str], WatcherVerdict],
    user_input: str,
) -> dict:
    """
    doer_fn: produces the actual response (fast path, what the user sees)
    watcher_fn: independently reviews the doer's output for a specific risk
                category — narrow scope, not "redo the doer's job"
    """
    draft = doer_fn(user_input)
    verdict = watcher_fn(draft)

    return {
        "response": draft,
        "watcher_flagged": verdict.flagged,
        "watcher_reason": verdict.reason,
    }


# Example:
#
# def doer(text: str) -> str:
#     return call_llm(f"Respond helpfully to: {text}")
#
# def watcher(draft_response: str) -> WatcherVerdict:
#     risk_check = call_llm(
#         f"Does this response contain a legal/regulatory risk signal? "
#         f"Answer JSON: {{flagged: bool, reason: str|null}}\n\n{draft_response}"
#     )
#     data = json.loads(risk_check)
#     return WatcherVerdict(flagged=data["flagged"], reason=data.get("reason"))
