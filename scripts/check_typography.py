"""Check shipped SVGs at natural width, or a caller-specified insertion width."""
import argparse
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from paperfig.typography import check_svg

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("svg",nargs="*",type=Path)
    p.add_argument("--width-pt",type=float)
    p.add_argument("--min-pt",type=float,default=8)
    a=p.parse_args()
    failed=False
    for path in a.svg or sorted((ROOT/"assets").glob("*.svg")):
        try:
            r=check_svg(path,a.width_pt,a.min_pt)
        except (ValueError,OSError,SyntaxError,IndexError) as exc:
            print(f"FAIL {path}: {exc}")
            failed=True
            continue
        print(json.dumps({"file":str(path),**r},ensure_ascii=False))
        failed |= bool(r["errors"] or r["warnings"])
    return int(failed)

if __name__=="__main__":
    raise SystemExit(main())
