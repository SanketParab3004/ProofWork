import json

from proofwork.cli import main


def test_check_valid_file_cleans_and_saves(tmp_path, capsys):
    path = tmp_path / "job_profile.json"
    path.write_text(json.dumps({
        "title": "Data Engineer",
        "role_family": "data_engineer",
        "seniority": "mid",
        "tools": ["Airflow", "airflow", "SQL"],
    }), encoding="utf-8")

    assert main(["check", str(path)]) == 0
    assert "OK: Data Engineer" in capsys.readouterr().out
    assert json.loads(path.read_text(encoding="utf-8"))["tools"] == ["airflow", "sql"]


def test_check_invalid_file_fails(tmp_path, capsys):
    path = tmp_path / "job_profile.json"
    path.write_text('{"title": "X", "role_family": "chef", "seniority": "mid"}', encoding="utf-8")

    assert main(["check", str(path)]) == 1
    assert "invalid job profile" in capsys.readouterr().out


def test_missing_file_fails(tmp_path):
    assert main(["check", str(tmp_path / "nope.json")]) == 1


def test_bad_usage():
    assert main([]) == 2
