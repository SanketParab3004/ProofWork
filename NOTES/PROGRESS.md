# Progress

## Current phase
Phase 3: AI manager (in progress, branch `phase-3-manager`, not pushed). Phase 2 done (PR #2 merged, tag v0.2.0). Phase 1 done (PR #1 merged, tag v0.1.0).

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
- 2026-12-09: User ran `/proofwork` with a synthetic Data Engineer posting: correct (mid,
  data_engineer, logistics). Screenshot in docs/images/phase1-parse.png, README updated.
- 2026-12-09: PR #1 merged into main (branch deleted), tagged + pushed v0.1.0.
  LinkedIn post #1 drafted in private/linkedin/post-1-phase1.md (gitignored).
- 2026-12-17: Phase 2 started on `phase-2-simulation`: `Scenario` model (company, columns,
  3-5 tasks with skills, seed); user wrote `add_duplicates()`; `generate()` makes a messy CSV
  (blanks, mixed date formats, upper-case categories, 1 outlier, duplicate rows) + defects.json
  answer key; `uv run proofwork scenario <json>`; SKILL.md step 2. Headless test works. 48 tests.
- 2026-12-20: User ran `/proofwork` steps 1+2 themselves: works. README updated.
  PR #2 merged into main (branch deleted), tagged + pushed v0.2.0.
- 2026-12-20: Phase 3 started on `phase-3-manager`: manager.py (progress.json: one task at a time,
  exactly one requirement change on a seeded task, never task 1; start never overwrites);
  user wrote `next_pending()`; CLI start/status/next/change/submit; SKILL.md resume + step 3.
  Headless test: manager assigns task 1 in character. 60 tests pass.

## Next step (exact)
0. FIRST FULL RUN DONE (2026-12-26): `workspace/20261220-2300-junior-data-analyst/`, all 3 tasks
   submitted; resume and requirement change both worked. Open: `work/ab_readout.md` (and its copy
   in submissions/) still has the `<roll out...>` placeholder under Recommendation.
1. Fix the manager problems (see Open problems), then README update, ask before push, PR #3,
   tag v0.3.0. Then LinkedIn post #2 (needs a screen recording; none made during the first run).
2. LinkedIn post #1: final text v9 in private/linkedin/ (user's own words). Ask user for the
   date they posted it; fill the table.
3. Codex test was NOT done before the 2026-11-24 deadline. Retest in Codex in Phase 6
   if the user has access then.

## Deadlines
- **2026-11-24: Codex + ChatGPT Plus access ends.** Test the skill in Codex CLI
  BEFORE this date (copy/link skill to `.agents/skills/proofwork/` and check it loads).

## Open problems
- Skill fixes found in the live run (not done yet):
  - Manager accepted task 3 with an unfilled `<...>` placeholder.
  - Manager mentions "the review step, which isn't built yet": stay in role.
  - Manager must check the hand-in has everything asked for (Tom accepted task 1 without
    the change log).
  - Manager broke character: "I can't mark up your work in this chat". Stay in role.
- `gh` may not be on PATH in old shells; use "C:\Program Files\GitHub CLI\gh.exe".
- Codex skill folder path to confirm when testing (`.agents/skills/` expected).
- "Nice to have" tools (e.g. "pandas is a plus") are listed as normal tools. Maybe add a
  `nice_to_have` field later if the simulation needs it.

## LinkedIn posts
| # | Milestone | Planned | Drafted | Posted |
|---|-----------|---------|---------|--------|
| 1 | After Phase 1 (problem + "no experience" story + screenshot) | 2026-12 | 2026-12-09 | |
| 2 | After Phase 3 (first full simulation, screen recording) | | | |
| 3 | After Phase 5 (sample report + one hard lesson) | | | |
| 4 | After Phase 6 (open-source release, ask for testers) | | | |
| 5 | After Phase 7 / real users | | | |
