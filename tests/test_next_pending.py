"""Tests for YOUR task: proofwork.manager.next_pending."""

from proofwork.manager import Status, TaskState, next_pending


def tasks(*statuses):
    return [TaskState(status=s) for s in statuses]


def test_first_task_when_nothing_started():
    assert next_pending(tasks(Status.PENDING, Status.PENDING)) == 0


def test_skips_tasks_that_are_not_pending():
    assert next_pending(tasks(Status.SUBMITTED, Status.ASSIGNED, Status.PENDING)) == 2


def test_none_when_everything_is_done():
    assert next_pending(tasks(Status.SUBMITTED, Status.SUBMITTED)) is None


def test_none_for_empty_list():
    assert next_pending([]) is None
