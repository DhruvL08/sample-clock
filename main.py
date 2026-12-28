"""Audit sensor timestamps for dropped samples and clock jitter."""

import json
import sys
from pathlib import Path
import math


def run(seconds, hz):
    if hz <= 0:
        raise ValueError("Expected positive frequency")
    gaps, invalid, residuals = [], [], []
    for i, (a, b) in enumerate(zip(seconds, seconds[1:]), 1):
        if b <= a:
            invalid.append(i)
            continue
        periods = max(1, math.floor((b-a)*hz + .5))
        if periods > 1:
            gaps.append(dict(index=i, missing=periods-1))
        residuals.append(((b-a)-periods/hz)*1000)
    return dict(gaps=gaps, non_monotone=invalid,
                rms_jitter_ms=math.sqrt(sum(x*x for x in residuals)/len(residuals))
                if residuals else None)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("example.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(run(**data), indent=2, allow_nan=False))
