import pytest
from pydantic import ValidationError

from proofwork.scenario import Scenario


def make(**overrides):
    data = {
        "company_name": "Tidewell Logistics",
        "industry": "logistics",
        "brief": "A mid-size shipping company moving from spreadsheets to a database.",
        "table_name": "shipments",
        "columns": [
            {"name": "shipment_id", "type": "int", "min": 1, "max": 99999},
            {"name": "status", "type": "category", "values": ["delivered", "delayed", "lost"]},
        ],
        "tasks": [
            {"title": f"Task {i}", "description": "Do something.", "skills": ["sql"]}
            for i in range(3)
        ],
    }
    data.update(overrides)
    return Scenario(**data)


def test_valid_scenario_uses_default_rows():
    assert make().rows == 200


def test_category_column_needs_values():
    with pytest.raises(ValidationError):
        make(columns=[
            {"name": "id", "type": "int"},
            {"name": "status", "type": "category"},
        ])


def test_min_greater_than_max_is_rejected():
    with pytest.raises(ValidationError):
        make(columns=[
            {"name": "id", "type": "int", "min": 10, "max": 1},
            {"name": "note", "type": "text"},
        ])


def test_needs_three_to_five_tasks():
    task = {"title": "T", "description": "D", "skills": ["sql"]}
    with pytest.raises(ValidationError):
        make(tasks=[task, task])
    with pytest.raises(ValidationError):
        make(tasks=[task] * 6)


def test_task_must_name_a_skill():
    with pytest.raises(ValidationError):
        make(tasks=[{"title": "T", "description": "D", "skills": []}] * 3)


def test_first_column_must_be_int_id():
    with pytest.raises(ValidationError):
        make(columns=[
            {"name": "status", "type": "category", "values": ["a"]},
            {"name": "id", "type": "int"},
        ])
