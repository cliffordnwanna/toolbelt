"""
Enforce a strict schema on LLM output, with retry-on-parse-failure using a
stricter re-prompt. Adapt the Pydantic model and the LLM call itself to
whatever SDK/provider you're actually using (Anthropic, OpenAI, etc.) —
this shows the pattern, not a finished integration.
"""
import json
from typing import Type, TypeVar

from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)


def call_llm_structured(
    llm_call_fn,  # Callable[[str], str] — takes a prompt, returns raw text
    prompt: str,
    schema: Type[T],
    max_attempts: int = 2,
) -> T:
    """
    llm_call_fn should be your actual SDK call, e.g.:
        lambda p: anthropic_client.messages.create(...).content[0].text
    """
    current_prompt = prompt
    last_error: str | None = None

    for attempt in range(1, max_attempts + 1):
        raw = llm_call_fn(current_prompt)
        try:
            data = json.loads(raw)
            return schema.model_validate(data)
        except (json.JSONDecodeError, ValidationError) as exc:
            last_error = str(exc)
            if attempt == max_attempts:
                break
            # Stricter re-prompt, per the playbook's documented fix
            current_prompt = (
                f"{prompt}\n\n"
                f"Your previous response could not be parsed as valid JSON "
                f"matching the required schema. Error: {last_error}\n"
                f"Respond with ONLY valid JSON matching the schema. "
                f"No prose, no markdown code fences, no explanation."
            )

    raise ValueError(
        f"LLM did not produce valid schema-conforming output after "
        f"{max_attempts} attempts. Last error: {last_error}"
    )


# Example schema — replace with the actual task's shape
class ExampleOutput(BaseModel):
    category: str
    confidence: float
    escalate: bool
