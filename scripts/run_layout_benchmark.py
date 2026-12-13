"""Reproducible paired layout stress test, not an AI or human aesthetic benchmark."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from paperfig import __version__
from paperfig.cli import render
from paperfig.core import read_spec, validate

def metrics(report):
    g=report["geometry"]; t=report["typography"]
    c=g.get("edge_crossings",{})
    selected=report["layout_selection"]["selected"]
    return {
        "geometry_status":g["status"],
        "possible_label_overlaps":len(g.get("possible_overlaps",[])) if g["status"]=="estimated" else None,
        "possible_outside_labels":len(g.get("possible_outside",[])) if g["status"]=="estimated" else None,
        "possible_label_node_overlaps":len(g.get("possible_label_node_overlaps",[])) if g["status"]=="estimated" else None,
        "sampled_label_hits":len(c.get("label_hits",[])) if c.get("status")=="estimated" else None,
        "crossing_status":c.get("status","unavailable"),
        "sampled_crossing_pairs":len(c.get("pairs",[])) if c.get("status")=="estimated" else None,
        "typography_errors":len(t["errors"]),
        "typography_warnings":len(t["warnings"]),
        "size_violation_pt":t["size_violation_pt"],
        "minimum_effective_pt":t["minimum_effective_pt"],
        "insertion_height_pt":selected["insertion_height_pt"],
        "selection_score":selected["score"][:-1],
        "direction":selected["direction"],
        "spacing":selected["spacing"]
    }

def paired_result(fixed,auto):
    if fixed.get("status")!="complete" or auto.get("status")!="complete":
        return {"status":"incomplete"}
    a,b=fixed["metrics"],auto["metrics"]
    deltas={}
    for k in ("possible_label_overlaps","possible_outside_labels","possible_label_node_overlaps","sampled_label_hits","sampled_crossing_pairs",
              "size_violation_pt",
              "typography_errors","typography_warnings","minimum_effective_pt","insertion_height_pt"):
        deltas[k]=None if a[k] is None or b[k] is None else round(b[k]-a[k],6)
    return {"status":"complete","auto_minus_fixed":deltas,
            "selection_objective":"better" if b["selection_score"]<a["selection_score"] else
            "worse" if b["selection_score"]>a["selection_score"] else "tie"}

def run(out, profile="default", palette="classic"):
    dot=shutil.which("dot")
    if not dot: raise ValueError("Graphviz dot is required")
    out=Path(out)
    out.mkdir(parents=True,exist_ok=False)
    version=subprocess.run([dot,"-V"],capture_output=True,text=True,check=True,timeout=10)
    cases=sorted((ROOT/"examples").glob("*.json"))+sorted((ROOT/"benchmark/layout_cases").glob("*.json"))
    report={"protocol":"layout-proxy-v3","paperfig":__version__,"python":platform.python_version(),
            "platform":platform.platform(),"graphviz":(version.stdout+version.stderr).strip(),
            "profile":profile,"palette":palette,"cases":[],
            "limitations":["Synthetic graph fixtures, not a representative paper sample.",
                "Both conditions use the same graph, palette, profile and insertion width.",
                "Auto searches a set containing fixed; its own selection objective is not independent evidence of better visual quality.",
                "Geometry proxies are approximate. No human ratings, model comparisons or venue-compliance claims."]}
    for file in cases:
        ident=file.stem
        row={"id":ident,"fixture":str(file.relative_to(ROOT)),
             "sha256":hashlib.sha256(file.read_bytes()).hexdigest(),"conditions":{}}
        for mode in ("fixed","auto"):
            start=time.monotonic()
            try:
                spec=read_spec(file);validate(spec)
                r=render(spec,out/ident/mode,profile=profile,palette=palette,layout=mode)
                if read_spec(out/ident/mode/"spec.json")!=spec:
                    raise ValueError("Rendered specification changed")
                cond={"status":"complete","metrics":metrics(r),"bundle":ident+"/"+mode}
            except Exception as exc:
                # Retain failures; never silently remove a difficult fixture.
                cond={"status":"failed","error":str(exc)}
            cond["elapsed_seconds"]=round(time.monotonic()-start,4)
            row["conditions"][mode]=cond
        row["paired"]=paired_result(row["conditions"]["fixed"],row["conditions"]["auto"])
        report["cases"].append(row)
    summary={"total":len(cases),"complete":0,"incomplete":0,"better":0,"tie":0,"worse":0}
    for row in report["cases"]:
        result=row["paired"]
        summary[result["status"]]+=1
        if result["status"]=="complete": summary[result["selection_objective"]]+=1
    report["summary"]=summary
    (out/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--profile",default="default")
    p.add_argument("--palette",default="classic")
    args=p.parse_args()
    report=run(args.out,args.profile,args.palette)
    print(json.dumps(report["summary"],indent=2))
    return int(report["summary"]["incomplete"]>0 or report["summary"]["worse"]>0)

if __name__=="__main__":
    raise SystemExit(main())
