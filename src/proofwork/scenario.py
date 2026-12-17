"""Simulation scenario: the fictional company, its dataset shape, and the tasks.

Same split as the parser: Claude/Codex writes scenario.json, this module
validates it. The messy CSV itself is generated here in Python (not by the AI),
from a seed, so it is reproducible and testable.
"""

import random
from enum import Enum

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
    columns: list[Column] = Field(min_length=2)
    tasks: list[Task] = Field(min_length=3, max_length=5)


def add_duplicates(rows: list[dict], rng: random.Random, n: int) -> list[dict]:
    """Return a NEW list with n extra copies of random rows, inserted at random places."""
    result = list(rows)
    for _ in range(n):
        row = rng.choice(rows)
        position = rng.randrange(len(result) + 1)
        result.insert(position, dict(row))
    return result