# Learning log

## 2026-11-10 (Phase 0)

- **uv**: one fast tool that creates the Python virtual environment (`.venv`) and installs
  packages. `uv sync` = install everything from `uv.lock`. `uv run pytest` = run inside the env.
- **Virtual environment (.venv)**: a private Python folder per project so packages don't clash.
  Never committed to Git.
- **pyproject.toml**: the project's ID card (name, version, dependencies, tool settings).
- **uv.lock**: exact versions of every package, so everyone gets the same setup. Commit it.
- **src/ layout**: code lives in `src/proofwork/`; tests import it like a real user would.
- **pytest**: runs every `test_*.py` function; `assert` checks a result.
- **.gitignore**: list of files Git must never track (secrets, `.venv`, `private/`).
- **.env / .env.example**: `.env` holds real secrets (ignored); `.env.example` shows names only.
- **Skill (SKILL.md)**: a markdown file with a name + description at the top. Claude Code reads
  the description to know when to use it; `/proofwork` runs it directly.
- **AGENTS.md / CLAUDE.md**: standing instructions for AI agents. Codex reads AGENTS.md;
  CLAUDE.md imports it, so one file serves both.
- **Git basics**: `git init` (start tracking), `git add` (stage), `git commit` (save a snapshot),
  `git status` / `git diff --staged` (check before saving).
- **MIT license**: lets anyone use, change and share the code, as long as they keep the notice.
  No warranty.

- **GitHub + gh**: `gh repo create --source . --push` made the online repo and uploaded commits.
  `origin` = nickname for the GitHub copy. "ahead 1" = a local commit not yet pushed.
- **Noreply email**: GitHub gives each account a private address so commits never show your real email.
- **Tag (v0.0.1)**: a permanent name for one commit, used to mark milestones/releases.

### Phase 0 recap
Project skeleton, tests, notes, privacy-safe Git, public repo, and a skill that runs in Claude Code.

## 2026-11-10 (Phase 1 start)

- **Branch**: a parallel copy of the code (`phase-1-parser`); merged into `main` later with a PR.
- **Pydantic model**: a strict "form" for data (JobProfile). Rejects bad values with clear errors.
- **Tests first (TDD)**: write the tests as the spec, watch them fail, then write code until they pass.
- **You wrote `detect_seniority()`**: `.lower()`, `if ... in text`, `return`, rule order matters
  (first match wins), default value at the end.
- **Regex**: `re.search(pattern, text)` finds a pattern. `\d+` = digits, `( )` = save it,
  `?` = optional, `\b` = word boundary (so "intern" doesn't match "international").
- **`int("3")`** turns text into a number you can compare.
- **Reading a test failure**: `assert MID == LEAD` = your code returned MID, test expected LEAD.
  A one-letter typo (`\belead\b`) caused it.

## Practice
- Run `git status`, `git log --oneline` and `uv run pytest` yourself.
- Add a second test to `tests/test_smoke.py` and make it pass.
- Next to learn: branch, push, pull request (when we create the GitHub repo).

## 2026-12-09
- **pathlib `Path`**: `folder / "file.json"` builds a path; `mkdir(parents=True, exist_ok=True)`
  makes folders safely; `write_text(..., encoding="utf-8")` writes a file.
- **`model_dump_json(indent=2)`**: Pydantic turns an object into neat JSON text.
- **pytest `tmp_path`**: a fresh temporary folder per test, so tests never touch real files.
- **CLI + exit codes**: `uv run proofwork check file.json`; 0 = OK, 1 = error, 2 = wrong usage.
- **How skill + core connect**: Claude reads the posting and writes JSON -> our Python checks it.
- **Pull request (PR)**: a page on GitHub showing every change from a branch, reviewed before it
  joins `main`. "Merge" adds the branch's commits to `main`. PR #1 = Phase 1.
- **Tag v0.1.0**: marks the end of Phase 1 (0.1 = first real feature).

### Phase 1 recap
ProofWork reads a job posting: Claude fills a JobProfile, our Python checks and saves it.
You wrote `detect_seniority()` and `save_profile()`, fixed a word-boundary bug, read test
errors, and merged your first PR.

### Practice
- Open PR #1 on GitHub and read the "Files changed" tab.
- Try `/proofwork` with a Data Analyst posting and check the seniority it picks.

## 2026-12-17 (Phase 2)
- **Data types**: `int` (whole number), `str` (text), `list` `[...]` (ordered items),
  `dict` `{key: value}` (like one spreadsheet row). A list of dicts = a whole table.
- **`list(x)` / `dict(x)`**: built-in functions that make a copy.
- **for loop**: `for _ in range(n):` repeats the indented lines n times.
- **Indentation = what's inside**: `return` inside the loop stopped it after round 1 (your bug, fixed).
- **Random seed**: `random.Random(42)` gives the same "random" results every time -> testable.
- **`rng.randrange(len(result) + 1)`**: N items have N+1 places to insert something.

### Phase 2 recap
ProofWork builds a fictional company, a messy CSV (blanks, mixed dates, odd casing, an outlier,
duplicates) and 3-5 tasks. Claude invents the scenario; seeded Python makes the data so it is
the same every time and testable. You wrote `add_duplicates()`, learned lists/dicts/loops,
fixed an indentation bug, and merged PR #2.

### Practice
- Open a `data.csv` from a run and try to find each kind of mess yourself (Excel or VS Code).

## 2026-12-20 (Phase 3)
- **`enumerate`**: `for i, task in enumerate(tasks):` gives position and item together.
- **`None`**: Python's "nothing", returned when no task is pending.
- **Enum statuses**: `Status.PENDING / ASSIGNED / SUBMITTED` – fixed set of allowed values.
- **Inside vs outside the loop (again!)**: "once per item" = inside; "after checking all" = outside.
- **State machine**: rules about which step can follow which (assign -> change? -> submit).

## 2026-12-20 (first full run, day 1)
- **Raw vs cleaned copy**: never edit the original file; clean a copy and keep a change log so others can check.
- **Remove vs flag**: delete only when sure it is a true duplicate; otherwise flag and ask.
- Practice: do Task 2 (weekly dashboard spec + SQL) and Task 3 (A/B readout: metric, result, decision).
- **pandas basics**: `read_csv`, `shape`, `head`, `isna().sum()`, `duplicated()`, `drop_duplicates()`,
  `.str.lower()`, `to_datetime(..., format=..., errors="coerce")`, `fillna`, `to_csv(index=False)`.
- **DD/MM vs MM/DD**: `24/06/2026` proves day-first (no month 24).
- **Errors fixed**: wrong folder (path appeared twice in the error) and a typo `wwworkspace`.
  Tip: read the LAST line of a Python error first; ProofWork commands run from `\ProofWork>`.
- **Hand-in habit**: check you handed in everything the manager asked for (forgot the change log).

## 2026-12-26 (first full run: tasks 2 and 3)
- **SQL with DuckDB** (runs SQL on a CSV): `DATE_TRUNC('week', ...)`, `COUNT`, `SUM`, `AVG`,
  `GROUP BY` one or two columns, `WHERE ... IS NULL / IS NOT NULL`, `COALESCE`.
- **Check totals**: channel totals must add up to the overall total.
- **A/B test**: no visitor counts means no conversion rate. Mean vs median. p-value 0.141 > 0.05
  = "could be luck, can't tell yet", not "it is luck".
- **Read the typo**: `script` instead of `scipy` -> "No module named".
- **Practice**: rewrite weekly.py from memory; explain p-value in your own words; before handing
  in, search the file for `<`.

### Phase 3 recap
An AI manager gives tasks one at a time and remembers progress. Claude does the talking; Python
keeps the state and the rules. You wrote `next_pending()`, then played a junior analyst: cleaned
data with pandas, wrote SQL with DuckDB, handled a changed requirement and read an A/B test.

## 2026-12-29
- **`skill_averages`**: collect into a dict of lists (`setdefault`), then `sum / len` per skill.
- **Practice**: write it again without looking.

## 2026-12-29 (first review)
- **Fill the answer where it is asked for**: a conclusion in the wrong section still counts as missing.
- **Check quoted figures on all rows**, not the first 10 printed.
- **`Int64`**: pandas whole-number type that allows blanks.
- **Practice**: apply the review's improvements to the Cartwheel files.

### Phase 4 recap
Claude scores on a fixed 1-4 scale with evidence; Python checks the review is complete and counts
facts in the files. You wrote `skill_averages()` and got your first review.
- **`excerpt`**: `splitlines()`, slicing `lines[:n]`, `"\n".join(...)`.

### Phase 5 recap
The report is plain Python building HTML from files that already exist, with no AI. Everything is
escaped, and only file names are shown. You wrote `excerpt()`.
