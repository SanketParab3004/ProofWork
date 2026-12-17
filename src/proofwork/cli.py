"""Command line entry point.

  uv run proofwork check <job_profile.json>   validate + clean the job profile
  uv run proofwork scenario <scenario.json>   validate the scenario, write data.csv

The skill (Claude/Codex) writes the JSON; these commands check it and save
results next to it, printing a short summary or the validation errors.
"""

import sys
from pathlib import Path

from pydantic import ValidationError

from proofwork.parser import JobProfile, save_profile
from proofwork.scenario import Scenario, generate, save_dataset

USAGE = "usage: proofwork check <job_profile.json> | proofwork scenario <scenario.json>"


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


COMMANDS = {"check": (check, "job profile"), "scenario": (scenario, "scenario")}


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2 or args[0] not in COMMANDS:
        print(USAGE)
        return 2

    run, label = COMMANDS[args[0]]
    path = Path(args[1])
    try:
        run(path)
    except FileNotFoundError:
        print(f"not found: {path}")
        return 1
    except ValidationError as err:
        print(f"invalid {label}:\n{err}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
