"""Index-aligned receding-horizon schematic; inference iterations are not time steps."""
import argparse
import json
from pathlib import Path
from xml.sax.saxutils import escape


def render(observation, prediction, execution):
    values = (observation, prediction, execution)
    if any(type(v) is not int for v in values) or not (1 <= observation <= 6 and 1 <= execution <= prediction <= 10):
        raise ValueError('require 1 <= observation <= 6 and 1 <= execution <= prediction <= 10')
    first, last = 1-observation, execution+prediction-1
    count = last-first+1
    if count > 18:
        raise ValueError('timeline too dense: split the panel rather than truncate')
    width, height = 480, 228
    step = min(34, 344/count)
    left = 120
    x = lambda i: left+(i-first)*step
    p = ['<svg xmlns="http://www.w3.org/2000/svg" width="480pt" height="228pt" viewBox="0 0 480 228" font-family="Times New Roman, Liberation Serif, serif" font-size="9" fill="#25282B">',
         '<rect width="480" height="228" fill="white"/>',
         '<defs><marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#676D70"/></marker></defs>']
    def text(a,b,s,size=9,anchor='start',weight='normal'):
        p.append(f'<text x="{a:.2f}" y="{b}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{escape(s)}</text>')
    def line(a,b,c,d,arrow=False,dash=False):
        more = (' marker-end="url(#arrow)"' if arrow else '')+(' stroke-dasharray="3 2"' if dash else '')
        p.append(f'<path d="M{a:.2f} {b} L{c:.2f} {d}" fill="none" stroke="#676D70" stroke-width="0.7"{more}/>')
    def rect(a,b,w,h,fill,stroke,attrs=''):
        p.append(f'<rect x="{a:.2f}" y="{b}" width="{w:.2f}" height="{h}" rx="1.5" fill="{fill}" stroke="{stroke}" stroke-width="0.7" {attrs}/>')
    def time_label(i):
        return 't' if not i else f't{i:+d}'
    text(8,13,'(a) Inference at each decision',11,weight='bold')
    rect(10,22,84,23,'#E3ECF5','#496A8A'); text(52,36,'Observation O',9,'middle')
    rect(123,22,78,23,'#F7F7F5','#676D70'); text(162,36,'Noise / init.',9,'middle')
    rect(228,22,100,23,'#ECE5F1','#765C88'); text(278,36,'Denoise k → k−1',9,'middle')
    rect(355,22,112,23,'#E3EDE5','#4A7458'); text(411,36,'Action sequence',9,'middle')
    line(201,33,227,33,True); line(328,33,354,33,True)
    # Conditioning routed below, not through the noise initializer.
    line(52,45,52,55); line(52,55,278,55); line(278,55,278,46,True)
    text(165,65,'conditioning (fixed within inference)',8,'middle'); text(344,56,'repeat K steps',8,'middle')
    text(8,83,'(b) Robot time: two consecutive decisions',11,weight='bold')
    for i in range(first,last+1):
        text(x(i)+step/2,96,time_label(i),8,'middle')
    for cycle,decision in enumerate((0,execution)):
        y = 102+55*cycle
        text(8,y+9,f'Cycle {cycle+1}',9,weight='bold')
        text(56,y+9,'Observe',8); text(56,y+25,'Predict',8); text(56,y+41,'Execute',8)
        line(x(decision),y-3,x(decision),y+47,dash=True)
        for lane,indices in [('observe',range(decision-observation+1,decision+1)),('predict',range(decision,decision+prediction)),('execute',range(decision,decision+execution))]:
            row = {'observe':0,'predict':1,'execute':2}[lane]
            for i in indices:
                role = lane if lane!='predict' else ('planned_prefix' if i<decision+execution else 'planned_tail')
                fill,stroke = {'observe':('#E3ECF5','#496A8A'),'planned_prefix':('#E3EDE5','#4A7458'),'planned_tail':('white','#4A7458'),'execute':('#E3EDE5','#4A7458')}[role]
                dash = ' stroke-dasharray="2 1.5"' if role=='planned_tail' else ''
                rect(x(i)+1,y+16*row,step-2,12,fill,stroke,f'data-cycle="{cycle}" data-lane="{lane}" data-index="{i}" data-role="{role}"{dash}')
                text(x(i)+step/2,y+16*row+9,'o' if lane=='observe' else 'a',8,'middle')
        # Boundary after the last executed action, not after the entire plan.
        bx=x(decision+execution)
        line(bx,y+32,bx,y+47,dash=True)
    text(8,218,f'Illustrative: Tₒ={observation}, Tₚ={prediction}, Tₐ={execution}; dashed cells = unexecuted plan tail.',8)
    p.append('</svg>')
    return '\n'.join(p)+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.write_text(render(**json.loads(args.spec.read_text(encoding='utf-8'))),encoding='utf-8')

if __name__=='__main__':
    main()
