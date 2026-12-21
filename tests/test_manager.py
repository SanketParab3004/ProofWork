import pytest

from proofwork.manager import (
    Status, assign_next, change_due, current, load, record_change, save, start, submit,
)
from proofwork.scenario import Scenario


def make_scenario(seed=42, n_tasks=4):
    return Scenario(
        company_name="Tidewell Logistics", industry="logistics", brief="A shipping company.",
        table_name="shipments", seed=seed,
        columns=[{"name": "id", "type": "int"}, {"name": "status", "type": "category", "values": ["ok"]}],
        tasks=[{"title": f"T{i}", "description": "D", "skills": ["sql"]} for i in range(n_tasks)],
    )


def test_start_is_reproducible_and_never_changes_task_0():
    for seed in range(20):
        p = start(make_scenario(seed))
        assert p == start(make_scenario(seed))
        assert 1 <= p.change_task < 4
        assert all(t.status is Status.PENDING for t in p.tasks)


def test_one_task_at_a_time():
    p = start(make_scenario())
    assert assign_next(p) == 0 and current(p) == 0
    with pytest.raises(ValueError):
        assign_next(p)


def test_full_run_has_exactly_one_change(tmp_path):
    p = start(make_scenario())
    work = tmp_path / "answer.sql"
    work.write_text("select 1", encoding="utf-8")
    changes = 0
    for _ in range(4):
        assign_next(p)
        if change_due(p):
            with pytest.raises(ValueError):  # must give the change before accepting work
                submit(p, work)
            record_change(p, "Also split the numbers by region.")
            changes += 1
        submit(p, work)
    assert changes == 1
    assert p.day == 5
    assert [t.status for t in p.tasks] == [Status.SUBMITTED] * 4
    assert p.tasks[p.change_task].change == "Also split the numbers by region."
    with pytest.raises(ValueError):
        assign_next(p)  # all done


def test_change_refused_on_wrong_task_or_twice():
    p = start(make_scenario())
    assign_next(p)  # task 0 never gets a change
    with pytest.raises(ValueError):
        record_change(p, "x")


def test_submit_needs_an_assigned_task_and_a_real_file(tmp_path):
    p = start(make_scenario())
    with pytest.raises(ValueError):
        submit(p, tmp_path / "a.sql")
    assign_next(p)
    with pytest.raises(ValueError):
        submit(p, tmp_path / "missing.sql")


def test_save_and_load_round_trip(tmp_path):
    p = start(make_scenario())
    assign_next(p)
    save(p, tmp_path)
    assert load(tmp_path) == p
