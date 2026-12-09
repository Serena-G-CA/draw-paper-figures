"""Conservative geometry and PDF checks for locally generated figures."""
from itertools import combinations
import math
import shutil
import subprocess
from .routing import graphviz_routes

def graphviz_geometry(graph):
    """Approximate label boxes from xdot JSON. Not glyph-level collision detection."""
    boxes, warnings = [], []
    try:
        x0, y0, x1, y1 = map(float, graph["bb"].split(","))
        if not all(math.isfinite(x) for x in (x0,y0,x1,y1)) or x1 < x0 or y1 < y0:
            raise ValueError("invalid bounding box")
        entries = [graph] + graph.get("objects", []) + graph.get("edges", [])
        for i, entry in enumerate(entries):
            for key in ("_ldraw_", "_hldraw_", "_tldraw_"):
                font = None
                for op in entry.get(key, []):
                    if op["op"] == "F":
                        font = float(op["size"])
                    elif op["op"] == "T":
                        if font is None:
                            warnings.append("text without font metrics")
                            continue
                        x, y = map(float, op["pt"])
                        w = float(op["width"])
                        if not all(math.isfinite(v) for v in (x,y,w,font)) or w < 0 or font <= 0:
                            raise ValueError("invalid text geometry")
                        align = op.get("align", "c")
                        left = x if align == "l" else x-w if align == "r" else x-w/2
                        boxes.append((left, y-font*.25, left+w, y+font*.75, op["text"], i))
        if not boxes:
            warnings.append("no label geometry found")
        overlaps, outside = [], []
        for a,b in combinations(boxes,2):
            ix = min(a[2],b[2])-max(a[0],b[0])
            iy = min(a[3],b[3])-max(a[1],b[1])
            if ix > 1 and iy > 1:
                overlaps.append([a[4],b[4]])
        for a in boxes:
            if a[0] < x0-2 or a[1] < y0-2 or a[2] > x1+2 or a[3] > y1+2:
                outside.append(a[4])
        return {"status":"estimated" if boxes and not warnings else "partial",
                "labels":len(boxes),"possible_overlaps":overlaps,"possible_outside":outside,
                "warnings":warnings,"edge_crossings":graphviz_routes(graph),"manual_review_required":True}
    except (KeyError, ValueError, TypeError, IndexError, AttributeError) as exc:
        return {"status":"unavailable","reason":str(exc),"manual_review_required":True}

def pdf_fonts(path):
    """Inspect embedded font inventory using Poppler; no exact font guarantee."""
    exe = shutil.which("pdffonts")
    if exe is None:
        return {"status":"unavailable","reason":"pdffonts not installed"}
    try:
        proc = subprocess.run([exe,str(path)],check=True,capture_output=True,text=True,timeout=15)
        rows = []
        for line in proc.stdout.splitlines()[2:]:
            cols = line.split()
            if not cols:
                continue
            if len(cols) < 8 or cols[-5] not in ("yes","no"):
                return {"status":"unavailable","reason":"unrecognized pdffonts output"}
            rows.append({"name":cols[0],"type":" ".join(cols[1:-6]),"encoding":cols[-6],"embedded":cols[-5]=="yes","subset":cols[-4]=="yes","unicode":cols[-3]=="yes"})
        return {"status":"inspected","fonts":rows,
                "all_embedded":bool(rows) and all(r["embedded"] for r in rows)}
    except (OSError,subprocess.SubprocessError) as exc:
        return {"status":"unavailable","reason":str(exc)}
