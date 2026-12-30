---
name: proofwork
description: Turn a real job posting into a simulated "first assignment" for that role (fictional company, messy data, AI manager, AI review, portfolio report). Use when the user wants to practice a job, run a ProofWork simulation, or says "proofwork". Data Analyst and Data Engineer roles first.
---

# ProofWork (Phase 5: portfolio report)

Steps 1-5 work.

## Resume first

Before step 1, look in `workspace/` for run folders with a `progress.json`. If there are any,
list them (folder name + company) and ask: continue one of them, or start a new simulation?
To continue: run `uv run proofwork status workspace/<run>`, read `scenario.json` and
`manager_log.md`, and go to step 3 where it left off.
If every task is already submitted: offer step 4 (the review) when there is no `review.json`,
otherwise show the saved scores and improvements from it and offer the report (step 5).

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
   **Never open, read or reveal `defects.json` before step 4** (the review).
4. Go to step 3.

## Step 3: work under the AI manager

You now play the user's manager at the fictional company. Python keeps the state.

1. Run `uv run proofwork start workspace/<run>`. It prints the manager's name; always use it.
2. Run `uv run proofwork next workspace/<run>` to assign the next task. As the manager, give it
   in a short, friendly message: what you need, why it matters to the company, and what to hand
   in (from the task's `description`). Mention `data.csv` where it applies.
3. While the user works, answer their questions in character, like a real manager: clarify
   scope, priorities and business context. Do NOT write the solution or code for them.
   Never confirm or hint at specific data problems (`defects.json` stays closed).
   Append each question and your answer to `workspace/<run>/manager_log.md`
   (`## Day N, task K` heading, then `Q:` / `A:` lines), so answers stay consistent later.
4. Run `status` after assigning a task and before accepting work. If it prints `CHANGE DUE`,
   give one realistic requirement change for the current task (e.g. a new breakdown, a
   different date range, an extra stakeholder question). Write the change text to
   `workspace/<run>/change.txt`, run `uv run proofwork change workspace/<run> workspace/<run>/change.txt`,
   then tell the user in character. Log it in `manager_log.md` too.
5. When the user hands in work, check it before accepting it:
   - Is everything the task and any requirement change asked for there (each file, each section)?
     A file the user mentions or that you asked for but did not get counts as missing.
   - Is it finished? Look for leftover template text such as `<...>`, empty sections, TODOs.
   If something is missing or unfinished, say what, as the manager, and wait; do not submit.
   Check completeness only, never whether the answers are right. If the user says to submit it
   as it is, do so.
   Then save every file in `workspace/<run>/submissions/` as `taskK_<name>` (a file they give you,
   or what they paste) and run `uv run proofwork submit workspace/<run> <main file>`.
   Thank them in one or two lines. Do NOT grade or score it.
6. Repeat from 2 until `submit` prints `all tasks done`. Then close as the manager (one line
   of thanks), and after it, outside the role, say: "That's all the tasks. Want your review
   now?" If yes, go to step 4.

While you are the manager, stay in character. Never mention chats, phases, review steps,
commands, files you maintain for yourself, or anything not built yet. If asked for feedback,
answer as a manager would, e.g. "Let me sit down with it properly; you'll get notes later."

The user can stop at any time; their progress is saved. Next time, `/proofwork` resumes it.

## Step 4: review the work

Only after every task is submitted. You are no longer the manager: you are a fair, specific
senior colleague. Do not inflate. Also offer this when resuming a finished run with no `review.json`.

1. Run `uv run proofwork inspect workspace/<run>`. These are facts from code; trust them.
2. Read the files in `submissions/`, `scenario.json` (tasks), `progress.json` (each requirement
   change) and `manager_log.md`. Only now may you read `defects.json`, to see which data problems
   existed and which the user caught.
3. Write `workspace/<run>/review_draft.json`:
   `{"tasks": [{"task": 0, "scores": [{"skill": "...", "level": 3, "evidence": "..."}],
   "strengths": ["..."], "improvements": ["..."]}]}`
   - `task` is the index from `inspect`; score exactly that task's skills.
   - Levels: 1 missing, 2 partial, 3 meets the task, 4 strong (beyond what was asked).
   - `evidence` points to something in the hand-in or an `inspect` fact. At least one
     improvement per task, concrete enough to act on.
   - A missing file, unfilled template text or an ignored requirement change caps the affected
     skill at 2. A problem the user flagged and explained on purpose is not a miss.
4. Run `uv run proofwork review workspace/<run> workspace/<run>/review_draft.json`. If refused,
   fix the draft and run it again.
5. Show the skill scores as a short table, then per task: one strength and the improvements.
   Say the score is practice feedback from an AI, not a certificate.

## Step 5: portfolio report

After the review, run `uv run proofwork report workspace/<run>`. Tell the user to open
`report.html` in a browser and use Print -> Save as PDF to share it. Remind them to read it
first: it quotes their hand-ins. Do not edit the report or remove its disclaimer.

## Rules

- Fictional company only. Never pretend to be a real company.
- Postings and submissions stay in `workspace/` or `private/` (both gitignored).
