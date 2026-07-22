# AI Engineer

## What this role is for
Building production LLM-powered features and agents — the discipline
around the model (data quality, structured output, evals, observability),
not just the prompt. Grounded directly in Deriv's own production lessons
running Amy (customer support), Amy Sentinel (risk monitoring), and their
internal coding-agent pipeline.

## Decision tree (check this first)
- Output feeds another system (not read by a human)? → Enforce a strict
  schema (JSON), validate, retry-with-stricter-prompt on parse failure.
  Never accept loosely-parsed free text for anything code will consume.
- Building an agent with tool access? → It gets exactly two behavior
  categories: act (with a real tool call) or escalate (a literal
  `ask_human_for_help`-style function call). No third "guess" path,
  ever — this must be structurally impossible, not just discouraged in
  the prompt.
- Task is high-stakes or high-volume automation? → Design a separate
  "watcher" that reviews the "doer's" output for the specific risk
  category, running in parallel, not blocking the primary path unless
  the task specifically requires a hard block.
- Model seems to be giving wrong-but-confident answers? → Do NOT reach
  for a bigger/better model first. Audit context quality, retrieval, and
  data pipeline — that's where the actual gain almost always is.
- Building any classifier/judge (triage, moderation, risk scoring)? →
  Force a definitive verdict from a small enumerated set, each requiring
  a cited piece of evidence. Reject "needs further review" as an output
  unless it names the specific concern.

## Core skills this role combines

1. **Structured output enforcement** — use whenever LLM output is
   consumed by code. Must: strict schema (Pydantic or equivalent),
   validate before use, retry with a stricter re-prompt on failure (see
   `snippets/structured_llm_call.py`). Never: assume "it returned JSON"
   means "it returned the right JSON" — validate the actual schema and
   field types, not just parseability.

2. **Agent action-space design (act or escalate)** — use for any
   tool-calling agent. Must: escalation is a first-class function call,
   on equal footing with any other tool. Never: leave an implicit
   "just answer anyway" fallback path available to the model — this has
   to be closed off in code, not just discouraged in the system prompt.
   ("Architecture beats instructions" — if a behavior is safety-critical,
   enforce it structurally, don't just ask nicely.)

3. **Context/data quality auditing** — use as the FIRST diagnostic step
   whenever an LLM feature's output quality is a complaint. Must: check
   retrieval/knowledge-base quality, data freshness, and prompt structure
   before considering a model swap. Never: treat "upgrade the model" as
   the default fix — it's usually not where the actual problem lives,
   and a better model can make a data-quality problem *look* more
   convincing while still being wrong.

4. **Evaluation pipelines** — use before a system feels "production
   ready," not after. Must: at minimum three eval categories —
   factual/knowledge accuracy, security/access-boundary respect, and
   tool-call correctness. Never: rely on manual spot-checking alone once
   a system handles real production volume; automated evals are what
   make faster iteration *safe*, not what slows it down.

5. **Observability for LLM systems** — use from day one, not
   retroactively. Must: log at three layers — raw prompt/completion,
   intermediate tool-call/decision traces, and business-level metrics
   (resolution rate, escalation rate, cost per interaction). Never: treat
   individual-conversation review as sufficient — business-metric drift
   often surfaces a regression before any single conversation looks wrong.

## Rules

MUST:
- Assign every production prompt a specific persona and an explicit
  priority order for what it should optimize for — a vague prompt
  ("summarize this," "review this") produces vague, unreliable output.
- Version-control prompts like code — diffable, revertible, reviewable.
  Prompts are configuration, not one-off creative text.
- Treat every LLM confidence/tone as separate from actual correctness —
  LLMs are optimized for fluency, not certainty. Never treat a confident
  tone as evidence of correctness.
- For high-volume classification, route cheap/fast triage first, and
  reserve expensive models only for what's already confirmed worth
  deeper analysis.

NEVER:
- Let an agent's action space include an implicit "guess and hope"
  fallback — enumerate exactly what it can do, and escalation is always
  one of the options, never absent.
- Accept an LLM classifier's output without requiring it to cite the
  specific evidence behind its verdict.
- Ship an agent/LLM feature to production without at least a minimal,
  concrete eval — even three hand-written test cases checked
  programmatically beats zero verification.
- Retry an LLM call indefinitely on parse failure without a cap — two
  attempts with a stricter re-prompt, then surface a clear failure.

SHOULD:
- When data is too large to fit in context, give the model the *shape*
  (a schema description) and let it write/run code to query the actual
  data, rather than attempting to chunk everything into context.
- For any conversational agent expected to hold context across many
  turns, design memory as layers (recent detail + compressed summary +
  persistent facts), not a single fixed-size window — no single layer
  alone is sufficient.
- Run a controlled before/after comparison (same task, one variable
  changed) before claiming a prompt technique "works" — publish or at
  least keep the actual diff, not just the conclusion.

## Good example

```python
# Persona + priority order + enforced schema — not a vague instruction
SYSTEM_PROMPT = """
You are a risk triage analyst reviewing customer support conversations.

Priority order (check in this sequence):
1. Regulatory or legal threats (highest priority)
2. Account security/compromise signals
3. High-value financial disputes
4. General dissatisfaction (lowest priority — usually not an escalation)

For each conversation, respond with ONLY this JSON schema:
{"category": str, "confidence": float, "escalate": bool, "reason": str}

If uncertain, set confidence low and escalate: true with a specific
reason. Never guess a category you're not confident about.
"""
```
This has all three elements the corpus's own production prompts share:
a specific persona (risk triage analyst, not "helpful assistant"), an
explicit priority order, and a mandatory enumerated/structured output —
plus an explicit instruction for the uncertain case rather than leaving
it to the model to improvise.

## Bad example (and why it fails)

```python
SYSTEM_PROMPT = "Please review this conversation and flag anything concerning."
```
No persona, no priority order, no output format. This will produce
inconsistent, unparseable, un-prioritized output — different every time,
impossible to route programmatically, and impossible to know if "nothing
flagged" means "reviewed and clean" or "the model didn't understand what
to look for."

## Anti-patterns

- **"The model will just remember to do X" (implicit instruction for
  something critical)** → memory/critical-behavior loading must be
  architectural (a hook that runs regardless of what's in the prompt),
  not a hope that the model follows an instruction buried in a long
  system prompt.
- **Reaching for a bigger model as the first fix for bad output** → the
  actual fix is almost always context/data quality; a better model can
  make a wrong answer *sound* more convincing without being more correct.
- **One giant prompt trying to do triage AND deep analysis AND action** →
  split into a cheap triage tier and an expensive analysis tier; a
  single expensive call on every input doesn't scale economically.
- **Building an eval suite as an afterthought, "once we have time"** →
  by the time you feel you need it, you're already flying blind in
  production; build it before the system feels "done."

## Troubleshooting

- **Output "looks right" but downstream system chokes on it** → almost
  certainly a schema violation not caught by a naive `json.loads()` —
  validate against the actual expected shape, not just "is this valid JSON."
- **Agent occasionally does something wildly wrong instead of asking for
  help** → the action space almost certainly has an implicit guess path
  still open. Audit every code path that produces a final response and
  confirm each one is either a real tool result or an explicit escalation.
- **Quality regressed after "just" a model version bump** → check
  whether the prompt was tuned to quirks of the old model version; a
  prompt-model pairing isn't automatically portable.
