# Prompts — grab the one that matches where you are, paste, fill `{{}}`, go

## Task is ambiguous (first 5 min)
```
This task description is ambiguous on one or more points: {{quote the
ambiguous part}}.

I have {{minutes}} minutes total. Help me:

1. List the 2-3 plausible interpretations of the ambiguous part.
2. For each, what would I build differently?
3. Which interpretation is most likely intended, given {{any context clues}},
   and why?
4. Give me one sentence I can say out loud to state my interpretation and
   move on, rather than getting stuck deliberating.
```

## Task is clear — scope it (first 5-10 min)
```
Given this task and a hard 60-minute limit (already partly spent reading
and setting up), help me identify:

1. The smallest version of this that is genuinely working end-to-end
2. 2-3 things a fuller solution would include that I should explicitly
   skip, with one-line reasons
3. Any part of this that's a trap — likely to eat disproportionate time
   relative to how much it matters for demonstrating the core idea
```

## Before writing code — get a shape
```
I'm building: {{one-sentence description of the scoped task}}

Constraints: {{time remaining}}, {{language/stack}}, {{anything the task
mandates}}.

Propose the smallest architecture that satisfies this:

1. What are the 2-4 core pieces (files/modules/functions), and what does
   each one own?
2. What's the one thing most likely to break or take longer than expected?
3. What's the build order that gets me to something runnable fastest?

Keep it to a short list, not a document.
```

## After AI generates a chunk — fast gut-check
```
Before I build anything else on top of this, quickly check the code you
just wrote:

- Does it actually do what I asked, or did you make an assumption I didn't
  state (about data shape, a default value, an error case)?
- Is there anything here you're not fully confident about?
- If I ran this right now, what's the most likely thing that would break?

One or two sentences is enough — fast gut-check, not a full audit.
```

## Something broke
```
This is failing. Here's what I observe, not what I think is causing it:

- What I did: {{exact action}}
- What I expected: {{expected result}}
- What actually happened: {{actual output/error, pasted verbatim}}

Relevant code/context: {{paste the specific file or function involved}}

Don't assume the first hypothesis is right — ask me for any additional
output you need before proposing a fix. Explain in one sentence *why* this
was happening so I can verify before I accept the fix.
```

## Any time — quick self-check before accepting AI output
```
Review the code you just wrote as if you were a skeptical senior engineer
seeing it for the first time. Specifically check:

1. Does it handle the actual inputs/edge cases, or only the happy path?
2. Any assumptions about data shape, naming, or environment not verified
   against what actually exists in this project?
3. Dead code, unused imports, leftover debug output?
4. Would this pass if I ran it right now, or does it depend on something
   not yet in place?

Be specific and critical — don't just say "looks good."
```

## Task involves an LLM feature — harden the prompt
```
I'm writing a production prompt for: {{what this prompt's output will be
used for}}.

Help me turn this into a strong prompt by making sure it has:

1. A specific persona/role, not a generic "you are a helpful assistant."
2. An explicit priority order if there are multiple things to check.
3. A strict, enumerated output format if consumed by code — specify the
   exact schema, and what to do if input doesn't cleanly fit it.
4. Explicit handling of the uncertain case.

Draft the prompt, then show me before/after so I can explain the
difference out loud.
```

## Task involves an LLM feature — add a minimal check
```
I've built an LLM-powered feature: {{what it does}}. I have ~{{minutes}}
minutes left. Help me add the smallest possible verification that it's not
just fluent but actually correct:

1. Give me 3-5 concrete test inputs, including an edge case and an
   adversarial/malformed one.
2. For each, what a *correct* output looks like, checkable
   programmatically, not eyeballed.
3. If I only have time for one automated check, which one catches the most
   likely real failure mode?

Keep this scoped to what's achievable — a script that runs 3 cases and
prints pass/fail is enough.
```

## Task is a design/discussion exercise
```
I need to reason through a system design decision, not just implement
something. Context: {{the actual system/constraint}}.

Question: {{the specific design question}}

1. What's the constraint that should drive this decision (team size,
   timeline, reliability bar, cost, data volume)?
2. What are 2-3 real options, each with an explicit trade-off?
3. Given the constraint, which would you actually pick, and what would
   make you reconsider later?

Keep the answer tight enough to explain out loud in under a minute.
```

## Near the end — full-diff review
```
Review this as a critical senior engineer would, on a real PR. Look for:

1. Correctness gaps: does every code path handle the actual inputs,
   including the obvious edge case?
2. Leftover mess: unused imports, dead code, debug prints, unresolved TODOs.
3. Claims vs. reality: does the README describe anything not actually true
   of the current code?
4. Security basics: hardcoded secret, unvalidated input somewhere
   sensitive, missing auth check?
5. One thing you'd flag that isn't covered above.

Be specific — cite the file/line.
```

## Last few minutes — write the README
```
Here's what I actually built and how the session went:

- Working features: {{list}}
- What I explicitly skipped and why: {{list}}
- Rough AI collaboration log: {{paste AI_LOG.md}}
- Anything still broken or untested: {{be honest}}

Turn this into a filled-in README (what works, what's skipped and why, how
to run it, how I used AI, what's next). Keep my actual voice — no generic
filler. Every claim must be verifiable right now.
```
