"""Command line entry point: `uv run proofwork check <job_profile.json>`.

The skill (Claude/Codex) writes the JSON; this checks it, saves the cleaned
version back, and prints a short summary or the validation errors.
"""

import sys
from pathlib import Path

from pydantic import ValidationError

from proofwork.parser import JobProfile, save_profile


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2 or args[0] != "check":
        print("usage: proofwork check <job_profile.json>")
        return 2

    path = Path(args[1])
    try:
        profile = JobProfile.model_validate_json(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"not found: {path}")
        return 1
    except ValidationError as err:
        print(f"invalid job profile:\n{err}")
        return 1

    save_profile(profile, path.parent)
    print(f"OK: {profile.title} | {profile.role_family.value} | {profile.seniority.value}")
    print(f"tools: {', '.join(profile.tools) or '-'}")
    print(f"skills: {', '.join(profile.skills) or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
