from main import run
import json
from pathlib import Path

example = json.loads(Path(__file__).with_name("example.json").read_text())
result = run(**example)
assert result["gaps"] == [{"index":3,"missing":2}]
assert result["non_monotone"] == [5]
assert run([0, 1], 1)["rms_jitter_ms"] == 0
print("Checks passed")
