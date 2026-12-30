# ProofWork

> Turn any real job posting into a realistic simulated "first assignment" for that role.

**Status:** early development. Phases 1-5 done: ProofWork reads a job posting, builds a fictional company with a messy dataset and 3-5 tasks, an AI manager walks you through them, an AI reviewer scores your work, and you get a portfolio report. Phase 6 (polish and release) next.

## The problem

"Entry-level" jobs ask for experience. Tutorials don't feel like real work:
the data is clean, the task never changes, and no one reviews your work.
ProofWork gives you a realistic first assignment for the exact job you want,
plus honest feedback and a report you can share.

## How it works (planned)

1. Paste a job posting.
2. ProofWork extracts the role, skills, tools and seniority.
3. It creates a fictional company with realistic, messy datasets and a task list.
4. An AI "manager" assigns tasks over 1–2 weeks, answers questions, and changes requirements.
5. You submit work: code, SQL, dashboards, written answers.
6. An AI reviewer gives senior-colleague feedback and a rubric score per skill.
7. You get a shareable portfolio report.

First roles: **Data Analyst** and **Data Engineer**.

## Two modes

- **Skill mode (first):** an installable skill for Claude Code and Codex CLI.
  Runs on your own Claude or ChatGPT subscription. No API key needed.
- **Web app (later):** bring your own API key (Claude, OpenAI, Gemini) or use a free
  option (Gemini free tier / Ollama). It never logs in with your subscription.

## Demo

Paste a job posting into `/proofwork` and it builds a checked job profile (example uses a made-up posting):

![ProofWork parsing a Data Engineer posting](docs/images/phase1-parse.png)

## Tech stack

- Python 3.12, [uv](https://docs.astral.sh/uv/) for environments, pytest for tests
- Claude Code / Codex CLI skills (`SKILL.md`)
- Later: FastAPI, SQLite/PostgreSQL, Streamlit (then React)

## Install and run (developers)

```bash
git clone https://github.com/SanketParab3004/ProofWork.git
cd ProofWork
uv sync
uv run pytest
```

Try the skill: open the folder in Claude Code, type `/proofwork`, and paste a job posting.
Your posting, the generated `data.csv` and your results are saved in `workspace/`, which is never committed.

The manager gives you one task at a time, answers questions, changes one requirement along the way,
and checks that your hand-in is complete. You can stop any time: type `/proofwork` again to resume.
When all tasks are in, the reviewer scores each skill from 1 (missing) to 4 (strong), with evidence
and improvements. It is practice feedback from an AI, not a certificate.

You then get `report.html` in your run folder: skills, tasks, feedback and your hand-ins. Open it in a
browser and use Print -> Save as PDF to share it. Read it first: it quotes your work.

## Roadmap

- [x] Phase 0: Setup (repo, Python env, notes, skill skeleton)
- [x] Phase 1: Job posting parser
- [x] Phase 2: Simulation generator (company, messy data, tasks)
- [x] Phase 3: AI manager (tasks over time, follow-ups, changing requirements, saved progress)
- [x] Phase 4: Submissions + AI review (rubric per skill)
- [x] Phase 5: Portfolio report (HTML/PDF)
- [ ] Phase 6: Polish skill mode (Claude Code + Codex CLI), install guide, first release
- [ ] Phase 7: Web app (provider layer, simple UI, free hosting)

## License

[MIT](LICENSE)
