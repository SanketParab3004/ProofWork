# Decisions

## 2026-11-10
- **Python 3.12 + uv** – already installed, fast, free, one tool for env + packages + lockfile.
- **src/ layout (`src/proofwork/`)** – keeps core logic a clean package, provider-free, shared
  by skill mode and the web app.
- **pytest** – the standard, simplest Python test tool.
- **MIT license** – simplest, most popular permissive license; good for a portfolio project
  others may reuse. (Apache-2.0 is the alternative if patent protection matters later.)
- **Skill at `.claude/skills/proofwork/SKILL.md`** – Claude Code auto-loads project skills from
  there. Codex CLI reads skills from `.agents/skills/`; we'll add/sync it when testing Codex
  (before 2026-11-24) instead of keeping two copies now.
- **AGENTS.md canonical, CLAUDE.md imports it (`@AGENTS.md`)** – one set of rules for both agents.
- **Privacy** – `private/` and `workspace/` gitignored for real postings, resumes, submissions.
  Local git identity = `SanketParab3004` + GitHub noreply email, never a personal email.
- **Copyright holder in LICENSE = GitHub username** – avoids putting a real name in the repo.
- **Parser = AI fills a schema, core validates** – the AI (Claude/Codex in skill mode) reads the
  posting and outputs JobProfile JSON; core code only validates/cleans it, so it stays
  provider-free. Rule-based helpers (e.g. `detect_seniority`) give a free baseline + cross-check.
- **Pydantic for JobProfile** – popular, free; turns JSON into checked Python objects and rejects
  bad values (e.g. unknown seniority) with clear errors.
- **Feature branches + PR per phase** – `phase-1-parser` merges into `main` via a pull request.
- **Whole-word regex for seniority keywords** – `\bintern(ship)?\b`, `\blead\b`, so words like
  "international" or "leading" don't trigger false matches. Default is `mid` when no clue.

## 2026-12-09
- **`proofwork check` CLI (plain `sys.argv`, no click/typer)** – one command doesn't need a CLI
  library. The skill writes JSON, the CLI validates + saves the cleaned version. Registered in
  `[project.scripts]` so `uv run proofwork` works.
- **Run folders `workspace/<YYYYMMDD-HHMM>-<role>/`** – one folder per simulation, gitignored,
  holds `posting.txt` and `job_profile.json` (later: data, tasks, submissions).

## 2026-12-17
- **Scenario = AI writes JSON, Python makes the data** – Claude invents company/columns/tasks
  (`scenario.json`); Python generates `data.csv` from a seed with stdlib only (`random`, `csv`,
  `datetime`). LLMs are unreliable at writing hundreds of rows; seeded Python is testable.
- **Defects answer key (`defects.json`)** – the generator records every defect it injects, so the
  Phase 4 reviewer can check what the user found. The skill must never show it to the user.
- **First column is a unique int ID (1001, 1002, ...)** – so duplicate rows are the only repeats.
- **Each task lists `skills`** – Phase 4 scores per skill; adding it now avoids a later migration.

## 2026-12-20
- **Manager = Claude talks, Python keeps state (`progress.json`)** – tasks by index; statuses
  pending/assigned/submitted; simulated `day` counter (not real dates).
- **Requirement change decided by Python** – seeded `change_task` (never task 1); `status` prints
  CHANGE DUE and `submit` is refused until it's recorded. If the LLM decided, it would happen
  never or every time.
- **No grading in Phase 3** – the manager only acknowledges submissions; Phase 4 scores them.
- **Free text goes in files, not CLI args** (`change <run> <file>`) – quotes break shell args.
- **Manager name picked by Python from the seed** – stays the same after resume.
- **Q&A log `manager_log.md`** – read on resume so the manager's answers stay consistent.
- **`submit` takes one file** – multi-file hand-ins are copied to `submissions/` by hand; consider multi-file support in Phase 4.

## 2026-12-26
- **Phase 4 review must handle missing or unfinished hand-ins** (missing file, template
  placeholder left in) - both got through in the first full run.

## 2026-12-29
- **Claude scores, Python checks** - fixed 1-4 levels, every skill of every task needs evidence;
  `inspect` reports counts from handed-in files and does not judge.
- **Multi-file hand-ins** are found by name (`submissions/taskK_*`); `progress.json` unchanged.
- **Report = one HTML file, no AI, no PDF library** - browser "Save as PDF"; disclaimer is in code.
- **Report quotes hand-ins (first 60 lines), not data files**; file names only, never paths.
