import pytest
from pydantic import ValidationError

from proofwork.review import Review, SkillScore, check_review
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
