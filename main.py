# Balcony-lockout excuse for the missed nine o'clock call, make.fun entry.
from os import environ as _balcony_env_915
from pathlib import Path as _BalconyPath915

_EXCUSE_LINE_915 = "Sorry I missed the 9 AM call — I locked myself out on the balcony, coffee in hand, while my phone rang smugly inside."


def _emit_balcony_excuse_915() -> None:
    _chosen_915 = _balcony_env_915.get("MAKEFUN_OUTPUT_DIR")
    _fallback_915 = "/output" if _BalconyPath915("/output").is_dir() else "."
    _dest_915 = _BalconyPath915(_chosen_915 or _fallback_915)
    _dest_915.mkdir(parents=True, exist_ok=True)
    (_dest_915 / "entry.txt").write_text(_EXCUSE_LINE_915, encoding="utf-8")


if __name__ in {"__main__"}:
    _emit_balcony_excuse_915()
