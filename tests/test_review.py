import pytest
from pydantic import ValidationError

from proofwork.cli import main
from proofwork.review import Review, SkillScore, check_cleaned, check_review, find_placeholders
from proofwork.scenario import Scenario


def make_scenario():
    return Scenario(
        company_name="Tidewell", industry="logistics", brief="B", table_name="t",
        columns=[{"name": "id", "type": "int"}, {"name": "n", "type": "int"}],
        tasks=[{"title": f"T{i}", "description": "D", "skills": ["sql"]} for i in range(3)],
    )


def make_review(tasks=(0, 1, 2), skill="sql"):
    return Review(tasks=[
        {"task": i, "scores": [{"skill": skill, "level": 3, "evidence": "e"}], "improvements": ["x"]}
        for i in tasks
    ])


def test_complete_review_is_accepted():
    check_review(make_review(), make_scenario())


@pytest.mark.parametrize("review", [make_review(tasks=(0, 1)), make_review(tasks=(0, 1, 1)),
                                    make_review(skill="python")])
def test_incomplete_or_wrong_review_is_refused(review):
    with pytest.raises(ValueError):
        check_review(review, make_scenario())


@pytest.mark.parametrize("level,evidence", [(0, "e"), (5, "e"), (3, "")])
def test_level_range_and_evidence_are_enforced(level, evidence):
    with pytest.raises(ValidationError):
        SkillScore(skill="sql", level=level, evidence=evidence)


def test_find_placeholders_ignores_code():
    text = "## Rec\n<one sentence>\n`a <b>`\n```sql\nwhere x <y and z> 1\n```\n5 < 6"
    assert find_placeholders(text) == ["<one sentence>"]


def test_check_cleaned_counts_problems(tmp_path):
    path = tmp_path / "c.csv"
    path.write_text("id,n\n1,5\n1,5\n2,9999\n3,\n", encoding="utf-8")
    facts = check_cleaned(path, make_scenario())
    assert "duplicate rows left: 1" in facts
    assert "n: 1 blank" in facts
    assert "n: 1 values outside 0-100" in facts


def test_review_command_needs_all_tasks_submitted(tmp_path, capsys):
    (tmp_path / "scenario.json").write_text(make_scenario().model_dump_json(), encoding="utf-8")
    assert main(["start", str(tmp_path)]) == 0
    assert main(["inspect", str(tmp_path)]) == 1
    assert "submit every task" in capsys.readouterr().out
