"""The AI review: Claude writes review.json, this module checks it.

Levels are fixed here so every review uses the same scale:
1 = missing, 2 = partial, 3 = meets the task, 4 = strong.
"""

import csv
import re
from datetime import date
from pathlib import Path

from pydantic import BaseModel, Field

from proofwork.scenario import ColumnType, Scenario


class SkillScore(BaseModel):
    skill: str
    level: int = Field(ge=1, le=4)
    evidence: str = Field(min_length=1)  # what in the hand-in justifies the level


class TaskReview(BaseModel):
    task: int = Field(ge=0)  # index in scenario.json
    scores: list[SkillScore]
    strengths: list[str] = Field(default_factory=list)
    improvements: list[str] = Field(min_length=1)


class Review(BaseModel):
    tasks: list[TaskReview]


def check_review(review: Review, scenario: Scenario) -> None:
    """Every task reviewed once, scoring exactly the skills that task tests."""
    if sorted(t.task for t in review.tasks) != list(range(len(scenario.tasks))):
        raise ValueError("review every task exactly once")
    for t in review.tasks:
        expected = sorted(scenario.tasks[t.task].skills)
        if sorted(s.skill for s in t.scores) != expected:
            raise ValueError(f"task {t.task}: score exactly these skills: {', '.join(expected)}")


def find_placeholders(text: str) -> list[str]:
    """Template text like <one sentence> left in a hand-in. Code blocks are ignored."""
    text = re.sub(r"```.*?```|`[^`]*`", "", text, flags=re.DOTALL)
    return re.findall(r"<[A-Za-z][^<>\n]*>", text)


def _is_iso_date(value: str) -> bool:
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return len(value) == 10


def check_cleaned(path: Path, scenario: Scenario) -> list[str]:
    """Facts about a handed-in CSV. Counts only; the reviewer judges what they mean."""
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    facts = [f"rows: {len(rows)} (generated clean rows: {scenario.rows})"]
    missing = [c.name for c in scenario.columns if rows and c.name not in rows[0]]
    if missing:
        facts.append(f"missing columns: {', '.join(missing)}")
    columns = [c for c in scenario.columns if c.name not in missing]
    keys = [tuple(row[c.name] for c in columns) for row in rows]
    facts.append(f"duplicate rows left: {len(keys) - len(set(keys))}")
    for c in columns:
        values = [row[c.name] for row in rows]
        filled = [v for v in values if v]
        if len(filled) < len(values):
            facts.append(f"{c.name}: {len(values) - len(filled)} blank")
        if c.type is ColumnType.DATE:
            bad = sum(not _is_iso_date(v) for v in filled)
            label = "dates not YYYY-MM-DD"
        elif c.type is ColumnType.CATEGORY:
            bad = sum(v not in c.values for v in filled)
            label = "values outside the allowed list"
        elif c.type in (ColumnType.INT, ColumnType.FLOAT) and c is not scenario.columns[0]:
            bad = 0
            for v in filled:
                try:
                    bad += not c.min <= float(v) <= c.max
                except ValueError:
                    bad += 1
            label = f"values outside {c.min:g}-{c.max:g}"
        else:
            continue
        if bad:
            facts.append(f"{c.name}: {bad} {label}")
    return facts


def inspect_task(submissions: Path, task: int, scenario: Scenario) -> list[str]:
    """Facts about every file handed in for one task (saved as taskK_<name>, K from 1)."""
    facts = []
    for path in sorted(submissions.glob(f"task{task + 1}_*")):
        facts.append(f"file: {path.name}")
        if path.suffix.lower() == ".csv":
            facts += [f"  {line}" for line in check_cleaned(path, scenario)]
        elif path.suffix.lower() in (".md", ".txt"):
            found = find_placeholders(path.read_text(encoding="utf-8", errors="replace"))
            if found:
                facts.append(f"  unfilled template text: {', '.join(found)}")
    return facts or ["no files handed in"]


def skill_averages(review: Review) -> dict[str, float]:
    """Average level per skill across all tasks, e.g. {"sql": 3.5}."""
    levels = {}
    for task in review.tasks:
        for score in task.scores:
            levels.setdefault(score.skill, []).append(score.level)

    averages = {}
    for skill, numbers in levels.items():
        averages[skill] = sum(numbers) / len(numbers)
    return averages
