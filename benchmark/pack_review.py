"""Verify frozen PNG bytes and assemble a neutral review directory (private/local)."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import tempfile

from .blind import packet, load, WEIGHTS


def build(manifest, commitment, development, runs, artifacts, out):
    entries = packet(manifest, commitment, development, runs)
    artifacts, out = Path(artifacts), Path(out)
    if out.exists():
        raise FileExistsError("review output already exists")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp)/"packet"
        stage.mkdir()
        neutral = []
        for entry in entries:
            blind = entry["blind_id"]
            src = artifacts/(blind+".png")
            if src.is_symlink() or not src.is_file() or src.stat().st_size > 32_000_000:
                raise ValueError("missing, indirect or oversized artifact: "+blind)
            raw = src.read_bytes()
            if hashlib.sha256(raw).hexdigest() != entry["artifact_sha256"]:
                raise ValueError("artifact digest mismatch: "+blind)
            # Header check only; a curator must decode and inspect the actual image.
            if len(raw)<33 or raw[:16]!=b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
                raise ValueError("PNG header required: "+blind)
            w,h = struct.unpack(">II",raw[16:24])
            if w!=round(entry["width_pt"]*2) or h<1 or h>20000:
                raise ValueError("expected equal insertion width at 2 px/pt: "+blind)
            (stage/(blind+".png")).write_bytes(raw)
            neutral.append({"blind_id":blind,"width_pt":entry["width_pt"],"file":blind+".png"})
        for name,data in (
            ("index.json",neutral),
            ("ratings-blank.json",[{"blind_id":e["blind_id"],"rater":"",
                "ratings":dict.fromkeys(WEIGHTS),"hard_failure":None,"evidence":""}
                for e in neutral])):
            (stage/name).write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
        (stage/"REVIEW.txt").write_text(
            "Curator: inspect PNG decoding, visible identifiers and metadata; randomize order independently per reviewer. "
            "Do not expose private manifest, run map, or condition. PNG header/digest checks do not prove blinding.\n"
            "Reviewer: use identical display scale. Score each criterion 0–5 or null if genuinely unassessable; "
            "record evidence and a Boolean scientific hard-failure decision. Blank form is not ratings.\n",
            encoding="utf-8")
        if out.exists():
            raise FileExistsError("review output already exists")
        stage.rename(out)
    return {"rendered_artifacts":len(neutral), "missing_from_rendered_set":len(runs)-len(neutral),
            "scope":"Bytes and PNG header checked; no independent ratings, anonymization or validated image decoding."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest")
    p.add_argument("--commitment",required=True)
    p.add_argument("--development",default="benchmark/real_papers/corpus.json")
    p.add_argument("--runs",required=True)
    p.add_argument("--artifacts",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args()
    print(json.dumps(build(load(a.manifest),a.commitment,load(a.development),
                           load(a.runs),a.artifacts,a.out),indent=2))


if __name__=="__main__":
    main()
