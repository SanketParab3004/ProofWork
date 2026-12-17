"""Tests for YOUR task: proofwork.scenario.add_duplicates."""

import random

from proofwork.scenario import add_duplicates

ROWS = [{"id": 1}, {"id": 2}, {"id": 3}, {"id": 4}]


def test_adds_n_rows():
    result = add_duplicates(ROWS, random.Random(42), 3)
    assert len(result) == len(ROWS) + 3


def test_every_row_is_one_of_the_originals():
    result = add_duplicates(ROWS, random.Random(42), 3)
    assert all(row in ROWS for row in result)


def test_original_list_is_not_changed():
    before = list(ROWS)
    add_duplicates(ROWS, random.Random(42), 3)
    assert ROWS == before


def test_same_seed_gives_same_result():
    a = add_duplicates(ROWS, random.Random(7), 2)
    b = add_duplicates(ROWS, random.Random(7), 2)
    assert a == b


def test_zero_duplicates_returns_a_copy():
    result = add_duplicates(ROWS, random.Random(1), 0)
    assert result == ROWS
    assert result is not ROWS
