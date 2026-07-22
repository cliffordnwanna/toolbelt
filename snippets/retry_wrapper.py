"""
Retry wrapper distinguishing transient failures (retry with backoff) from
permanent ones (fail fast) — not every failure should retry. Adapt
PERMANENT_ERRORS to whatever the actual task's failure modes are; don't
leave this generic if the task gives you specifics.
"""
import time
from typing import Callable, TypeVar

T = TypeVar("T")

# Exceptions that mean "this will never succeed no matter how many times
# you retry" — fail immediately, don't waste the clock retrying these.
PERMANENT_ERRORS = (ValueError, KeyError, TypeError)


def call_with_retry(
    fn: Callable[[], T],
    max_attempts: int = 3,
    base_delay_seconds: float = 0.5,
) -> T:
    last_exc: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except PERMANENT_ERRORS:
            raise  # don't retry things that are legitimately not transient
        except Exception as exc:  # transient: network, rate limit, timeout
            last_exc = exc
            if attempt == max_attempts:
                break
            time.sleep(base_delay_seconds * (2 ** (attempt - 1)))
    raise RuntimeError(f"Failed after {max_attempts} attempts") from last_exc
