"""The AI manager's memory: which task is where, saved in workspace/<run>/progress.json.

Claude plays the manager (all the words). Python owns the state and the rules:
one task at a time, exactly one requirement change per run, and no progress is
ever overwritten. Tasks are referred to by their index in scenario.json.
"""

import random
from enum import Enum
from pathlib import Path

from pydantic import BaseModel

from proofwork.scenario import Scenario

MANAGER_NAMES = ["Priya Nair", "Daniel Okafor", "Mei Lin", "Carlos Rivera", "Sara Haddad", "Tom Becker"]


class Status(str, Enum):
    PENDING = "pending"  # not given to the user yet
    ASSIGNED = "assigned"  # the user is working on it
    SUBMITTED = "submitted"  # the user handed it in


class TaskState(BaseModel):
    status: Status = Status.PENDING
    assigned_day: int | None = None
    submitted_day: int | None = None
    submission: str | None = None  # path to the user's work
    change: str | None = None  # the manager's requirement change, if this task got one


class Progress(BaseModel):
    manager_name: str
    day: int = 1  # simulated workday, moves forward on each submission
    change_task: int  # index of the task that gets a requirement change
    tasks: list[TaskState]


def start(scenario: Scenario) -> Progress:
    """Fresh progress: all tasks pending. The seed picks the manager and the changed task."""
    rng = random.Random(scenario.seed)
    return Progress(
        manager_name=rng.choice(MANAGER_NAMES),
        change_task=rng.randrange(1, len(scenario.tasks)),  # never task 0: start with a normal task
        tasks=[TaskState() for _ in scenario.tasks],
    )


def next_pending(tasks: list[TaskState]) -> int | None:
    """Index of the first task that is still pending, or None if there is none."""
    for i, task in enumerate(tasks):
        if task.status is Status.PENDING:
            return i
    return None


def current(progress: Progress) -> int | None:
    """Index of the task the user is working on now, or None."""
    for i, task in enumerate(progress.tasks):
        if task.status is Status.ASSIGNED:
            return i
    return None


def change_due(progress: Progress) -> bool:
    """True when the manager must change a requirement of the current task now."""
    i = current(progress)
    return i == progress.change_task and progress.tasks[i].change is None


def assign_next(progress: Progress) -> int:
    if current(progress) is not None:
        raise ValueError("finish the current task before starting a new one")
    i = next_pending(progress.tasks)
    if i is None:
        raise ValueError("all tasks are done")
    progress.tasks[i].status = Status.ASSIGNED
    progress.tasks[i].assigned_day = progress.day
    return i


def record_change(progress: Progress, text: str) -> None:
    if not change_due(progress):
        raise ValueError("no requirement change is due now")
    if not text.strip():
        raise ValueError("the change text is empty")
    progress.tasks[progress.change_task].change = text.strip()


def submit(progress: Progress, submission: Path) -> int:
    i = current(progress)
    if i is None:
        raise ValueError("no task is assigned")
    if change_due(progress):
        raise ValueError("the manager has a requirement change to give first")
    if not submission.exists():
        raise ValueError(f"submission not found: {submission}")
    task = progress.tasks[i]
    task.status = Status.SUBMITTED
    task.submission = str(submission)
    task.submitted_day = progress.day
    progress.day += 1
    return i


def load(folder: Path) -> Progress:
    return Progress.model_validate_json((folder / "progress.json").read_text(encoding="utf-8"))


def save(progress: Progress, folder: Path) -> None:
    (folder / "progress.json").write_text(progress.model_dump_json(indent=2), encoding="utf-8")
