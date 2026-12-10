"""Deterministic publication-oriented label placement and alignment helpers."""
import math

def overlap(a,b):
    return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))

def label_box(text, x, y, font):
    # Conservative proxy, not a measured font bounding box.
    w=max(font*.55,len(text)*font*.57)+4
    return (x-w/2,y-font-2,w,font*1.35+4)

def choose_label(text,font,points,nodes,occupied,width,height):
    """Rank local candidates by clipping, node overlap, label overlap and travel."""
    if len(points)<2: return tuple(points[0])
    lengths=[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(points,points[1:])]
    total=sum(lengths)
    boxes=[(n["x"],n["y"],n["w"],n["h"]) for n in nodes]
    candidates=[]
    offset=font*.65+3
    walked=0.
    for a,b,length in zip(points,points[1:],lengths):
        if length<1e-6: continue
        for t in (.5,.25,.75,.125,.875):
            x=a[0]+t*(b[0]-a[0]);y=a[1]+t*(b[1]-a[1])
            # Keep labels horizontally readable regardless of edge orientation.
            positions=[(x,y-offset),(x,y+offset+font*.5)]
            if abs(b[1]-a[1])>abs(b[0]-a[0]):
                shift=(len(text)*font*.57+4)/2+3
                positions.extend([(x-shift,y+font*.3),(x+shift,y+font*.3)])
            for px,py in positions:
                box=label_box(text,px,py,font)
                outside=box[0]<0 or box[1]<0 or box[0]+box[2]>width or box[1]+box[3]>height
                score=(int(outside),round(sum(overlap(box,n) for n in boxes),5),
                       round(sum(overlap(box,n) for n in occupied),5),
                       round(abs(walked+t*length-total/2),5),len(candidates))
                candidates.append((score,(px,py)))
        walked+=length
    return min(candidates)[1] if candidates else tuple(points[0])

def label_node_conflicts(boxes,nodes,owners):
    """Check edge/phase labels against unrelated node rectangles."""
    result=[]
    for key,box in boxes.items():
        if not key.startswith(("edge_label_","phase_label_")): continue
        for nid,n in nodes.items():
            if nid==owners.get(key): continue
            if overlap(box,(n["x"],n["y"],n["w"],n["h"]))>.5:
                result.append([key,nid])
    return result
