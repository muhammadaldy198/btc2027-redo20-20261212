import pathlib
import subprocess
import sys

LINE = "By end-2027, 45% chance agents pay for most of their inference in Bitcoin, metered at 1 msat per input token and 2 msat per output token, pi402 November 12, 2026."


def test_line_shape():
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE


def test_clean_run_reproduces_line_exactly():
    subprocess.run([sys.executable, "main.py"], check=True)
    text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    assert text == LINE + "\n"


def test_subjects_named_in_line():
    assert "Bitcoin" in LINE and "agents" in LINE
    assert "45% chance" in LINE and "end-2027" in LINE


if __name__ == "__main__":
    test_line_shape()
    test_clean_run_reproduces_line_exactly()
    print("OK len=%d" % len(LINE))
