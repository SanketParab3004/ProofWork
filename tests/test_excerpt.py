"""Tests for YOUR task: proofwork.report.excerpt."""

from proofwork.report import excerpt


def test_short_text_is_unchanged():
    assert excerpt("a\nb", 3) == "a\nb"


def test_exactly_the_limit_is_unchanged():
    assert excerpt("a\nb\nc", 3) == "a\nb\nc"


def test_long_text_is_cut_and_counted():
    assert excerpt("a\nb\nc\nd\ne", 2) == "a\nb\n... (3 more lines)"


def test_empty_text():
    assert excerpt("", 3) == ""
