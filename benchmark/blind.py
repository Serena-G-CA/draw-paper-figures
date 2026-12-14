"""Sealed paired-review protocol. No generated ratings or independence claims."""
import argparse
import hashlib
import json
import math
import random
import re
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from statistics import mean, median, stdev

WEIGHTS = {"accuracy":25,"narrative":20,"layout":15,"color":10,
           "density":10,"representation":10,"typography":5,"deliverable":5}
CONDITIONS = ("control","skill")
HEX = re.compile(r"[0-9a-f]{64}\Z")
OPAQUE = re.compile(r"[0-9a-f]{24,64}\Z")
MANIFEST_KEYS = {"salt", "model", "skill_commit", "budget", "repetitions", "raters", "cases"}
CASE_KEYS = {"paper_id", "aliases", "figure", "width_pt", "input_sha256"}


def canonical(value):
    if not isinstance(value, str):
        raise ValueError("paper identifiers and aliases must be strings")
    s = value.strip().lower().split("#")[0].split("?")[0].rstrip("/")
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([^/]+(?:/[^/]+)?)$", s)
    if m:
        return "arxiv:" + re.sub(r"v\d+$", "", m[1].removesuffix(".pdf"))
    if s.startswith(("https://doi.org/", "http://doi.org/")):
        return "doi:" + s.split("doi.org/", 1)[1]
    if s.startswith("doi:"):
        return s
    return s

def seal(manifest):
    return hashlib.sha256(json.dumps(manifest,sort_keys=True,separators=(",",":"),
                                    ensure_ascii=False).encode()).hexdigest()


def validate(manifest, development):
    if not isinstance(manifest, dict) or set(manifest) != MANIFEST_KEYS:
        raise ValueError("manifest must contain exactly the documented top-level fields")
    if not isinstance(manifest["salt"], str) or len(manifest["salt"]) < 16:
        raise ValueError("private random salt required")
    for key in ("model", "skill_commit", "budget"):
        if not isinstance(manifest[key], str) or not manifest[key].strip():
            raise ValueError("freeze " + key)
    n = manifest["repetitions"]
    if type(n) is not int or n < 1:
        raise ValueError("positive integer repetitions required")
    raters = manifest["raters"]
    if (not isinstance(raters, list) or len(raters) < 2
            or not all(isinstance(x, str) and x.strip() for x in raters)
            or len(set(raters)) != len(raters)):
        raise ValueError("at least two distinct nonempty raters required")
    if not isinstance(development, list):
        raise ValueError("development corpus must be a list")
    blocked = set()
    for item in development:
        if not isinstance(item, dict):
            raise ValueError("development corpus entries must be objects")
        for key in ("paper", "url"):
            if item.get(key):
                blocked.add(canonical(item[key]))
    raw_cases = manifest["cases"]
    if not isinstance(raw_cases, list):
        raise ValueError("cases must be a list")
    seen, cases = set(), {}
    for case in raw_cases:
        if not isinstance(case, dict) or set(case) != CASE_KEYS:
            raise ValueError("each case must contain exactly the documented fields")
        pid, aliases = case["paper_id"], case["aliases"]
        if not isinstance(pid, str) or not pid.strip() or pid in cases:
            raise ValueError("paper_id must be unique and nonempty")
        if not isinstance(aliases, list) or not aliases:
            raise ValueError("each paper family requires aliases")
        if not all(isinstance(a, str) and a.strip() for a in aliases):
            raise ValueError("invalid paper alias")
        alias_keys = [canonical(a) for a in aliases]
        if len(set(alias_keys)) != len(alias_keys):
            raise ValueError("duplicate aliases within a paper family")
        keys = {canonical(pid), *alias_keys}
        if keys & (blocked | seen):
            raise ValueError("paper family overlaps development or another case")
        seen.update(keys)
        width = case["width_pt"]
        if type(width) not in (int, float) or not math.isfinite(width) or not 72 <= width <= 1200:
            raise ValueError("invalid insertion width")
        if not isinstance(case["figure"], str) or not case["figure"].strip():
            raise ValueError("freeze figure identifier")
        if not isinstance(case["input_sha256"], str) or not HEX.fullmatch(case["input_sha256"]):
            raise ValueError("freeze text-only input digest")
        cases[pid] = case
    if not cases:
        raise ValueError("empty held-out set")
    return cases

def inventory(manifest, commitment, development, runs):
    if commitment != seal(manifest):
        raise ValueError("manifest commitment mismatch")
    cases = validate(manifest, development)
    if not isinstance(runs, list):
        raise ValueError("runs must be a list")
    expected = {(p, c, i) for p in cases for c in CONDITIONS
                for i in range(manifest["repetitions"])}
    by_id, seen = {}, set()
    for row in runs:
        if not isinstance(row, dict):
            raise ValueError("each run must be an object")
        required = {"blind_id", "paper_id", "condition", "repeat", "outcome"}
        if not required <= set(row) or set(row) - (required | {"artifact_sha256", "reason"}):
            raise ValueError("run has missing or unknown fields")
        blind = row["blind_id"]
        if (not isinstance(blind, str) or not OPAQUE.fullmatch(blind) or blind in by_id
                or not isinstance(row["paper_id"], str)
                or row["condition"] not in CONDITIONS
                or type(row["repeat"]) is not int):
            raise ValueError("invalid, duplicate or unexpected run")
        key = (row["paper_id"], row["condition"], row["repeat"])
        if key not in expected or key in seen:
            raise ValueError("invalid, duplicate or unexpected run")
        outcome = row["outcome"]
        if outcome not in ("rendered", "failed"):
            raise ValueError("declare rendered or failed")
        if outcome == "rendered":
            if ("reason" in row or not isinstance(row.get("artifact_sha256"), str)
                    or not HEX.fullmatch(row["artifact_sha256"])):
                raise ValueError("freeze rendered artifact digest only")
        elif ("artifact_sha256" in row or not isinstance(row.get("reason"), str)
              or not row["reason"].strip()):
            raise ValueError("record a nonempty failure reason only")
        by_id[blind] = row
        seen.add(key)
    if seen != expected:
        raise ValueError("missing paired runs, including failures")
    return cases, by_id

def packet(manifest, commitment, development, runs):
    cases,by_id=inventory(manifest,commitment,development,runs)
    return [{"blind_id":k,"width_pt":cases[v["paper_id"]]["width_pt"],
             "artifact_sha256":v["artifact_sha256"]}
            for k,v in sorted(by_id.items()) if v["outcome"]=="rendered"]


def _quantile(sorted_values, probability):
    if not sorted_values:
        raise ValueError("quantile requires values")
    position = (len(sorted_values) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)
    fraction = position - lower
    return sorted_values[lower] * (1 - fraction) + sorted_values[upper] * fraction


def _bootstrap_mean_interval(values, samples=5000, seed=20261214):
    """Deterministic percentile interval resampling papers, never individual runs."""
    if len(values) < 2:
        return None
    rng = random.Random(seed)
    estimates = sorted(mean(rng.choice(values) for _ in values) for _ in range(samples))
    return {"level": 0.95, "lower": round(_quantile(estimates, 0.025), 4),
            "upper": round(_quantile(estimates, 0.975), 4), "resamples": samples,
            "unit": "paper"}


def _quadratic_weighted_kappa(pairs):
    """Quadratic weighted Cohen kappa for paired ordinal 0–5 ratings."""
    if len(pairs) < 2:
        return None
    size = 6
    observed = [[0] * size for _ in range(size)]
    left = [0] * size
    right = [0] * size
    for a, b in pairs:
        observed[a][b] += 1
        left[a] += 1
        right[b] += 1
    n = len(pairs)
    observed_agreement = sum(
        (1 - ((i - j) / 5) ** 2) * observed[i][j]
        for i in range(size) for j in range(size)
    ) / n
    expected_agreement = sum(
        (1 - ((i - j) / 5) ** 2) * left[i] * right[j]
        for i in range(size) for j in range(size)
    ) / (n * n)
    if 1 - expected_agreement <= 1e-12:
        return None
    return round((observed_agreement - expected_agreement) / (1 - expected_agreement), 4)


def _rater_agreement(observations, raters, by_id):
    pairs = list(combinations(sorted(raters), 2))
    ordinal = {}
    for criterion in WEIGHTS:
        pair_results = []
        for left_rater, right_rater in pairs:
            values = []
            for blind in sorted(by_id):
                left = observations.get((blind, left_rater))
                right = observations.get((blind, right_rater))
                if left is None or right is None:
                    continue
                a, b = left["ratings"][criterion], right["ratings"][criterion]
                if a is not None and b is not None:
                    values.append((a, b))
            pair_results.append({"raters": [left_rater, right_rater], "n": len(values),
                                 "quadratic_weighted_kappa": _quadratic_weighted_kappa(values)})
        defined = [x["quadratic_weighted_kappa"] for x in pair_results
                   if x["quadratic_weighted_kappa"] is not None]
        ordinal[criterion] = {"pairwise": pair_results,
                              "mean_defined_kappa": round(mean(defined), 4) if defined else None}
    hard_pairs = []
    for left_rater, right_rater in pairs:
        values = []
        for blind in sorted(by_id):
            left = observations.get((blind, left_rater))
            right = observations.get((blind, right_rater))
            if left is not None and right is not None:
                values.append(left["hard_failure"] == right["hard_failure"])
        hard_pairs.append({"raters": [left_rater, right_rater], "n": len(values),
                           "exact_agreement": round(sum(values) / len(values), 4) if values else None})
    defined_hard = [x["exact_agreement"] for x in hard_pairs if x["exact_agreement"] is not None]
    return {"ordinal_criteria": ordinal,
            "hard_failure_exact_agreement": hard_pairs,
            "mean_hard_failure_exact_agreement": round(mean(defined_hard), 4) if defined_hard else None,
            "scope": "Pairwise descriptive agreement only. Undefined kappa is null, not zero; agreement does not establish validity."}


def _criterion_means(observations, raters, by_id):
    result = {}
    for condition in CONDITIONS:
        result[condition] = {}
        for criterion in WEIGHTS:
            values = [review["ratings"][criterion]
                      for blind, run in by_id.items() if run["condition"] == condition
                      and run["outcome"] == "rendered" for rater in raters
                      if (review := observations.get((blind, rater))) is not None
                      and review["ratings"][criterion] is not None]
            result[condition][criterion] = {
                "n": len(values), "mean": round(mean(values), 4) if values else None}
    return result


def score(manifest, commitment, development, runs, ratings):
    cases, by_id = inventory(manifest, commitment, development, runs)
    raters = set(manifest["raters"])
    if not isinstance(ratings, list):
        raise ValueError("ratings must be a list")
    observations = {}
    for row in ratings:
        if not isinstance(row, dict) or set(row) != {"blind_id", "rater", "ratings", "hard_failure", "evidence"}:
            raise ValueError("rating rows must contain exactly the documented fields")
        blind, rater = row["blind_id"], row["rater"]
        if not isinstance(blind, str) or not isinstance(rater, str):
            raise ValueError("blind_id and rater must be strings")
        key = (blind, rater)
        if (blind not in by_id or by_id[blind]["outcome"] != "rendered"
                or rater not in raters or key in observations):
            raise ValueError("unexpected or duplicate rating")
        vals = row["ratings"]
        if (not isinstance(vals, dict) or set(vals) != set(WEIGHTS)
                or any(v is not None and (type(v) is not int or not 0 <= v <= 5)
                       for v in vals.values())):
            raise ValueError("ratings must be 0–5 or null for every criterion")
        evidence = row["evidence"]
        if (type(row["hard_failure"]) is not bool or not isinstance(evidence, str)
                or not evidence.strip() or len(evidence) > 2000):
            raise ValueError("record a Boolean hard-failure decision and review evidence (max 2000 chars)")
        observations[key] = row

    rows = []
    by_paper = defaultdict(lambda: defaultdict(list))
    by_condition = defaultdict(list)
    for blind, run in sorted(by_id.items()):
        reviews = [observations.get((blind, r)) for r in sorted(raters)]
        rendered = run["outcome"] == "rendered"
        complete = rendered and all(
            review is not None and all(v is not None for v in review["ratings"].values())
            for review in reviews)
        hard = any(review and review["hard_failure"] for review in reviews)
        totals = ([sum(WEIGHTS[k] * v / 5 for k, v in review["ratings"].items())
                   for review in reviews] if complete else [])
        row = {"paper_id": run["paper_id"], "condition": run["condition"], "blind_id": blind,
               "rendered": rendered, "complete": complete, "hard_failure": hard,
               "valid": False if not rendered or hard else True if complete else None,
               "score": mean(totals) if totals else None,
               "rater_range": max(totals) - min(totals) if totals else None}
        rows.append(row)
        by_paper[row["paper_id"]][row["condition"]].append(row)
        by_condition[row["condition"]].append(row)

    paired = []
    for pid in cases:
        groups = by_paper[pid]
        eligible = all(x["valid"] is True for group in groups.values() for x in group)
        control_mean = mean(x["score"] for x in groups["control"]) if eligible else None
        skill_mean = mean(x["score"] for x in groups["skill"]) if eligible else None
        paired.append({"paper_id": pid, "eligible": eligible,
                       "control_mean": round(control_mean, 4) if control_mean is not None else None,
                       "skill_mean": round(skill_mean, 4) if skill_mean is not None else None,
                       "delta": round(skill_mean - control_mean, 4) if eligible else None})
    deltas = [x["delta"] for x in paired if x["eligible"]]
    return {
        "papers": len(cases), "paired_eligible": len(deltas),
        "mean_delta": round(mean(deltas), 4) if deltas else None,
        "paired_summary": {
            "mean_delta": round(mean(deltas), 4) if deltas else None,
            "median_delta": round(median(deltas), 4) if deltas else None,
            "sample_sd_delta": round(stdev(deltas), 4) if len(deltas) >= 2 else None,
            "bootstrap_95_ci": _bootstrap_mean_interval(deltas),
            "unit": "paper",
            "interpretation": "Descriptive uncertainty interval; not a significance test or proof of generalization."},
        "conditions": {
            c: {"runs": len(g), "render_failures": sum(not x["rendered"] for x in g),
                "hard_failures": sum(x["hard_failure"] for x in g),
                "incomplete_reviews": sum(x["rendered"] and not x["complete"] for x in g),
                "missing_rater_forms": sum(
                    max(0, len(raters) - sum((blind, rater) in observations for rater in raters))
                    for blind, run in by_id.items() if run["condition"] == c and run["outcome"] == "rendered")}
            for c, g in ((c, by_condition[c]) for c in CONDITIONS)},
        "criterion_means": _criterion_means(observations, raters, by_id),
        "rater_agreement": _rater_agreement(observations, raters, by_id),
        "paired": paired, "runs": rows,
        "scope": "Descriptive complete valid paper-level contrasts only; all failures retained. No independence, blinding, artifact integrity or causal claim established by software."}

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=("seal","packet","score"))
    p.add_argument("manifest")
    p.add_argument("--commitment")
    p.add_argument("--development",default="benchmark/real_papers/corpus.json")
    p.add_argument("--runs")
    p.add_argument("--ratings")
    a=p.parse_args()
    m=load(a.manifest)
    dev=load(a.development)
    if a.command=="seal":
        validate(m,dev)
        result=seal(m)
    else:
        if not a.commitment or not a.runs or (a.command=="score" and not a.ratings):
            p.error("commitment, runs and (for score) ratings are required")
        args=(m,a.commitment,dev,load(a.runs))
        result=packet(*args) if a.command=="packet" else score(*args,load(a.ratings))
    print(json.dumps(result,indent=2,ensure_ascii=False))


if __name__=="__main__":
    main()
