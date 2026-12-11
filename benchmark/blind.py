"""Sealed paired-review protocol. No generated ratings or independence claims."""
import argparse
import hashlib
import json
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean

WEIGHTS = {"accuracy":25,"narrative":20,"layout":15,"color":10,
           "density":10,"representation":10,"typography":5,"deliverable":5}
CONDITIONS = ("control","skill")
HEX = re.compile(r"[0-9a-f]{64}\Z")
OPAQUE = re.compile(r"[0-9a-f]{24,64}\Z")


def canonical(value):
    s = value.strip().lower().split("#")[0].split("?")[0].rstrip("/")
    m = re.search(r"arxiv\.org/(?:abs|pdf)/([^/]+(?:/[^/]+)?)$",s)
    if m:
        return "arxiv:"+re.sub(r"v\d+$","",m[1].removesuffix(".pdf"))
    if s.startswith(("https://doi.org/","http://doi.org/")):
        return s.split("doi.org/",1)[1]
    return s


def seal(manifest):
    return hashlib.sha256(json.dumps(manifest,sort_keys=True,separators=(",",":"),
                                    ensure_ascii=False).encode()).hexdigest()


def validate(manifest, development):
    if not isinstance(manifest.get("salt"),str) or len(manifest["salt"])<16:
        raise ValueError("private random salt required")
    for key in ("model","skill_commit","budget"):
        if not isinstance(manifest.get(key),str) or not manifest[key].strip():
            raise ValueError("freeze "+key)
    n=manifest["repetitions"]
    if type(n) is not int or n<1:
        raise ValueError("positive repetitions required")
    raters=manifest["raters"]
    if len(raters)<2 or len(set(raters))!=len(raters) or not all(isinstance(x,str) and x for x in raters):
        raise ValueError("at least two distinct raters required")
    blocked={canonical(x[k]) for x in development for k in ("paper","url") if x.get(k)}
    seen, cases = set(), {}
    for case in manifest["cases"]:
        pid=case["paper_id"]
        aliases=case["aliases"]
        if not isinstance(pid,str) or not pid or pid in cases or not isinstance(aliases,list) or not aliases:
            raise ValueError("one unique case per paper family; declare aliases")
        if not all(isinstance(a,str) and a.strip() for a in aliases):
            raise ValueError("invalid paper alias")
        keys={canonical(a) for a in aliases}|{canonical(pid)}
        if keys & (blocked|seen):
            raise ValueError("paper family overlaps development or another case")
        seen.update(keys)
        width=case["width_pt"]
        if type(width) not in (int,float) or not math.isfinite(width) or not 72<=width<=1200:
            raise ValueError("invalid insertion width")
        if not HEX.fullmatch(case["input_sha256"]) or not str(case["figure"]).strip():
            raise ValueError("freeze text-only input digest and figure")
        cases[pid]=case
    if not cases:
        raise ValueError("empty held-out set")
    return cases


def inventory(manifest, commitment, development, runs):
    if commitment!=seal(manifest):
        raise ValueError("manifest commitment mismatch")
    cases=validate(manifest,development)
    expected={(p,c,i) for p in cases for c in CONDITIONS for i in range(manifest["repetitions"])}
    by_id, seen = {}, set()
    for row in runs:
        blind=row["blind_id"]
        key=(row["paper_id"],row["condition"],row["repeat"])
        if not OPAQUE.fullmatch(blind) or blind in by_id or key not in expected or key in seen:
            raise ValueError("invalid, duplicate or unexpected run")
        outcome=row["outcome"]
        if outcome not in ("rendered","failed"):
            raise ValueError("declare rendered or failed")
        if outcome=="rendered" and not HEX.fullmatch(row.get("artifact_sha256","")):
            raise ValueError("freeze rendered artifact digest")
        if outcome=="failed" and not row.get("reason"):
            raise ValueError("record failure reason")
        by_id[blind]=row
        seen.add(key)
    if seen!=expected:
        raise ValueError("missing paired runs, including failures")
    return cases,by_id


def packet(manifest, commitment, development, runs):
    cases,by_id=inventory(manifest,commitment,development,runs)
    return [{"blind_id":k,"width_pt":cases[v["paper_id"]]["width_pt"],
             "artifact_sha256":v["artifact_sha256"]}
            for k,v in sorted(by_id.items()) if v["outcome"]=="rendered"]


def score(manifest, commitment, development, runs, ratings):
    cases,by_id=inventory(manifest,commitment,development,runs)
    raters=set(manifest["raters"])
    observations={}
    for row in ratings:
        blind,rater=row["blind_id"],row["rater"]
        key=(blind,rater)
        if blind not in by_id or by_id[blind]["outcome"]!="rendered" or rater not in raters or key in observations:
            raise ValueError("unexpected or duplicate rating")
        vals=row["ratings"]
        if set(vals)!=set(WEIGHTS) or any(v is not None and (type(v) is not int or not 0<=v<=5) for v in vals.values()):
            raise ValueError("ratings must be 0–5 or null for every criterion")
        if type(row["hard_failure"]) is not bool or not isinstance(row.get("evidence"),str) or not row["evidence"].strip():
            raise ValueError("record hard-failure decision and review evidence")
        observations[key]=row
    rows=[]
    by_paper = defaultdict(lambda: defaultdict(list))
    by_condition = defaultdict(list)
    for blind,run in sorted(by_id.items()):
        reviews=[observations.get((blind,r)) for r in sorted(raters)]
        rendered=run["outcome"]=="rendered"
        complete=rendered and all(review is not None and all(v is not None for v in review["ratings"].values()) for review in reviews)
        hard=any(review and review["hard_failure"] for review in reviews)
        totals=[sum(WEIGHTS[k]*v/5 for k,v in review["ratings"].items()) for review in reviews] if complete else []
        row = {"paper_id":run["paper_id"],"condition":run["condition"],"blind_id":blind,
                     "rendered":rendered,"complete":complete,"hard_failure":hard,
                     "valid":False if not rendered or hard else True if complete else None,
                     "score":mean(totals) if totals else None,
                     "rater_range":max(totals)-min(totals) if totals else None}
        rows.append(row)
        by_paper[row["paper_id"]][row["condition"]].append(row)
        by_condition[row["condition"]].append(row)
    paired=[]
    for pid in cases:
        groups=by_paper[pid]
        # Only fully rated, scientifically valid paired papers enter the numeric quality contrast.
        eligible=all(x["valid"] is True for group in groups.values() for x in group)
        paired.append({"paper_id":pid,"eligible":eligible,
                       "delta":mean(x["score"] for x in groups["skill"])-mean(x["score"] for x in groups["control"]) if eligible else None})
    deltas=[x["delta"] for x in paired if x["eligible"]]
    return {"papers":len(cases),"paired_eligible":len(deltas),"mean_delta":mean(deltas) if deltas else None,
            "conditions":{c:{"runs":len(g),"render_failures":sum(not x["rendered"] for x in g),
                            "hard_failures":sum(x["hard_failure"] for x in g),
                            "incomplete_reviews":sum(x["rendered"] and not x["complete"] for x in g)}
                          for c, g in ((c, by_condition[c]) for c in CONDITIONS)},
            "paired":paired,"runs":rows,
            "scope":"Descriptive complete valid paper-level contrasts only; all failures retained. No independence, blinding, artifact integrity or causal claim established by software."}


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
