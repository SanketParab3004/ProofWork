"""Tests for YOUR task: proofwork.review.skill_averages."""

from proofwork.review import Review, skill_averages


def review(*tasks):
    """Each task is a dict of {skill: level}."""
    return Review(tasks=[
        {"task": i, "improvements": ["x"],
         "scores": [{"skill": s, "level": n, "evidence": "e"} for s, n in scores.items()]}
        for i, scores in enumerate(tasks)
    ])


def test_one_task():
    assert skill_averages(review({"sql": 3})) == {"sql": 3.0}


def test_same_skill_in_two_tasks_is_averaged():
    assert skill_averages(review({"sql": 3, "python": 2}, {"sql": 4})) == {"sql": 3.5, "python": 2.0}


def test_no_tasks():
    assert skill_averages(review()) == {}
