"""Simulation scenario: the fictional company, its dataset shape, and the tasks.

Same split as the parser: Claude/Codex writes scenario.json, this module
validates it. The messy CSV itself is generated here in Python (not by the AI),
from a seed, so it is reproducible and testable.
"""

import csv
import json
import random
from datetime import date, timedelta
from enum import Enum
from pathlib import Path

from pydantic import BaseModel, Field, model_validator


class ColumnType(str, Enum):
    INT = "int"
    FLOAT = "float"
    DATE = "date"
    CATEGORY = "category"
    TEXT = "text"


class Column(BaseModel):
    name: str = Field(min_length=1)
    type: ColumnType
    values: list[str] = Field(default_factory=list)  # choices for a category column
    min: float = 0  # range for int/float columns
    max: float = 100

    @model_validator(mode="after")
    def check(self):
        if self.type is ColumnType.CATEGORY and not self.values:
            raise ValueError(f"category column '{self.name}' needs values")
        if self.min > self.max:
            raise ValueError(f"column '{self.name}': min is greater than max")
        return self


class Task(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    skills: list[str] = Field(min_length=1)  # which job-profile skills this task tests


class Scenario(BaseModel):
    company_name: str = Field(min_length=1)
    industry: str = Field(min_length=1)
    brief: str = Field(min_length=1)  # a few sentences about the company and the situation
    table_name: str = Field(min_length=1)
    rows: int = Field(default=200, ge=10, le=5000)
    seed: int = 42  # same seed -> same dataset
    columns: list[Column] = Field(min_length=2)
    tasks: list[Task] = Field(min_length=3, max_length=5)

    @model_validator(mode="after")
    def first_column_is_id(self):
        if self.columns[0].type is not ColumnType.INT:
            raise ValueError("the first column must be an int ID")
        return self


def add_duplicates(rows: list[dict], rng: random.Random, n: int) -> list[dict]:
    """Return a NEW list with n extra copies of random rows, inserted at random places."""
    result = list(rows)
    for _ in range(n):
        row = rng.choice(rows)
        position = rng.randrange(len(result) + 1)
        result.insert(position, dict(row))
    return result

def make_value(column: Column, rng: random.Random):
    """One clean random value for a column."""
    if column.type is ColumnType.INT:
        return rng.randint(int(column.min), int(column.max))
    if column.type is ColumnType.FLOAT:
        return round(rng.uniform(column.min, column.max), 2)
    if column.type is ColumnType.DATE:
        return (date(2026, 1, 1) + timedelta(days=rng.randrange(365))).isoformat()
    if column.type is ColumnType.CATEGORY:
        return rng.choice(column.values)
    # shortcut: text is placeholder words, upgrade if a task needs realistic free text
    return f"{column.name} {rng.randint(1, 999)}"


def generate(scenario: Scenario) -> tuple[list[dict], list[dict]]:
    """Build the messy dataset. Returns (rows, defects); defects is the answer key."""
    rng = random.Random(scenario.seed)
    rows = [{c.name: make_value(c, rng) for c in scenario.columns} for _ in range(scenario.rows)]
    id_name = scenario.columns[0].name
    for i, row in enumerate(rows):
        row[id_name] = 1001 + i  # unique IDs, so duplicate rows are the only repeats
    defects = []
    k = max(1, scenario.rows // 30)  # cells to break per column, per defect type

    # The first column is the ID: leave it clean so duplicates stay findable.
    for column in scenario.columns[1:]:
        picks = rng.sample(range(len(rows)), 2 * k)
        blank, reformat = picks[:k], picks[k:]  # separate rows, so defects never overlap

        for i in blank:
            rows[i][column.name] = ""
        defects.append({"type": "blank", "column": column.name, "count": k})

        if column.type is ColumnType.DATE:
            for i in reformat:
                rows[i][column.name] = date.fromisoformat(rows[i][column.name]).strftime("%d/%m/%Y")
            defects.append({"type": "mixed_date_format", "column": column.name, "count": k})
        elif column.type is ColumnType.CATEGORY:
            for i in reformat:
                rows[i][column.name] = rows[i][column.name].upper()
            defects.append({"type": "inconsistent_case", "column": column.name, "count": k})

    numeric = [c for c in scenario.columns[1:] if c.type in (ColumnType.INT, ColumnType.FLOAT)]
    if numeric:
        column = numeric[0]
        i = rng.choice([i for i, row in enumerate(rows) if row[column.name] != ""])
        outlier = column.max * 100
        rows[i][column.name] = int(outlier) if column.type is ColumnType.INT else outlier
        defects.append({"type": "outlier", "column": column.name, "count": 1})

    n = max(1, scenario.rows // 50)
    rows = add_duplicates(rows, rng, n)
    defects.append({"type": "duplicate_rows", "column": None, "count": n})
    return rows, defects


def save_dataset(scenario: Scenario, rows: list[dict], defects: list[dict], folder: Path) -> Path:
    """Write folder/data.csv (for the user) and folder/defects.json (answer key, keep hidden)."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "data.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[c.name for c in scenario.columns])
        writer.writeheader()
        writer.writerows(rows)
    (folder / "defects.json").write_text(json.dumps(defects, indent=2), encoding="utf-8")
    return path
