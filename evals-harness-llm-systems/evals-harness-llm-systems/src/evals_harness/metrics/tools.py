from __future__ import annotations

from typing import Any, Dict, List


def tool_call_match(got: List[Dict[str, Any]], expected: List[Dict[str, Any]]) -> Dict[str, float]:
    """Loose matching: tool name must match; expected args must be subset of got args."""
    if not expected:
        return {"tool_call_recall": 1.0 if not got else 0.0}

    matched = 0
    for e in expected:
        for g in got:
            if g.get("tool") != e.get("tool"):
                continue
            exp_args = e.get("arguments") or {}
            got_args = g.get("arguments") or {}
            ok = all(got_args.get(k) == v for k, v in exp_args.items())
            if ok:
                matched += 1
                break

    return {"tool_call_recall": matched / max(1, len(expected))}
