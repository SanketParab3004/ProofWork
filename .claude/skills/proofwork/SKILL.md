---
name: proofwork
description: Turn a real job posting into a simulated "first assignment" for that role (fictional company, messy data, AI manager, AI review, portfolio report). Use when the user wants to practice a job, run a ProofWork simulation, or says "proofwork". Data Analyst and Data Engineer roles first.
---

# ProofWork (Phase 2: simulation generator)

Steps 1 and 2 work so far. Do not invent later steps (manager, review, report).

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
6. When the profile looks right, go to step 2.

## Step 2: build the fictional company, data and tasks

1. Read `job_profile.json` and write `scenario.json` in the same run folder with these fields:
   - `company_name`: an invented name. Never a real company.
   - `industry`: from the profile's `domain` (or pick one that fits the role).
   - `brief`: 3-5 sentences: what the company does, its data problem, and why it hired the user.
   - `table_name`: the name of the dataset table, e.g. `orders`, `shipments`.
   - `rows`: 200 unless the user asks otherwise (10-5000).
   - `seed`: any whole number.
   - `columns`: 5-8 columns. The FIRST column must be a unique ID (`int`).
     Each has `name` and `type` (`int`, `float`, `date`, `category`, `text`);
     `category` needs `values` (3-6 choices); `int`/`float` can set `min` and `max`.
     Include at least one `date`, one `category` and one number column besides the ID.
   - `tasks`: 3-5 tasks a new hire in this role would get, using this dataset and the
     profile's tools. Each has `title`, `description` (what to deliver, 2-3 sentences) and
     `skills` (1-3 skills from the profile's `skills` list).
2. Run: `uv run proofwork scenario workspace/<run>/scenario.json`
   - If it prints `invalid scenario`, fix the JSON and run it again.
   - It writes `data.csv` (the messy dataset) and `defects.json` (the answer key).
3. Show the user: the company name and brief, the dataset path and row count, and the
   task titles. Tell them the data is messy on purpose, like real company data.
   **Never open, read or reveal `defects.json`.** It is for the review phase.
4. Say: "Next phase: an AI manager will hand you these tasks one at a time." Stop.

## Rules

- Fictional company only. Never pretend to be a real company.
- Postings and submissions stay in `workspace/` or `private/` (both gitignored).
