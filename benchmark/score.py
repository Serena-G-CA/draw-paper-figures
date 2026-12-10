"""Score blinded human annotations; never infer scientific correctness from labels."""
import argparse
import json
from collections import defaultdict
from statistics import mean

def score(tasks, rows):
    index = {t["id"]: t for t in tasks}
    if len(index) != len(tasks) or not index:
        raise ValueError("duplicate or empty task IDs")
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        task = index[row["task"]]
        condition, run = row["condition"], row["run"]
        if not isinstance(condition, str) or not condition or not isinstance(run, str) or not run:
            raise ValueError("condition and run must be nonempty strings")
        key = (task["id"], condition, run)
        if key in seen:
            raise ValueError("duplicate annotation")
        seen.add(key)
        for field in ("required", "forbidden"):
            labels = row[field]
            if set(labels) != set(task[field]) or any(type(v) is not bool for v in labels.values()):
                raise ValueError("annotation must cover all relations with booleans")
        req = row["required"]
        forbidden = row["forbidden"]
        groups[(task["id"], condition)].append({
            "recall": sum(req.values()) / len(req),
            "violations": sum(forbidden.values()),
            "valid": all(req.values()) and not any(forbidden.values())
        })
    conditions = sorted({c for _, c in groups})
    if not conditions:
        raise ValueError("no annotations")
    if any((t, c) not in groups for t in index for c in conditions):
        raise ValueError("incomplete task-condition coverage")
    by_task = {}
    for (t, c), values in sorted(groups.items()):
        by_task.setdefault(t, {})[c] = {
            "runs": len(values),
            **{k: mean(v[k] for v in values) for k in ("recall", "violations", "valid")}
        }
    summary = {c: {k: mean(v[c][k] for v in by_task.values())
                   for k in ("recall", "violations", "valid")} for c in conditions}
    return {"tasks": len(index), "conditions": summary, "per_task": by_task,
            "scope": "Descriptive task-macro averages of human annotations; no statistical or causal inference."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tasks")
    parser.add_argument("annotations")
    args = parser.parse_args()
    with open(args.tasks, encoding="utf-8") as f:
        tasks = json.load(f)
    with open(args.annotations, encoding="utf-8") as f:
        rows = json.load(f)
    print(json.dumps(score(tasks, rows), indent=2))

if __name__ == "__main__":
    main()
