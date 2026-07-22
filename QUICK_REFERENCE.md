# Quick Reference Card

## If... then...

| If you're... | Then... |
|---|---|
| Just starting, task is ambiguous | `PROMPTS.md` → "Task is ambiguous". State your interpretation out loud in 1 sentence. Move on. |
| Just starting, task is clear | `PROMPTS.md` → "Task is clear — scope it". State what you'll build and explicitly cut. Move on. |
| About to write code, no shape yet | `PROMPTS.md` → "Before writing code". Get 2-4 pieces and a build order. Don't over-plan. |
| AI just generated a non-trivial chunk | `PROMPTS.md` → "After AI generates a chunk". Do this before building on top of it. |
| Something broke | `PROMPTS.md` → "Something broke". State the symptom, not your guess at the cause. |
| Task involves an LLM-powered feature | `snippets/structured_llm_call.py` + `PROMPTS.md` → "harden the prompt" before freehand prompting. |
| Task involves an agent/tool-calling loop | `snippets/act_or_escalate_agent.py` — don't let the model have a silent "guess" path. |
| Task involves automating something risky/high-stakes | `snippets/doer_watcher.py` — separate the action from the safety check. |
| You've written ~40 min and nothing runs yet | STOP. Cut scope out loud, right now. Get *something* running over adding *more*. |
| Everything "looks fine" and you haven't corrected anything | That's a signal, not a win — look harder. `PROMPTS.md` → "quick self-check". |
| ~10 min left | Stop building new things. Run it once end-to-end, on camera. Fix only what's clearly broken. |
| ~5 min left | Go through `docs/SUBMISSION_CHECKLIST.md`. Fill README for real (`PROMPTS.md` → "write the README"). |
| ~2 min left | Commit, push, say your wrap-up out loud even if it's short. Never skip the wrap-up entirely. |

## The five things being watched for

1. Am I narrating, or silent? (>2 min silent is a red flag)
2. Have I caught/corrected the AI at least once?
3. Does anything actually run right now — not "should work"?
4. Did I state my scope decision out loud?
5. Am I about to run out of time with nothing pushed?

## The one habit that matters most

After the AI generates something non-trivial, say one sentence about what
you're not sure of before moving on.

## Files in this folder

| File | When |
|---|---|
| `CLAUDE.md` / `.cursorrules` | Auto-loaded. Never touched directly. |
| `MASTER_PROMPT.md` | Paste once, only if your tool has no auto-load. |
| `PROMPTS.md` | Grab the matching block per the table above. |
| `skills/*.md` | Pre-read tonight, not opened live. |
| `snippets/*.py` | Copy/adapt when the task needs that pattern. |
| `docs/AI_LOG.md` | Write to it as things happen. |
| `docs/SUBMISSION_CHECKLIST.md` | Last 3-5 minutes. |
