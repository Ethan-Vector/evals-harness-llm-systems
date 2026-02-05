from __future__ import annotations

from typing import Dict, List


def citation_coverage(citations: List[str], expected: List[str]) -> Dict[str, float]:
    if not expected:
        return {"citation_recall": 1.0 if not citations else 0.0}
    got = set(citations)
    exp = set(expected)
    return {"citation_recall": len(got & exp) / max(1, len(exp))}
