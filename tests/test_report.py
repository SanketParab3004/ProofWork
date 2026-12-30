import pytest

from proofwork import manager
from proofwork.cli import main
from proofwork.review import Review
from proofwork.scenario import Scenario


@pytest.fixture
def run(tmp_path):
    scenario = Scenario(
        company_name="Tidewell", industry="logistics", brief="B", table_name="t",
        columns=[{"name": "id", "type": "int"}, {"name": "n", "type": "int"}],
        tasks=[{"title": f"T{i}", "description": "D", "skills": ["sql"]} for i in range(3)],
    )
    (tmp_path / "scenario.json").write_text(scenario.model_dump_json(), encoding="utf-8")
    progress = manager.start(scenario)
    progress.tasks[1].change = "Also sort it."
    progress.tasks[0].submission = str(tmp_path / "submissions" / "task1_q.sql")
    manager.save(progress, tmp_path)
    (tmp_path / "submissions").mkdir()
    (tmp_path / "submissions" / "task1_q.sql").write_text("SELECT 1 <2>", encoding="utf-8")
    (tmp_path / "submissions" / "task1_data.csv").write_text("secretcell", encoding="utf-8")
    review = Review(tasks=[
        {"task": i, "scores": [{"skill": "sql", "level": 3, "evidence": "e"}],
         "strengths": ["<script>x</script>"], "improvements": ["y"]} for i in range(3)])
    (tmp_path / "review.json").write_text(review.model_dump_json(), encoding="utf-8")
    return tmp_path


def test_report_is_written_escaped_and_private(run):
    assert main(["report", str(run)]) == 0
    page = (run / "report.html").read_text(encoding="utf-8")
    assert "not a certificate or work experience" in page
    assert "Also sort it." in page and "3.0 - meets the task" in page
    assert "<script>" not in page and "SELECT 1 &lt;2&gt;" in page
    assert "task1_data.csv" in page and "secretcell" not in page
    assert str(run) not in page


def test_report_needs_a_review(run, capsys):
    (run / "review.json").unlink()
    assert main(["report", str(run)]) == 1
    assert "not found" in capsys.readouterr().out
