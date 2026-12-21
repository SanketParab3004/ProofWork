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


def test_scenario_writes_data_and_hides_answer_key(tmp_path, capsys):
    path = tmp_path / "scenario.json"
    path.write_text(json.dumps({
        "company_name": "Tidewell Logistics",
        "industry": "logistics",
        "brief": "A shipping company.",
        "table_name": "shipments",
        "rows": 30,
        "columns": [
            {"name": "shipment_id", "type": "int", "min": 1, "max": 999},
            {"name": "status", "type": "category", "values": ["delivered", "delayed"]},
        ],
        "tasks": [{"title": "Count delays", "description": "D", "skills": ["sql"]}] * 3,
    }), encoding="utf-8")

    assert main(["scenario", str(path)]) == 0
    out = capsys.readouterr().out
    assert "OK: Tidewell Logistics" in out and "task 1: Count delays" in out
    assert "blank" not in out  # answer key stays hidden
    assert (tmp_path / "data.csv").exists() and (tmp_path / "defects.json").exists()


def test_scenario_invalid_file_fails(tmp_path, capsys):
    path = tmp_path / "scenario.json"
    path.write_text('{"company_name": "X"}', encoding="utf-8")
    assert main(["scenario", str(path)]) == 1
    assert "invalid scenario" in capsys.readouterr().out
