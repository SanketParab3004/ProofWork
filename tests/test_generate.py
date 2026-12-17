import csv
import json

from proofwork.scenario import Scenario, generate, save_dataset


def make_scenario(**overrides):
    data = {
        "company_name": "Tidewell Logistics",
        "industry": "logistics",
        "brief": "A shipping company.",
        "table_name": "shipments",
        "rows": 120,
        "columns": [
            {"name": "shipment_id", "type": "int", "min": 1, "max": 99999},
            {"name": "status", "type": "category", "values": ["delivered", "delayed"]},
            {"name": "ship_date", "type": "date"},
            {"name": "weight_kg", "type": "float", "min": 1, "max": 50},
            {"name": "note", "type": "text"},
        ],
        "tasks": [{"title": "T", "description": "D", "skills": ["sql"]}] * 3,
    }
    data.update(overrides)
    return Scenario(**data)


def count(defects, kind, column=None):
    return sum(d["count"] for d in defects if d["type"] == kind and (column is None or d["column"] == column))


def test_same_seed_same_data():
    assert generate(make_scenario()) == generate(make_scenario())


def test_different_seed_different_data():
    assert generate(make_scenario(seed=1))[0] != generate(make_scenario(seed=2))[0]


def test_row_count_includes_duplicates():
    rows, defects = generate(make_scenario())
    assert len(rows) == 120 + count(defects, "duplicate_rows")


def test_blank_counts_match_answer_key():
    rows, defects = generate(make_scenario())
    for name in ["status", "ship_date", "weight_kg", "note"]:
        blanks = sum(1 for r in rows if r[name] == "")
        # duplicates can copy a blank row, so the data may hold a few more than injected
        assert blanks >= count(defects, "blank", name) > 0


def test_id_column_is_never_broken():
    rows, _ = generate(make_scenario())
    assert all(isinstance(r["shipment_id"], int) for r in rows)


def test_has_mixed_dates_upper_case_and_outlier():
    rows, defects = generate(make_scenario())
    assert any("/" in r["ship_date"] for r in rows)
    assert any(r["status"].isupper() for r in rows)
    assert any(r["weight_kg"] == 5000 for r in rows)
    assert count(defects, "outlier", "weight_kg") == 1


def test_save_writes_csv_and_answer_key(tmp_path):
    scenario = make_scenario()
    rows, defects = generate(scenario)
    path = save_dataset(scenario, rows, defects, tmp_path)
    with path.open(encoding="utf-8") as f:
        saved = list(csv.DictReader(f))
    assert len(saved) == len(rows)
    assert list(saved[0]) == ["shipment_id", "status", "ship_date", "weight_kg", "note"]
    assert json.loads((tmp_path / "defects.json").read_text(encoding="utf-8")) == defects


def test_int_outlier_stays_whole_number():
    scenario = make_scenario(columns=[
        {"name": "id", "type": "int", "min": 1, "max": 999},
        {"name": "qty", "type": "int", "min": 1, "max": 20},
    ])
    rows, _ = generate(scenario)
    assert 2000 in [r["qty"] for r in rows]


def test_ids_are_unique_before_duplicates():
    rows, defects = generate(make_scenario())
    ids = [r["shipment_id"] for r in rows]
    assert len(ids) - len(set(ids)) == count(defects, "duplicate_rows")
