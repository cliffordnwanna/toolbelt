# Snippet Library

Pre-written, already-thought-through boilerplate — reuse and adapt rather
than asking the AI to generate these from scratch. That's time saved, and
narrating "I'm starting from a pattern I already had, adapting it for
this" out loud is itself a legitimate, honest thing to say on camera.

| File | Use when |
|---|---|
| `retry_wrapper.py` | Any call to something that can fail transiently (API, network) but shouldn't retry forever on permanent errors |
| `structured_llm_call.py` | Any LLM call whose output feeds code (not just displayed to a human) — enforces schema + retry-on-parse-failure |
| `act_or_escalate_agent.py` | Task involves an agent/tool-calling loop — enforces "act or escalate, never guess" structurally |
| `doer_watcher.py` | Task involves any high-stakes automation that needs a separate safety check without slowing the main path |
| `api_scaffold.py` | Task needs an HTTP API (FastAPI) rather than a CLI |
| `cli_scaffold.py` | Task doesn't need a UI — fastest path to something runnable/demoable |
| `eval_harness.py` | Task involves an LLM feature and you have time to add even a minimal correctness check |

All snippets are intentionally thin and adapt-in-place — read them, delete
what doesn't apply, extend what does. They exist to save the 5-10 minutes
of boilerplate typing, not to be used unmodified.
