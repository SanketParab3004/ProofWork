"""Command line entry point.

  uv run proofwork check <job_profile.json>   validate + clean the job profile
  uv run proofwork scenario <scenario.json>   validate the scenario, write data.csv
  uv run proofwork start <run_folder>         create progress.json (never overwrites)
  uv run proofwork status <run_folder>        show tasks, the current one, and CHANGE DUE
  uv run proofwork next <run_folder>          assign the next task
  uv run proofwork change <run_folder> <file> record the requirement change (text in a file)
  uv run proofwork submit <run_folder> <path> hand in the current task
  uv run proofwork inspect <run_folder>       facts about the handed-in files
  uv run proofwork review <run_folder> <json> check and save the review, print skill scores
  uv run proofwork report <run_folder>        write report.html from a reviewed run

The skill (Claude/Codex) writes the JSON and plays the manager; these commands
check the files and keep the state, printing a short summary or the error.
"""

import sys
from pathlib import Path

from pydantic import ValidationError

from proofwork import manager, report, review
from proofwork.parser import JobProfile, save_profile
from proofwork.scenario import Scenario, generate, save_dataset

USAGE = "usage: proofwork check|scenario <json> | start|status|next <run> | change|submit|review <run> <file> | inspect|report <run>"


def check(path: Path) -> None:
    profile = JobProfile.model_validate_json(path.read_text(encoding="utf-8"))
    save_profile(profile, path.parent)
    print(f"OK: {profile.title} | {profile.role_family.value} | {profile.seniority.value}")
    print(f"tools: {', '.join(profile.tools) or '-'}")
    print(f"skills: {', '.join(profile.skills) or '-'}")


def scenario(path: Path) -> None:
    sc = Scenario.model_validate_json(path.read_text(encoding="utf-8"))
    rows, defects = generate(sc)
    data = save_dataset(sc, rows, defects, path.parent)
    # Never print the defects: they are the answer key for the review phase.
    print(f"OK: {sc.company_name} ({sc.industry})")
    print(f"dataset: {data} | {len(rows)} rows | columns: {', '.join(c.name for c in sc.columns)}")
    for i, task in enumerate(sc.tasks, 1):
        print(f"task {i}: {task.title}")


def load_scenario(run: Path) -> Scenario:
    return Scenario.model_validate_json((run / "scenario.json").read_text(encoding="utf-8"))


def start(run: Path) -> None:
    if (run / "progress.json").exists():
        raise ValueError("progress.json already exists: use status to continue")
    progress = manager.start(load_scenario(run))
    manager.save(progress, run)
    print(f"OK: started. manager: {progress.manager_name}")


def status(run: Path) -> None:
    sc, progress = load_scenario(run), manager.load(run)
    print(f"manager: {progress.manager_name} | day {progress.day}")
    for i, (task, state) in enumerate(zip(sc.tasks, progress.tasks), 1):
        changed = " (requirement changed)" if state.change else ""
        print(f"task {i}: {state.status.value:9} {task.title}{changed}")
    i = manager.current(progress)
    print(f"current: task {i + 1}" if i is not None else "current: none")
    if manager.change_due(progress):
        print("CHANGE DUE: give one requirement change for the current task now")


def next_task(run: Path) -> None:
    progress = manager.load(run)
    i = manager.assign_next(progress)
    manager.save(progress, run)
    print(f"OK: task {i + 1} assigned on day {progress.day}: {load_scenario(run).tasks[i].title}")


def change(run: Path, text_file: Path) -> None:
    progress = manager.load(run)
    manager.record_change(progress, text_file.read_text(encoding="utf-8"))
    manager.save(progress, run)
    print(f"OK: change recorded for task {progress.change_task + 1}")


def submit(run: Path, work: Path) -> None:
    progress = manager.load(run)
    i = manager.submit(progress, work)
    manager.save(progress, run)
    left = manager.next_pending(progress.tasks)
    print(f"OK: task {i + 1} submitted. {'all tasks done' if left is None else 'next task is ready'}")


def finished_scenario(run: Path) -> Scenario:
    if any(t.status is not manager.Status.SUBMITTED for t in manager.load(run).tasks):
        raise ValueError("submit every task before the review")
    return load_scenario(run)


def inspect(run: Path) -> None:
    sc = finished_scenario(run)
    for i, task in enumerate(sc.tasks):
        print(f"task {i + 1} (index {i}): {task.title} | skills: {', '.join(task.skills)}")
        for line in review.inspect_task(run / "submissions", i, sc):
            print(f"  {line}")


def save_review(run: Path, review_file: Path) -> None:
    sc = finished_scenario(run)
    result = review.Review.model_validate_json(review_file.read_text(encoding="utf-8"))
    review.check_review(result, sc)
    (run / "review.json").write_text(result.model_dump_json(indent=2), encoding="utf-8")
    print("OK: review saved. levels: 1 missing, 2 partial, 3 meets, 4 strong")
    for skill, level in review.skill_averages(result).items():
        print(f"{skill}: {level:.1f}")


def save_report(run: Path) -> None:
    page = report.build_report(run)
    path = run / "report.html"
    path.write_text(page, encoding="utf-8")
    print(f"OK: {path}")


COMMANDS = {
    "check": (check, "job profile", 1),
    "scenario": (scenario, "scenario", 1),
    "start": (start, "file", 1),
    "status": (status, "file", 1),
    "next": (next_task, "file", 1),
    "change": (change, "file", 2),
    "submit": (submit, "file", 2),
    "inspect": (inspect, "file", 1),
    "review": (save_review, "review", 2),
    "report": (save_report, "report", 1),
}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] not in COMMANDS or len(args) - 1 != COMMANDS[args[0]][2]:
        print(USAGE)
        return 2

    run, label, _ = COMMANDS[args[0]]
    paths = [Path(a) for a in args[1:]]
    try:
        run(*paths)
    except FileNotFoundError as err:
        print(f"not found: {err.filename}")
        return 1
    except ValidationError as err:
        print(f"invalid {label}:\n{err}")
        return 1
    except ValueError as err:
        print(f"refused: {err}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
