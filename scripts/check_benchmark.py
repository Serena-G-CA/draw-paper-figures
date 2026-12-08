"""Check the integrity of the synthetic evaluation task inventory."""
import json
from pathlib import Path

tasks = json.loads((Path(__file__).resolve().parents[1] / "benchmark/tasks.json").read_text(encoding="utf-8"))
assert isinstance(tasks, list) and tasks, "empty task inventory"
ids = set()
for task in tasks:
    assert set(task) == {"id", "title", "prompt", "required", "forbidden"}, task
    for key in ("id", "title", "prompt"):
        assert isinstance(task[key], str) and task[key].strip(), (task, key)
    assert task["id"] not in ids, task["id"]
    ids.add(task["id"])
    for key in ("required", "forbidden"):
        values = task[key]
        assert isinstance(values, list) and values
        assert all(isinstance(v, str) and v.strip() for v in values)
        assert len(values) == len(set(values))
print(f"PASS {len(tasks)} evaluation tasks (schema only)")
