"""Matched policy comparison using an illustrative conditional energy landscape."""
import argparse
import math
from pathlib import Path


def energy(a):
    return 12 * (a*a - 0.36)**2


def score(a):
    return -48*a*(a*a - 0.36)


def density(a):
    # Unnormalized density; the unknown normalizer is deliberately omitted.
    return math.exp(-energy(a))


def render():
    p = ['<svg xmlns="http://www.w3.org/2000/svg" width="480pt" height="198pt" viewBox="0 0 480 198" font-family="Times New Roman, Liberation Serif, serif" font-size="9" fill="#25282B">',
         '<rect width="480" height="198" fill="white"/>',
         '<defs><marker id="tip" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#496A8A"/></marker></defs>']
    def text(x,y,s,size=9,bold=False):
        p.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{"bold" if bold else "normal"}">{s}</text>')
    def line(x,y,u,v,arrow=False,color='#676D70',dash=False):
        extra=(' marker-end="url(#tip)"' if arrow else '')+(' stroke-dasharray="3 2"' if dash else '')
        p.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{color}" stroke-width="0.8" fill="none"{extra}/>')
    def box(x,y,w,h,s,accent=False):
        fill,stroke=('#E3ECF5','#496A8A') if accent else ('#F7F7F5','#676D70')
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="0.7"/>')
        text(x+w/2,y+h/2+3,s)
    titles=['Explicit policy','Implicit policy','Diffusion policy']
    operators=['Fθ(o) → action','arg minₐ Eθ(o,a)','εθ(o,aᵏ,k) → update']
    notes=['Direct mapping or sampling','Optimize candidate actions','Refine noise for K steps']
    for i in range(3):
        x=160*i; c=x+80
        text(c,13,f'({chr(97+i)}) {titles[i]}',11,True)
        box(c-39,22,78,18,'Observation o',True); line(c,40,c,49,True)
        box(c-66,51,132,24,operators[i]); line(c,75,c,85,True)
        box(c-39,87,78,18,'Action â',True); text(c,117,notes[i],8)
        if i<2: line(x+159,8,x+159,176,color='#D3D5D5')
    # Distinct internal iteration path: noise input is not an observation.
    text(455,47,'aᴷ',8); line(455,49,455,51,True)
    p.append('<path d="M466 64 H474 V78 H448 V76" fill="none" stroke="#496A8A" stroke-width="0.8" stroke-dasharray="3 2" marker-end="url(#tip)"/>')
    # All three illustrations share the same action coordinate and synthetic energy.
    def xp(panel,a): return panel*160+23+(a+1)*57
    for i in range(3):
        line(xp(i,-1),169,xp(i,1),169); text(i*160+80,181,'action a',8)
        for a in (-0.6,0.6):
            line(xp(i,a),165,xp(i,a),172,color='#676D70')
    text(80,130,'Example: p(a | o) ∝ exp(−E)',8)
    text(240,130,'Example: E(a | o)',8)
    text(400,130,'Example: −∂E/∂a',8)
    for i,fn,scale in [(0,density,30),(1,energy,7)]:
        points=[(xp(i,a),169-scale*fn(a)) for a in (-1+2*k/100 for k in range(101))]
        d=' '.join(('M' if k==0 else 'L')+f'{x:.2f} {y:.2f}' for k,(x,y) in enumerate(points))
        p.append(f'<path d="{d}" fill="none" stroke="#496A8A" stroke-width="1.2"/>')
    for a in (-0.9,-0.45,-0.2,0.2,0.45,0.9):
        end=xp(2,a)+7*math.copysign(1,score(a))
        p.append(f'<path data-a="{a}" data-score="{score(a):.8f}" d="M{xp(2,a):.2f} 151 H{end:.2f}" stroke="#496A8A" stroke-width="0.9" marker-end="url(#tip)"/>')
    text(240,193,'Illustrative fixed observation; not measured distributions or inference trajectories.',8)
    p.append('</svg>')
    return '\n'.join(p)+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.write_text(render(),encoding='utf-8')

if __name__=='__main__': main()
