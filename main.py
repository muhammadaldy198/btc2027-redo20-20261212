# SPDX-License-Identifier: MIT
"""Write the one-line 2027 Bitcoin and AI-agent forecast to /output/entry.txt.

Survivor: agents pay for most inference in Bitcoin, metered per token
at 1 msat in and 2 msat out (pi402, November 12, 2026). First draft
carried the full per-token clause; the spoken pass cut it to the
rates only, date last, nothing after the pivot.
"""
import pathlib

LINE = "By end-2027, 45% chance agents pay for most of their inference in Bitcoin, metered at 1 msat per input token and 2 msat per output token, pi402 November 12, 2026."
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
