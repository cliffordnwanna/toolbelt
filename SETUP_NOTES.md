# Setup Notes (Do This BEFORE the Assessment, Not During)

The invitation email requires your AI tool and API key working *before* you
click "Join Interview." This template assumes that's already done.

## Before the session (once, in advance)

1. Copy this whole `assessment-template/` folder to a fresh location, or
   `git init` a new empty repo from it directly:
   ```bash
   git init my-deriv-assessment
   cp -r assessment-template/. my-deriv-assessment/
   cd my-deriv-assessment
   ```
2. Create a **public** GitHub repo (empty) and set it as the remote:
   ```bash
   git remote add origin https://github.com/<you>/<repo-name>.git
   ```
3. Confirm your AI tool (Claude Code, Cursor, whatever you're using) launches
   cleanly in this folder and can read/write files here.
4. **If using Claude Code:** confirm it actually picks up `CLAUDE.md` on
   launch (ask it "what are your session rules?" — it should recite the
   numbered list). **If using Cursor:** same check for `.cursorrules`.
   **If using anything else:** you'll need to paste `MASTER_PROMPT.md`
   manually as your first message every session — practice doing that once
   now so it's automatic.
5. Confirm your API key works — send one real test prompt and get a real
   response, today, not at minute 2 of the assessment.
6. `cp .env.example .env` and fill in the real key locally. Confirm `.env`
   is git-ignored (it already is, via `.gitignore`).
7. Do one practice commit + push cycle so there's no fumbling with git
   auth/remotes during the real session.
8. Read `PROMPTS.md`, `snippets/INDEX.md`, `skills/ai-engineer.md`,
   `skills/security-reviewer.md`, and `QUICK_REFERENCE.md` once so you
   know what's available and where — don't discover the toolbelt for the
   first time during the session.

## During the session

1. Open the task. Read it fully once before touching anything.
2. `PROMPTS.md` → "ambiguous" or "scope it" block to talk through scoping
   out loud.
3. `PROMPTS.md` → "before writing code" block to get a minimal shape.
   Create your own `src/` (or equivalent) as part of that shape — there's
   no pre-built entry point, since the actual task determines the layout.
4. If the task involves an LLM feature/agent, mention `skills/ai-engineer.md`
   to your AI tool as well ("also follow this role for this session"). If
   it's a security-focused task, do the same with `skills/security-reviewer.md`.
5. Build, test, log AI interactions in `docs/AI_LOG.md` as you go (not
   retroactively). `PROMPTS.md` → "after AI generates a chunk" block after
   each substantial chunk, and "something broke" if it does.
6. Before you consider it done, run the "quick self-check" then "full-diff
   review" blocks from `PROMPTS.md` at least once.
7. Use the "write the README" block to turn your AI_LOG into a real README.
8. In the last ~3 minutes, go through `docs/SUBMISSION_CHECKLIST.md` out
   loud, commit, and push.

See `PROMPTS.md` for the full pack and when to use each, `snippets/INDEX.md`
for pre-written boilerplate, and `QUICK_REFERENCE.md` for a one-page
glanceable decision card mid-session.

## Adapting for TypeScript instead of Python

The structure (README, docs/, PROMPTS.md, skills/) is language-agnostic.
Swap `requirements.txt` for `package.json` and `pytest` for `vitest`/`jest`
in whatever you build — everything else (the checklist, the AI log, the
scoping/self-review prompts, the skill files) applies unchanged.
