"""Matched conditional fields with interchangeable analytic examples."""
import math
from functools import partial
from . import _svg as svg
from .policy_geometry import energy, score, mode_squared

GRID = 25
PALE = (239, 245, 250)
DARK = (28, 78, 126)
RADIUS = .7
MARKER = '<defs><marker id="score" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#496A8A"/></marker></defs>'


def color(value):
    t = min(1, max(0, value / 10))
    return '#%02x%02x%02x' % tuple(round(a + t * (b - a)) for a, b in zip(PALE, DARK))


def ring_energy(a, o):
    return 12 * (a*a + o*o - RADIUS**2)**2


def ring_score(a, o):
    return -48*a*(a*a + o*o - RADIUS**2)


def branch_curves():
    return [[(o, sign*math.sqrt(mode_squared(o))) for o in (-1+2*k/80 for k in range(81))]
            for sign in (-1, 1)]


def ring_curves():
    return [[(RADIUS*math.cos(t), RADIUS*math.sin(t)) for t in (2*math.pi*k/160 for k in range(161))]]


def field(p, x, y, size, kind, energy_fn, score_fn, curves):
    """Draw the same coordinate system for either scalar energy or action score."""
    label = partial(svg.text, p)
    def xy(o, a):
        return x + size*(o+1)/2, y + size*(1-a)/2
    label(x+size/2, y-9, 'Energy' if kind == 'energy' else 'Action score', 10)
    svg.rect(p, x, y, size, size, 'white', '#676D70', radius=0)
    if kind == 'energy':
        step = size / GRID
        for i in range(GRID):
            o = -1 + (2*i+1)/GRID
            for j in range(GRID):
                a = 1 - (2*j+1)/GRID
                p.append(f'<rect x="{x+i*step:.4f}" y="{y+j*step:.4f}" width="{step+.01:.4f}" height="{step+.01:.4f}" fill="{color(energy_fn(a,o))}"/>')
    else:
        for i in range(9):
            o = -.9 + i*.225
            for j in range(10):
                a = -.9 + j*.2
                s = score_fn(a,o)
                if abs(s) < 1e-9:
                    continue
                u,v = xy(o,a)
                length = size/112*(1.4 + 3.6*min(1,abs(s)/20))
                end = v-math.copysign(length,s)
                p.append(f'<path data-o="{o:.4f}" data-a="{a:.4f}" data-score="{s:.8f}" d="M{u:.4f} {v:.4f} V{end:.4f}" fill="none" stroke="#496A8A" stroke-width="0.75" marker-end="url(#score)"/>')
    for curve in curves:
        d = 'M' + ' L'.join(f'{u:.3f} {v:.3f}' for u,v in (xy(*point) for point in curve))
        svg.path(p,d,False,width=1.15,color='#25282B')
    for t in (-1,0,1):
        u,v = xy(t,t)
        label(u,y+size+11,str(t),8)
        label(x-4,v+3,str(t),8,anchor='end')
    label(x+size/2,y+size+23,'Observation o',8)
    label(x-7,y-9,'a',9)


def representations(p, x, y, width, height):
    label = partial(svg.text, p)
    for i, name in enumerate(('Regression', 'Mixture', 'Categorical')):
        top = y + i*height/3
        base = top + height/3 - 3
        label(x+width/2,top+8,name,8)
        svg.path(p,f'M{x} {base} H{x+width}',False,width=.6)
        h = height/3-14
        if i == 0:
            svg.path(p,f'M{x+width/2} {base} v{-h}',False,width=1.6,color='#496A8A')
        elif i == 1:
            points = [(x+width*k/40,base-h*.85*sum(math.exp(-((k/40-c)/.12)**2) for c in (.28,.74))) for k in range(41)]
            svg.path(p,'M'+' L'.join(f'{u:.2f} {v:.2f}' for u,v in points),False,color='#496A8A')
        else:
            for k, value in enumerate((.15,.6,1,.35,.2,.75,.5)):
                svg.rect(p,x+width*(k+.2)/7,base-h*value,width*.6/7,h*value,'#A9C4DB','#496A8A',radius=0)


def render():
    p = svg.document(178, MARKER)
    svg.text(p,72,13,'Explicit representations',11)
    representations(p,25,21,94,113)
    for x,kind in ((185,'energy'),(350,'score')):
        field(p,x,22,112,kind,energy,score,branch_curves())
    svg.text(p,240,166,'Energy: dark = high; arrow lengths scaled and clipped.',8)
    svg.text(p,240,175,'Synthetic conditional example; curves are energy minima, not trajectories.',8)
    return svg.finish(p)


def render_integrated():
    p = svg.document(162, MARKER + svg.arrow_marker(5))
    label = partial(svg.text,p)
    def mechanism(cx, title, detail, inputs, loop=False):
        label(cx,26,'Action',8)
        svg.path(p,f'M{cx} 54 V31')
        svg.rect(p,cx-28,54,56,32,radius=2)
        label(cx,66,title,9)
        label(cx,78,detail,8)
        svg.path(p,f'M{cx} 107 V88')
        label(cx,119,inputs,8)
        if loop:
            svg.path(p,f'M{cx+28} 63 h5 v18 h-5',dash=True)
    mechanism(35,'Predict','F(o)','Observation')
    representations(p,74,27,49,90)
    mechanism(168,'Minimize','E(a, o)','o, a')
    mechanism(340,'Refine','Score(a, o)','o, noise',True)
    curves = ring_curves()
    for x,kind in ((211,'energy'),(385,'score')):
        field(p,x,23,80,kind,ring_energy,ring_score,curves)
    for x in (131,303):
        svg.path(p,f'M{x} 8 V141',False,width=.5,color='#D3D5D5')
    for x,title in ((65,'(a) Explicit'),(217,'(b) Implicit'),(391,'(c) Diffusion')):
        label(x,143,title,10,weight='bold')
    label(240,156,'Synthetic ring energy; dark = high; score arrows scaled and clipped.',8)
    return svg.finish(p)


if __name__ == '__main__':
    svg.run_cli(render, __doc__)
