"""The AI review: Claude writes review.json, this module checks it.

Levels are fixed here so every review uses the same scale:
1 = missing, 2 = partial, 3 = meets the task, 4 = strong.
"""

from pydantic import BaseModel, Field

from proofwork.scenario import Scenario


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
