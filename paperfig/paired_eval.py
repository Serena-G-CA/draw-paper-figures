"""Aggregate independently rated, matched held-out comparisons without inventing results."""
import argparse
import json
from pathlib import Path

WEIGHTS={"accuracy":25,"narrative":20,"layout":15,"color":10,"density":10,
         "representation":10,"typography":5,"deliverable":5}

def score(ratings):
    if not isinstance(ratings,dict) or set(ratings)!=set(WEIGHTS):
        raise ValueError("Every rubric dimension must be rated")
    if any(type(x) is not int or not 0<=x<=5 for x in ratings.values()):
        raise ValueError("Ratings must be integers 0–5")
    return sum(WEIGHTS[k]*ratings[k]/5 for k in WEIGHTS)

def aggregate(records, development_ids):
    """Paper IDs must be canonical family IDs, assigned by an independent curator."""
    if not isinstance(records,list) or not records: raise ValueError("No completed comparisons")
    seen=set(); pairs=[]; failures={"baseline":0,"skill":0}
    for r in records:
        paper=r["paper_family"]
        if not isinstance(paper,str) or not paper or paper in development_ids or paper in seen:
            raise ValueError("Development leakage or repeated paper family: "+str(paper))
        seen.add(paper)
        if r.get("split")!="held-out" or r.get("frozen_before_reveal") is not True:
            raise ValueError("Comparison is not marked held-out and frozen")
        budget=r["budget"]
        if not isinstance(budget,dict) or not {"model","tokens","seconds","tools"}<=set(budget):
            raise ValueError("Record common budget and model")
        if any(type(budget[k]) is not int or budget[k]<=0 for k in ("tokens","seconds")):
            raise ValueError("Invalid token/time budget")
        if not isinstance(budget["model"],str) or not budget["model"] or not isinstance(budget["tools"],list):
            raise ValueError("Invalid common model/tools")
        reviewers=r["reviewers"]
        if len(reviewers)!=2 or len({x["id"] for x in reviewers})!=2:
            raise ValueError("Two distinct independent reviewers required")
        if any(not isinstance(x["id"],str) or not x["id"] for x in reviewers):
            raise ValueError("Reviewer IDs must be nonempty")
        arm_scores={}
        for arm in ("baseline","skill"):
            values=[]
            for reviewer in reviewers:
                item=reviewer[arm]
                if type(item["hard_failure"]) is not bool: raise ValueError("Record hard failure explicitly")
                values.append(score(item["ratings"]))
            failed=any(x[arm]["hard_failure"] for x in reviewers)
            failures[arm]+=int(failed)
            arm_scores[arm]={"reviewer_scores":values,"hard_failure":failed,
                "mean":None if failed else sum(values)/2}
        valid=all(arm_scores[a]["mean"] is not None for a in arm_scores)
        pairs.append({"paper_family":paper,"arms":arm_scores,
                      "delta":arm_scores["skill"]["mean"]-arm_scores["baseline"]["mean"] if valid else None})
    deltas=[p["delta"] for p in pairs if p["delta"] is not None]
    return {"papers":len(pairs),"valid_pairs":len(deltas),"hard_failures":failures,
            "mean_delta_complete_pairs":sum(deltas)/len(deltas) if deltas else None,
            "pairs":pairs,"scope":"Self-reported protocol metadata; independence, budget and leakage require external verification."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("records",type=Path);p.add_argument("development_families",type=Path)
    a=p.parse_args()
    records=json.loads(a.records.read_text())
    dev=json.loads(a.development_families.read_text())
    if not isinstance(dev,list) or any(not isinstance(x,str) or not x for x in dev):
        raise ValueError("Development families must be a list of canonical IDs")
    print(json.dumps(aggregate(records,set(dev)),indent=2))

if __name__=="__main__":
    main()
