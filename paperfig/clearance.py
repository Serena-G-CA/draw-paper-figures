"""Insertion-size text clearance from rendered bounds and isolated paint masks."""
import csv
from itertools import combinations
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree as ET

from .typography import SVG, length_pt

SHAPES = {"rect", "circle", "ellipse", "polygon", "polyline", "line", "path", "image", "use"}
NON_RENDERED = {"defs", "metadata", "title", "desc", "style", "clipPath", "mask", "marker", "symbol", "pattern"}
MAX_OBJECTS, MAX_MASKS, MAX_PIXELS = 600, 96, 12_000_000


def tag(el):
    return el.tag.removeprefix(SVG)


def distance(a, b):
    """Euclidean gap of two axis-aligned drawing bounds, in the same units."""
    x = max(a[0]-b[0]-b[2], b[0]-a[0]-a[2], 0)
    y = max(a[1]-b[1]-b[3], b[1]-a[1]-a[3], 0)
    return math.hypot(x,y)


def union(bounds):
    x,y = (min(b[i] for b in bounds) for i in (0,1))
    return (x,y,max(b[0]+b[2] for b in bounds)-x,max(b[1]+b[3] for b in bounds)-y)


def inset_gaps(a,b):
    return (a[0]-b[0],a[1]-b[1],b[0]+b[2]-a[0]-a[2],b[1]+b[3]-a[1]-a[3])


def inventory(root):
    """Assign IDs in a temporary copy. Infer ownership only for Graphviz groups."""
    used = set()
    for el in root.iter():
        ident = el.get("id")
        if ident:
            if ident in used:
                raise ValueError("duplicate SVG id: "+ident)
            used.add(ident)
    texts, shapes, unsupported = {}, {}, []
    seq = 0
    def ident(el):
        nonlocal seq
        if not el.get("id"):
            while True:
                seq += 1
                name = "pf-clearance-"+str(seq)
                if name not in used:
                    used.add(name)
                    el.set("id",name)
                    break
        return el.get("id")
    def visit(el, group=None):
        kind = tag(el)
        if kind in NON_RENDERED:
            return
        if el.get("display") == "none" or el.get("visibility") == "hidden":
            return
        if kind == "g" and el.get("class") in {"node","edge","cluster","graph"}:
            group = (el.get("class"),ident(el))
        if kind == "text":
            name = ident(el)
            texts[name] = {"name":"".join(el.itertext()).strip(),
                           "target":el.get("data-label-for"),"group":group}
            if any(tag(c) == "textPath" for c in el.iter()) or len(list(el.iter(SVG+"tspan"))) > 1:
                unsupported.append(name+": complex text runs")
            return
        if kind in SHAPES:
            name = ident(el)
            shapes[name] = {"kind":kind,"group":group,"element":el,
                            "edge":bool(group and group[0]=="edge") or
                                   el.get("data-edge") is not None or kind in {"line","polyline"} or
                                   (kind=="path" and el.get("fill")=="none")}
            if kind == "use":
                unsupported.append(name+": referenced content may include unmeasured labels")
            if kind == "image":
                unsupported.append(name+": embedded image contents are not audited")
        elif kind not in {"svg","g","a","switch"}:
            unsupported.append(kind+": unsupported visible element")
        for child in el:
            visit(child,group)
    visit(root)
    return texts,shapes,unsupported


def measured_boxes(exe, source):
    proc = subprocess.run([exe,str(source),"--query-all"],check=True,
                          capture_output=True,text=True,timeout=30)
    boxes = {}
    for row in csv.reader(proc.stdout.splitlines()):
        if len(row)!=5:
            continue
        b = tuple(map(float,row[1:]))
        if all(map(math.isfinite,b)) and min(b[2:])>0:
            boxes[row[0]]=b
    return boxes


def check_clearance(path,width_pt,gap_pt=2,padding_pt=3):
    """Audit actual text bounds; rasterize only nearby obstacles to avoid
    falsely treating the whole bounding box of a diagonal line as its paint.
    Results are conservative at 4 px/pt; unsupported content fails closed.
    """
    if not all(math.isfinite(x) and x>0 for x in (width_pt,gap_pt,padding_pt)):
        raise ValueError("insertion width and clearance must be positive and finite")
    report = {"status":"unavailable","issues":[],"missing":[],"labels":0,
              "obstacles":0,"masks":0,"minimum_gap_pt":gap_pt,"minimum_padding_pt":padding_pt,
              "manual_review_required":True,
              "scope":"Rendered text bounds and isolated paint at insertion size; not semantic, aesthetic or arbitrary SVG certification."}
    exe = shutil.which("inkscape")
    try:
        from PIL import Image
    except ImportError:
        report["missing"].append("Install optional Pillow: pip install 'draw-paper-figures[proof]'")
        return report
    if not exe:
        report["missing"].append("Inkscape is required")
        return report
    root = ET.parse(path).getroot()
    width,height = (length_pt(root.get(k)) for k in ("width","height"))
    if min(width,height)<=0:
        raise ValueError("invalid SVG page")
    # Query-all uses CSS pixels, even when the SVG declares point units.
    factor = .75*width_pt/width
    page = (0,0,width/.75,height/.75)
    pixels = max(1,math.ceil(width_pt*4))
    if pixels*math.ceil(pixels*height/width)>MAX_PIXELS:
        report["missing"].append("page exceeds raster proof budget; split panels")
        return report
    texts,shapes,unsupported = inventory(root)
    report["missing"].extend(unsupported)
    report["labels"],report["obstacles"]=len(texts),len(shapes)
    if not texts or len(texts)+len(shapes)>MAX_OBJECTS:
        report["missing"].append("no editable labels or object budget exceeded")
        return report
    # Reject nonlocal resources rather than silently measuring a changed scene.
    if any(k.endswith("href") and not v.startswith(("#","data:"))
           for el in root.iter() for k,v in el.attrib.items()):
        report["missing"].append("external SVG references require local review")
        return report
    ET.register_namespace("",SVG[1:-1])
    ET.register_namespace("xlink","http://www.w3.org/1999/xlink")
    def issue(flag,label,other,**details):
        report["issues"].append(dict(flag=flag,label=label,other=other,**details))
    try:
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)/"proof.svg"
            ET.ElementTree(root).write(source,encoding="utf-8",xml_declaration=True)
            boxes = measured_boxes(exe,source)
            for name in (*texts,*shapes):
                if name not in boxes:
                    report["missing"].append(name+": no rendered bounds")
            labels = {k:boxes[k] for k in texts if k in boxes}
            obstacles = {k:boxes[k] for k in shapes if k in boxes}
            if not labels:
                return report
            # A full-page solid background is not a foreground obstacle.
            for k,b in list(obstacles.items()):
                s=shapes[k]
                if s["kind"] in {"rect","polygon"} and min(inset_gaps(page,b))>=-1 and all(abs(g)<=2 for g in inset_gaps(page,b)):
                    obstacles.pop(k)
                elif s["group"] and s["group"][0]=="graph" and s["kind"]=="polygon":
                    obstacles.pop(k)
            owners = {}
            for k,a in labels.items():
                t = texts[k]
                if t["target"] is not None:
                    own = [t["target"]] if t["target"] in obstacles else []
                    if not own:
                        report["missing"].append(k+": unresolved label container")
                elif t["group"] and t["group"][0] in {"node","cluster"}:
                    own = [i for i in obstacles if shapes[i]["group"]==t["group"]]
                else:
                    own = []
                owners[k]=set(own)
                if own:
                    gaps = [v*factor for v in inset_gaps(a,union([obstacles[i] for i in own]))]
                    if min(gaps)<padding_pt:
                        issue("text_container_padding",k,own,min_gap_pt=round(min(gaps),3))
                if min(inset_gaps(a,page))*factor<0:
                    issue("text_outside_page",k,"page")
            for (k,a),(j,b) in combinations(labels.items(),2):
                gap = distance(a,b)*factor
                if gap<gap_pt:
                    issue("text_text_clearance",k,j,gap_pt=round(gap,3))
            # Render actual obstacle paint (including strokes and arrowheads).
            # For owned nonrectangular shapes, inspect their outline, not fill.
            outline = Path(tmp)/"outline.svg"
            for s in shapes.values():
                el=s["element"]
                el.set("style",el.get("style","")+";fill:none !important")
            ET.ElementTree(root).write(outline,encoding="utf-8",xml_declaration=True)
            for j,b in obstacles.items():
                for is_owner,svg in ((False,source),(True,outline)):
                    nearby = [(k,a) for k,a in labels.items()
                              if (j in owners[k])==is_owner and
                              (not is_owner or shapes[j]["kind"]!="rect") and
                              distance(a,b)*factor<gap_pt]
                    if not nearby:
                        continue
                    if report["masks"]>=MAX_MASKS:
                        report["missing"].append("isolated paint budget exhausted")
                        report["status"]="partial"
                        return report
                    png=Path(tmp)/"mask.png"
                    png.unlink(missing_ok=True)
                    subprocess.run([exe,str(svg),"--export-id="+j,"--export-id-only",
                                    "--export-area-page","--export-width="+str(pixels),
                                    "--export-background-opacity=0","--export-filename="+str(png)],
                                   check=True,capture_output=True,timeout=20)
                    report["masks"]+=1
                    with Image.open(png) as im:
                        alpha=im.convert("RGBA").getchannel("A")
                        sx,sy=alpha.width/page[2],alpha.height/page[3]
                        for k,a in nearby:
                            pad=(padding_pt if is_owner else gap_pt)/factor
                            x,y,w,h=a
                            bounds=(max(0,math.floor((x-pad)*sx)),
                                    max(0,math.floor((y-pad)*sy)),
                                    min(alpha.width,math.ceil((x+w+pad)*sx)),
                                    min(alpha.height,math.ceil((y+h+pad)*sy)))
                            if bounds[0]>=bounds[2] or bounds[1]>=bounds[3]:
                                continue
                            if alpha.crop(bounds).getextrema()[1]>=32:
                                flag=("text_container_outline" if is_owner else
                                      "text_edge_clearance" if shapes[j]["edge"] else "text_shape_clearance")
                                issue(flag,k,j)
            report["status"]="partial" if report["missing"] else "measured"
    except (OSError,ValueError,subprocess.SubprocessError) as exc:
        report["missing"].append(str(exc))
        report["status"]="partial"
    report["label_text"]={k:v["name"] for k,v in texts.items()}
    return report
