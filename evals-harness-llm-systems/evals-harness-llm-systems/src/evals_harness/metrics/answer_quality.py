from __future__ import annotations

import re
from typing import Dict


def _tokens(s: str) -> set[str]:
    s = s.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return {t for t in s.split() if t}


def basic_overlap_score(answer: str, reference: str) -> Dict[str, float]:
    """Simple token overlap score. Not perfect, but deterministic and useful as a regression signal."""
    a = _tokens(answer)
    r = _tokens(reference)
    if not r:
        return {"overlap": 0.0}
    return {"overlap": len(a & r) / max(1, len(r))}
