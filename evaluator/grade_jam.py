# SPDX-License-Identifier: Apache-2.0
"""Automated 60% grader for synapse-runner-jam single-file HTML5 entries."""

from __future__ import annotations

import json
import re
from pathlib import Path

MAX_BYTES = 65536
_EXT_URL_RE = re.compile(r"https?://", re.IGNORECASE)


def grade_entry(html_path: Path) -> dict[str, object]:
    raw = html_path.read_bytes()
    text = raw.decode("utf-8", errors="replace")
    checks = {
        "under_64kb": len(raw) <= MAX_BYTES,
        "has_canvas": "<canvas" in text.lower(),
        "has_lang": 'lang="' in text.lower(),
        "has_aria_label": "aria-label=" in text.lower(),
        "has_live_region": "aria-live=" in text.lower(),
        "zero_external_urls": _EXT_URL_RE.search(text) is None,
    }
    score = round((sum(1 for v in checks.values() if v) / len(checks)) * 60, 2)
    return {"bytes": len(raw), "checks": checks, "auto_score_of_60": score}


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    print(json.dumps(grade_entry(root / "par_bot" / "index.html"), indent=2))
