# Progress

## Current phase
Phase 1: Job posting parser (in progress, branch `phase-1-parser`, not pushed). Phase 0 done, tagged v0.0.1.

## Done
- 2026-11-10: Folder structure, notes files, AGENTS.md + CLAUDE.md, .gitignore, .env.example,
  MIT license, README draft, Python env (uv, Python 3.12, pytest, 1 smoke test passing),
  skill skeleton at `.claude/skills/proofwork/SKILL.md`, `git init` + first local commit.
- 2026-11-10: `gh auth login` done; local `user.email` = GitHub noreply
  (`133170529+SanketParab3004@...`); public repo created and pushed:
  https://github.com/SanketParab3004/ProofWork
- 2026-11-10: User ran `/proofwork` in Claude Code themselves: works. Tagged `v0.0.1`
  (Phase 0 done, Codex test carried over).
- 2026-11-10: Phase 1 started on branch `phase-1-parser`: `JobProfile` Pydantic model + tests;
  user wrote `detect_seniority()` (keywords, whole-word regex, "N years" rule). 19 tests pass.
- 2026-12-09: user wrote `save_profile()`; added `uv run proofwork check <json>` CLI
  (src/proofwork/cli.py) and SKILL.md step 1 (paste posting -> workspace/<run>/job_profile.json
  -> check). Tested headless with a synthetic posting: works. 26 tests pass.

## Next step (exact)
1. User runs `/proofwork` themselves with a made-up posting and checks the result.
   Then finish Phase 1: README screenshot, PR `phase-1-parser` -> `main` (teach PRs),
   tag v0.1.0, draft LinkedIn post #1 (ask before pushing).
2. Codex test was NOT done before the 2026-11-24 deadline. Retest in Codex in Phase 6
   if the user has access then.

## Deadlines
- **2026-11-24: Codex + ChatGPT Plus access ends.** Test the skill in Codex CLI
  BEFORE this date (copy/link skill to `.agents/skills/proofwork/` and check it loads).

## Open problems
- `gh` may not be on PATH in old shells; use "C:\Program Files\GitHub CLI\gh.exe".
- Codex skill folder path to confirm when testing (`.agents/skills/` expected).
- "Nice to have" tools (e.g. "pandas is a plus") are listed as normal tools. Maybe add a
  `nice_to_have` field later if the simulation needs it.

## LinkedIn posts
| # | Milestone | Planned | Drafted | Posted |
|---|-----------|---------|---------|--------|
| 1 | After Phase 1 (problem + "no experience" story + screenshot) | | | |
| 2 | After Phase 3 (first full simulation, screen recording) | | | |
| 3 | After Phase 5 (sample report + one hard lesson) | | | |
| 4 | After Phase 6 (open-source release, ask for testers) | | | |
| 5 | After Phase 7 / real users | | | |
