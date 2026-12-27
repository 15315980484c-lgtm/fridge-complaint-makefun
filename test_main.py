import pathlib

from main import LINE


def test_line_within_gate():
    assert 1 <= len(LINE) <= 280
    assert 90 <= len(LINE) <= 150
    assert LINE.strip()


def test_one_line_and_beats():
    assert "\n" not in LINE
    assert "14 times" in LINE
    assert LINE.endswith("vending machine.")


def test_entry_txt_matches():
    text = pathlib.Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    assert text == LINE
