"""Native, editable scientific glyphs with bounded composition search."""
import argparse
import hashlib
import json
import math
import textwrap
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET

from .core import validate, read_spec, parse_json
from .publication import options, node_colors, contrast
from .routing import detour, route_hits, crossing_pairs, choose_label, label_box, overlap

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
GLYPHS = {"block", "tensor", "matrix", "tokens", "vector", "operator"}
OPERATORS = {"add": "+", "multiply": "×", "concat": "∥", "sum": "Σ", "mean": "μ"}
DASH = {"data": "", "parameter": "1 2", "control": "5 2", "feedback": "3 3"}

def el(parent, name, attrs=None, text=None):
    node = ET.SubElement(parent, "{" + NS + "}" + name,
                         {k: str(v) for k, v in (attrs or {}).items()})
    node.text = text
    return node

def design_system(design):
    if not isinstance(design, dict) or set(design) != {"profile", "palette", "concepts"}:
        raise ValueError("Design requires profile, palette, concepts")
    cfg = options(design["profile"], design["palette"])
    if not isinstance(design["concepts"], dict):
        raise ValueError("Concepts must map stable node IDs to label and role")
    for key, item in design["concepts"].items():
        if not isinstance(item, dict) or set(item) != {"label", "role"}:
            raise ValueError("Invalid concept: " + key)
        if not isinstance(item["label"], str) or item["role"] not in {
                "input", "process", "contribution", "decision", "output", "store"}:
            raise ValueError("Invalid concept: " + key)
    return cfg

def glyphs_for(spec, grammar, design):
    validate(spec)
    design_system(design)
    nodes = {n["id"]: n for n in spec["nodes"]}
    if not isinstance(grammar, dict) or set(grammar) - set(nodes):
        raise ValueError("Glyph IDs must refer to existing scientific nodes")
    for key, concept in design["concepts"].items():
        if key in nodes and any(nodes[key][k] != concept[k] for k in ("label", "role")):
            raise ValueError("Manuscript concept mismatch: " + key)
    out = {}
    for key, node in nodes.items():
        g = grammar.get(key, {"kind": "block"})
        if not isinstance(g, dict) or g.get("kind") not in GLYPHS:
            raise ValueError("Unknown glyph: " + key)
        kind = g["kind"]
        allowed = {"kind", "operator"} if kind == "operator" else {"kind"}
        if set(g) != allowed or (kind == "operator" and g["operator"] not in OPERATORS):
            raise ValueError("Invalid glyph parameters: " + key)
        if node["role"] in {"decision", "store"} and kind != "block":
            raise ValueError("Decision/store semantics require their standard glyph: " + key)
        out[key] = g
    return out

def port(box, toward):
    x,y,w,h = (box[k] for k in ("x","y","w","h"))
    cx,cy = x+w/2,y+h/2
    dx,dy = toward[0]-cx,toward[1]-cy
    if abs(dx)/w >= abs(dy)/h:
        return (x+w if dx >= 0 else x,cy)
    return (cx,y+h if dy >= 0 else y)

def center(box):
    return box["x"]+box["w"]/2,box["y"]+box["h"]/2

def layout(spec, direction, spacing, font):
    phases = [[n for n in spec["nodes"] if n["phase"] == p] for p in spec["phases"]]
    phases = [p for p in phases if p]
    W = spec["width_pt"]
    margin, gap = 12, spacing
    count = len(phases)
    cross = max(map(len, phases))
    if direction == "LR":
        w = (W-2*margin-(count-1)*gap)/count
        h = max(54, font*6)
        H = 2*margin+cross*h+(cross-1)*gap
    else:
        w = (W-2*margin-(cross-1)*gap)/cross
        h = max(54, font*6)
        H = 2*margin+count*h+(count-1)*gap
    if w < max(34,font*4) or H > 2000:
        raise ValueError("Too dense at requested insertion width")
    boxes = {}
    for i, phase in enumerate(phases):
        for j, n in enumerate(phase):
            offset = (cross-len(phase))/2
            x = margin+(i if direction=="LR" else j+offset)*(w+gap)
            y = margin+(j+offset if direction=="LR" else i)*(h+gap)
            boxes[n["id"]] = dict(x=x,y=y,w=w,h=h)
    return W,H,boxes

def draw_glyph(parent, box, glyph, role, colors, font, label):
    x,y,w,h = (box[k] for k in ("x","y","w","h"))
    cx = x+w/2
    kind = glyph["kind"]
    style = {"fill":colors["fill"],"stroke":colors["stroke"],"stroke-width":.8}
    # The thin frame is the explicit connection boundary; internal shapes are schematic.
    if role == "decision":
        el(parent,"polygon",dict(style,points=f"{cx},{y} {x+w},{y+h/2} {cx},{y+h} {x},{y+h/2}"))
    elif role == "store":
        cap=4
        el(parent,"rect",dict(style,x=x,y=y+cap,width=w,height=h-cap,rx=cap))
        el(parent,"ellipse",dict(style,cx=cx,cy=y+cap,rx=w/2,ry=cap))
    else:
        el(parent,"rect",dict(style,x=x,y=y,width=w,height=h,rx=1.5,
                              fill=colors["fill"] if kind=="block" else "#FFFFFF",
                              stroke=colors["stroke"],
                              **{"stroke-dasharray":"none" if kind=="block" else "2 2"}))
    available = w*(.62 if role=="decision" else 1)-8
    lines = textwrap.wrap(label,max(1,int(available/(font*.6)))) or [label]
    if kind == "block":
        baseline=y+h/2-(len(lines)-1)*font*.6+font*.32
    else:
        baseline=y+h-5-(len(lines)-1)*font*1.2
        gh=baseline-font-y-6
        gw=min(w-12,gh*1.6)
        if gh < 12 or gw < 12:
            raise ValueError("Insufficient glyph/label space: "+label)
        gx,gy=cx-gw/2,y+4
        def rect(a,b,c,d):
            el(parent,"rect",dict(style,x=a,y=b,width=c,height=d))
        def line(a,b,c,d):
            el(parent,"line",{"x1":a,"y1":b,"x2":c,"y2":d,
                              "stroke":colors["stroke"],"stroke-width":.65})
        if kind == "tensor":
            for k in (2,1,0):
                rect(gx+k*2,gy+4-k*2,gw-4,gh-4)
            for j in (1,2):
                line(gx+j*(gw-4)/3,gy+4,gx+j*(gw-4)/3,gy+gh)
        elif kind == "matrix":
            rect(gx,gy,gw,gh)
            for j in (1,2):
                line(gx+j*gw/3,gy,gx+j*gw/3,gy+gh)
                line(gx,gy+j*gh/3,gx+gw,gy+j*gh/3)
        elif kind in {"tokens","vector"}:
            n=4
            for j in range(n):
                rect(gx+j*gw/n,gy+gh/4,gw/n-1,gh/2)
        else:
            r=min(gw,gh)/2
            el(parent,"circle",dict(style,cx=cx,cy=gy+gh/2,r=r))
            el(parent,"text",{"x":cx,"y":gy+gh/2+font*.35,"text-anchor":"middle",
                              "font-size":font*1.25,"fill":colors["text"]},OPERATORS[glyph["operator"]])
    if len(lines)*font*1.2+8 > h:
        raise ValueError("Label overflow: "+label)
    for j,line in enumerate(lines):
        el(parent,"text",{"x":cx,"y":baseline+j*font*1.2,"text-anchor":"middle",
                          "font-size":font,"fill":colors["text"]},line)

def candidate(spec, glyphs, design, direction, spacing):
    cfg=design_system(design)
    font=cfg["minimum_pt"]
    W,H,boxes=layout(spec,direction,spacing,font)
    root=ET.Element("{"+NS+"}svg",{"width":f"{W}pt","height":f"{H}pt",
                    "viewBox":f"0 0 {W} {H}","font-family":cfg["font"],"role":"img"})
    el(root,"title",text=spec["title"])
    el(root,"desc",text="Original schematic. Internal glyph counts and sizes are illustrative, not measured dimensions.")
    el(root,"rect",{"width":W,"height":H,"fill":"#FFFFFF"})
    marker=el(el(root,"defs"),"marker",{"id":"arrow","viewBox":"0 0 8 8",
        "refX":8,"refY":4,"markerWidth":6,"markerHeight":6,"orient":"auto"})
    el(marker,"path",{"d":"M0 0L8 4L0 8Z","fill":"#676D70"})
    issues=[]; routes=[]; labels=[]
    for i,e in enumerate(spec["edges"]):
        a,b=boxes[e["source"]],boxes[e["target"]]
        if a is b:
            cx,cy=center(a); x=a["x"]+a["w"]; y=a["y"]
            ps=[(x,cy),(x+6,cy),(x+6,y-6),(cx,y-6),(cx,y)]
        else:
            s,t=port(a,center(b)),port(b,center(a))
            if direction=="LR":
                m=(s[0]+t[0])/2; ps=[s,(m,s[1]),(m,t[1]),t]
            else:
                m=(s[1]+t[1])/2; ps=[s,(s[0],m),(t[0],m),t]
            ps=detour(ps,a,b,[v for v in boxes.values() if v is not a and v is not b],W,H)
        routes.append(ps)
        for key,v in boxes.items():
            if v is not a and v is not b and route_hits(ps,v):
                issues.append({"kind":"edge_node","edge":i,"node":key})
        if route_hits(ps,a) or route_hits(ps,b):
            issues.append({"kind":"endpoint_interior","edge":i})
        if any(not (0<=x<=W and 0<=y<=H) for x,y in ps):
            issues.append({"kind":"edge_outside","edge":i})
        group=el(root,"g",{"data-edge":i,"data-source":e["source"],
                            "data-target":e["target"],"data-kind":e["kind"]})
        attrs={"points":" ".join(f"{x},{y}" for x,y in ps),"fill":"none","stroke":"#676D70",
               "stroke-width":.8,"marker-end":"url(#arrow)"}
        if DASH[e["kind"]]: attrs["stroke-dasharray"]=DASH[e["kind"]]
        el(group,"polyline",attrs)
        x,y=choose_label(e["label"],font,ps,list(boxes.values()),labels,W,H)
        lb=label_box(e["label"],x,y,font)
        if lb[0]<0 or lb[1]<0 or lb[0]+lb[2]>W or lb[1]+lb[3]>H:
            issues.append({"kind":"label_outside","edge":i})
        if any(overlap(lb,(v["x"],v["y"],v["w"],v["h"]))>.5 for v in boxes.values()):
            issues.append({"kind":"label_node","edge":i})
        if any(overlap(lb,other)>.5 for other in labels):
            issues.append({"kind":"label_label","edge":i})
        labels.append(lb)
        el(group,"text",{"x":x,"y":y,"font-size":font,"text-anchor":"middle",
                         "fill":"#25282B"},e["label"])
    for n in spec["nodes"]:
        key=n["id"]; colors=node_colors(n["role"],design["palette"])
        g=el(root,"g",{"id":"node_"+key,"data-node":key,"data-role":n["role"],
                       "data-glyph":glyphs[key]["kind"],"data-phase":n["phase"]})
        draw_glyph(g,boxes[key],glyphs[key],n["role"],colors,font,n["label"])
        # Non-block labels sit on white; glyph fill/stroke pairs are also checked.
        if min(contrast(colors["text"],colors["fill"]),contrast(colors["text"],"#FFFFFF"))<4.5 or contrast(colors["stroke"],colors["fill"])<3:
            issues.append({"kind":"contrast","node":key})
    crossings=crossing_pairs(routes)
    issues.extend({"kind":"crossing","edges":pair} for pair in crossings["pairs"])
    if crossings["status"]!="estimated": issues.append({"kind":"crossing_incomplete"})
    severe=sum(x["kind"]!="crossing" for x in issues)
    length=sum(math.dist(a,b) for ps in routes for a,b in zip(ps,ps[1:]))
    score=(severe,len(crossings["pairs"]),round(length,2),round(H,2))
    return ET.tostring(root,encoding="unicode"),dict(direction=direction,spacing=spacing,
        score=score,issues=issues,crossing_status=crossings["status"],height_pt=H)

def compose(spec, grammar, design):
    glyphs=glyphs_for(spec,grammar,design)
    results=[]; best=None
    for direction in (spec["direction"],"TB" if spec["direction"]=="LR" else "LR"):
        for spacing in (20,34,48):
            try:
                svg,report=candidate(spec,glyphs,design,direction,spacing)
                report["status"]="evaluated"
                rank=tuple(report["score"])
                if best is None or rank<best[0]: best=(rank,svg,len(results))
            except ValueError as exc:
                report=dict(direction=direction,spacing=spacing,status="rejected",reason=str(exc))
            results.append(report)
    if best is None: raise ValueError("No feasible composition: "+json.dumps(results))
    return best[1],dict(selected=best[2],candidates=results,
        spec_sha256=hashlib.sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest(),
        design=design,manual_review_required=True,
        scope="Estimated geometry only; not glyph-level, scientific, or aesthetic certification.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("spec",type=Path);p.add_argument("grammar",type=Path)
    p.add_argument("design",type=Path);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    def read(path): return parse_json(path.read_text(encoding="utf-8"))
    spec=read_spec(a.spec); grammar=read(a.grammar); design=read(a.design)
    svg,audit=compose(spec,grammar,design)
    a.out.mkdir(parents=True,exist_ok=False)
    for name,value in (("spec.json",spec),("grammar.json",grammar),("design.json",design),("audit.json",audit)):
        (a.out/name).write_text(json.dumps(value,indent=2)+"\n",encoding="utf-8")
    (a.out/"figure.svg").write_text(svg,encoding="utf-8")

if __name__=="__main__":
    main()
