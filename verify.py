import importlib.util as _ilu
from pathlib import Path as _P

_spec = _ilu.spec_from_file_location("entrymod", _P(__file__).with_name("main.py"))
assert _spec is not None and _spec.loader is not None
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
LINE = _mod.LINE
_RATES = ("1 msat per input token", "2 msat per output token")
for _rate in _RATES:
    assert _rate in LINE, _rate
assert "most of their inference" in LINE and "in Bitcoin" in LINE
assert LINE.endswith("pi402 November 12, 2026.") and len(LINE) <= 200
print("verify OK")
