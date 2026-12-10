"""Tests for YOUR task: proofwork.parser.save_profile.

tmp_path is a pytest helper: a fresh empty folder for each test, deleted afterwards.
"""

from proofwork.parser import JobProfile, save_profile


def make_profile():
    return JobProfile(
        title="Junior Data Analyst",
        role_family="data_analyst",
        seniority="junior",
        tools=["SQL", "Python"],
    )


def test_saves_file_named_job_profile_json(tmp_path):
    path = save_profile(make_profile(), tmp_path)
    assert path == tmp_path / "job_profile.json"
    assert path.exists()


def test_creates_missing_folder(tmp_path):
    folder = tmp_path / "run-001"  # does not exist yet
    path = save_profile(make_profile(), folder)
    assert path.exists()


def test_saved_file_loads_back_the_same(tmp_path):
    profile = make_profile()
    path = save_profile(profile, tmp_path)
    loaded = JobProfile.model_validate_json(path.read_text(encoding="utf-8"))
    assert loaded == profile
