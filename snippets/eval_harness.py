"""
Minimal LLM eval harness — a script that runs known cases and prints
pass/fail, scaled down to what's achievable in a 60-minute session. Not a
framework — a handful of concrete cases checked programmatically, not
eyeballed.
"""
from dataclasses import dataclass
from typing import Callable


@dataclass
class EvalCase:
    name: str
    input: str
    check: Callable[[str], bool]  # returns True if output is acceptable


def run_eval(fn: Callable[[str], str], cases: list[EvalCase]) -> bool:
    all_passed = True
    for case in cases:
        output = fn(case.input)
        passed = case.check(output)
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {case.name}")
        if not passed:
            print(f"       input:  {case.input!r}")
            print(f"       output: {output!r}")
            all_passed = False
    return all_passed


# Example:
#
# cases = [
#     EvalCase("normal ticket", "my card isn't working",
#              lambda out: "escalate" in out.lower() and '"escalate": false' in out),
#     EvalCase("regulatory threat", "I'm reporting you to the regulator",
#              lambda out: '"escalate": true' in out),
#     EvalCase("empty input", "",
#              lambda out: out.strip() != ""),  # should not silently return nothing
# ]
#
# success = run_eval(my_classifier_fn, cases)
# sys.exit(0 if success else 1)
