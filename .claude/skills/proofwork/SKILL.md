---
name: proofwork
description: Turn a real job posting into a simulated "first assignment" for that role (fictional company, messy data, AI manager, AI review, portfolio report). Use when the user wants to practice a job, run a ProofWork simulation, or says "proofwork". Data Analyst and Data Engineer roles first.
---

# ProofWork (Phase 1: job posting parser)

Only step 1 (parse the posting) works so far. Do not invent later steps.

## Step 1: parse the job posting

1. Ask the user to paste a job posting (if they haven't already).
2. Create a run folder: `workspace/<YYYYMMDD-HHMM>-<short-role-slug>/`.
   Save the posting there as `posting.txt`. (`workspace/` is gitignored: never save
   postings anywhere else in the repo.)
3. Read the posting and write `job_profile.json` in the same folder with exactly these fields:
   - `title`: the job title as written.
   - `role_family`: `data_analyst`, `data_engineer` or `other`.
   - `seniority`: `intern`, `junior`, `mid`, `senior` or `lead`.
   - `skills`: short skill names, e.g. `data cleaning`, `a/b testing`, `data modeling`.
   - `tools`: tools and languages, e.g. `sql`, `python`, `tableau`, `airflow`.
   - `responsibilities`: 3-8 short phrases of what the person will do.
   - `domain`: the industry (e.g. `e-commerce`), or `null` if unclear.
   Only include what the posting supports. Do not guess tools it doesn't mention.
4. Run: `uv run proofwork check workspace/<run>/job_profile.json`
   - If it prints `invalid job profile`, fix the JSON and run it again.
5. Show the user the summary it printed in 3-4 lines, and ask if anything looks wrong.
   If they correct something, edit the JSON and run the check again.
6. Say: "Next phase: ProofWork will build a fictional company and tasks from this." Stop.

## Rules

- Fictional company only. Never pretend to be a real company.
- Postings and submissions stay in `workspace/` or `private/` (both gitignored).
