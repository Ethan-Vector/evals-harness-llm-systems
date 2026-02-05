from __future__ import annotations

import time


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def ms_since(t0: float) -> int:
    return int((time.time() - t0) * 1000)
