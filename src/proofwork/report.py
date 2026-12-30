"""The portfolio report: one self-contained HTML page built from a reviewed run. No AI here.

Every string goes through html.escape, and only file names (never full paths) are shown.
"""

import json
from html import escape
from pathlib import Path

from proofwork import manager
from proofwork.review import Review, skill_averages
from proofwork.scenario import Scenario

DISCLAIMER = ("Simulated assignment: the company, data and manager are fictional. Scores are "
              "practice feedback from an AI, not a certificate or work experience.")
LABELS = {1: "missing", 2: "partial", 3: "meets the task", 4: "strong"}
SHOWN = {".md", ".txt", ".sql", ".py"}  # hand-ins quoted in the report (data files are not)

STYLE = """
body{font:15px/1.5 system-ui,sans-serif;max-width:800px;margin:32px auto;padding:0 20px;color:#222}
h1{margin-bottom:4px}h2{margin-top:32px;border-bottom:1px solid #ddd}
.note{background:#f4f4f2;padding:10px 14px;border-radius:8px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #ddd;padding:6px 10px;text-align:left}
pre{background:#f6f6f6;padding:10px;font-size:12px;white-space:pre-wrap;overflow-wrap:anywhere}
@media print{body{margin:0}h2,h3{break-after:avoid}}
"""


def excerpt(text: str, max_lines: int = 30) -> str:
    """The first max_lines lines; if more were cut, add "... (K more lines)"."""
    lines = text.splitlines()
    if len(lines) <= max_lines:
        return text
    hidden = len(lines) - max_lines
    return "\n".join(lines[:max_lines]) + f"\n... ({hidden} more lines)"


def _items(title: str, items: list[str]) -> str:
    if not items:
        return ""
    return f"<h4>{title}</h4><ul>" + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


def build_report(run: Path) -> str:
    scenario = Scenario.model_validate_json((run / "scenario.json").read_text(encoding="utf-8"))
    review = Review.model_validate_json((run / "review.json").read_text(encoding="utf-8"))
    progress = manager.load(run)
    profile_path = run / "job_profile.json"
    profile = json.loads(profile_path.read_text(encoding="utf-8")) if profile_path.exists() else {}
    role = profile.get("title") or "Practice assignment"

    page = [
        "<!doctype html><html lang='en'><meta charset='utf-8'>",
        f"<title>{escape(role)} - ProofWork report</title><style>{STYLE}</style>",
        f"<h1>{escape(role)}</h1>",
        f"<p class='note'>{DISCLAIMER}</p>",
        f"<h2>{escape(scenario.company_name)} ({escape(scenario.industry)})</h2>",
        f"<p>{escape(scenario.brief)}</p>",
        "<h2>Skills</h2><table><tr><th>Skill</th><th>Score (out of 4)</th></tr>",
    ]
    for skill, level in skill_averages(review).items():
        page.append(f"<tr><td>{escape(skill)}</td><td>{level:.1f} - {LABELS[int(level + 0.5)]}</td></tr>")
    page.append("</table>")

    for done in sorted(review.tasks, key=lambda t: t.task):
        task, state = scenario.tasks[done.task], progress.tasks[done.task]
        page.append(f"<h2>Task {done.task + 1}: {escape(task.title)}</h2>")
        page.append(f"<p>{escape(task.description)}</p>")
        if state.change:
            page.append(f"<p><b>Requirement changed midway:</b> {escape(state.change)}</p>")
        page.append("<table><tr><th>Skill</th><th>Score</th><th>Evidence</th></tr>")
        for s in done.scores:
            page.append(f"<tr><td>{escape(s.skill)}</td><td>{s.level}</td><td>{escape(s.evidence)}</td></tr>")
        page.append("</table>")
        page.append(_items("Strengths", done.strengths) + _items("To improve", done.improvements))
        for path in sorted((run / "submissions").glob(f"task{done.task + 1}_*")):
            page.append(f"<h4>Handed in: {escape(path.name)}</h4>")
            if path.suffix.lower() in SHOWN:
                text = path.read_text(encoding="utf-8", errors="replace")
                page.append(f"<pre>{escape(excerpt(text))}</pre>")
    return "\n".join(page)
