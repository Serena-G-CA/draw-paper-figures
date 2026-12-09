"""Deterministic geometry proxies and bounded orthogonal obstacle detours.

Coordinates are points in either SVG or Graphviz space; no external dependencies.
These checks do not certify glyph, arrowhead or scientific correctness.
"""
from itertools import combinations
import math

EPS = 1e-7

def segment_hits_rect(a, b, rect, inset=.5):
    """Liang–Barsky test against the interior of an axis-aligned rectangle."""
    x,y,w,h = (rect[k] for k in ("x","y","w","h"))
    if w <= 2*inset or h <= 2*inset:
        return False
    dx,dy = b[0]-a[0],b[1]-a[1]
    t0,t1 = 0.,1.
    for p,q in ((-dx,a[0]-x-inset),(dx,x+w-inset-a[0]),
                (-dy,a[1]-y-inset),(dy,y+h-inset-a[1])):
        if abs(p)<EPS:
            if q<0: return False
        elif p<0: t0=max(t0,q/p)
        else: t1=min(t1,q/p)
        if t1-t0<=EPS: return False
    return True

def route_hits(points, rect, inset=.5):
    return any(segment_hits_rect(a,b,rect,inset) for a,b in zip(points,points[1:]))

def proper_cross(a,b,c,d):
    """Strict transverse intersection; touching or collinear sharing is excluded."""
    def orient(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    u,v,w,z=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
    return ((u>EPS and v< -EPS) or (v>EPS and u< -EPS)) and ((w>EPS and z< -EPS) or (z>EPS and w< -EPS))

def crossing_pairs(routes, pair_limit=20000):
    """Report unique edge-index pairs, with an explicit bounded-compute status."""
    pairs=[]; inspected=0
    for (i,p),(j,q) in combinations(enumerate(routes),2):
        if inspected>=pair_limit:
            return {"pairs":pairs,"status":"partial","inspected_pairs":inspected}
        inspected+=1
        if any(proper_cross(a,b,c,d) for a,b in zip(p,p[1:]) for c,d in zip(q,q[1:])):
            pairs.append([i,j])
    return {"pairs":pairs,"status":"estimated","inspected_pairs":inspected}

def clean(points):
    out=[]
    for p in map(tuple,points):
        if out and p==out[-1]: continue
        if len(out)>1:
            a,b=out[-2:]
            # Remove a redundant middle point only when direction does not reverse.
            if abs((b[0]-a[0])*(p[1]-b[1])-(b[1]-a[1])*(p[0]-b[0]))<EPS and (b[0]-a[0])*(p[0]-b[0])+(b[1]-a[1])*(p[1]-b[1])>=0:
                out.pop()
        out.append(p)
    return out

def detour(points, source, target, obstacles, width, height, clearance=4.):
    """Try bounded single-lane orthogonal detours; retain original on failure.

    Preserve both selected port endpoints. Only reroute if the original path
    collides with an unrelated node. Manual routes must bypass this function.
    """
    if not obstacles or not any(route_hits(points,n) for n in obstacles):
        return points
    start,end=points[0],points[-1]
    def lead(p,n):
        cx,cy=n["x"]+n["w"]/2,n["y"]+n["h"]/2
        dx,dy=p[0]-cx,p[1]-cy
        if abs(dx)/n["w"]>=abs(dy)/n["h"]:
            return (p[0]+math.copysign(clearance,dx),p[1])
        return (p[0],p[1]+math.copysign(clearance,dy))
    s,t=lead(start,source),lead(end,target)
    xs={s[0],t[0],(s[0]+t[0])/2,clearance,width-clearance}
    ys={s[1],t[1],(s[1]+t[1])/2,clearance,height-clearance}
    for n in [source,target]+list(obstacles):
        xs.update((n["x"]-clearance,n["x"]+n["w"]+clearance))
        ys.update((n["y"]-clearance,n["y"]+n["h"]+clearance))
    candidates=[]
    for x in sorted(xs):
        candidates.append([start,s,(x,s[1]),(x,t[1]),t,end])
    for y in sorted(ys):
        candidates.append([start,s,(s[0],y),(t[0],y),t,end])
    feasible=[]
    for p in candidates:
        if any(not (0<=x<=width and 0<=y<=height) for x,y in p): continue
        if any(route_hits(p,n,inset=-clearance/2) for n in obstacles): continue
        if route_hits(p,source) or route_hits(p,target): continue
        p=clean(p)
        length=sum(math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(p,p[1:]))
        feasible.append((round(length,6),len(p),tuple(p)))
    return list(min(feasible)[2]) if feasible else points

def graphviz_routes(graph):
    """Sample cubic xdot splines for approximate crossing diagnostics."""
    routes=[]
    for edge in graph.get("edges",[]):
        points=[]
        for op in edge.get("_draw_",[]):
            pts=op.get("points",[])
            if op.get("op") in ("b","B") and len(pts)>=4 and (len(pts)-1)%3==0:
                for j in range(0,len(pts)-1,3):
                    a,b,c,d=pts[j:j+4]
                    for t in (0.,.2,.4,.6,.8,1.):
                        u=1-t
                        points.append(tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k] for k in (0,1)))
            elif op.get("op")=="L":
                points.extend(map(tuple,pts))
        routes.append(clean(points))
    report=crossing_pairs(routes)
    if any(len(p)<2 for p in routes): report["status"]="partial"
    report["sampled_edges"]=sum(len(p)>=2 for p in routes)
    return report
