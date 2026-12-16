"""Builds the animated dashboard illustration for the home page hero.
Fictional company (Summit Outdoor), made-up numbers. Writes src/hero-dashboard.svg.inc"""
import random
INK='#14181D'; GRAY='#5A626C'; LG='#9AA1AB'; RULE='#E7E7E2'; PINK='#FF3D8A'; PINKT='#D61F69'
TEAL='#2FD3B5'; TEALD='#0E8F78'; F="font-family:Inter,Helvetica,Arial,sans-serif"; SERIF="font-family:Fraunces,Georgia,serif"
def walk(seed,n,start,drift,sd):
    r=random.Random(seed); y=start; out=[]
    for _ in range(n): out.append(y); y+=drift+r.gauss(0,sd)
    return out
def poly(xs,ys): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in zip(xs,ys))
def beat(L,x,y): return (f'<g class="beat"><circle cx="{x}" cy="{y}" r="10" fill="{PINK}"/>'
    f'<text x="{x}" y="{y+4}" text-anchor="middle" fill="#fff" style="{F};font-size:11px;font-weight:700">{L}</text></g>')
W,H=800,340; g=''
g+=f'<rect x="10" y="10" width="600" height="314" rx="10" fill="#FCFCFA"/>'
g+=f'<text x="40" y="36" fill="{LG}" style="{F};font-size:11px">For: VP of Sales &#183; Summit Outdoor, 2026</text>'
g+=f'<text x="40" y="60" fill="{INK}" style="{SERIF};font-size:18px;font-weight:600">West is growing. East is slipping.</text>'
g+=f'<text x="590" y="36" text-anchor="end" fill="{LG}" style="{F};font-size:11px">Illustration</text>'
for i,(l,v,d,c) in enumerate([('Revenue vs. last year','$4.2M','+8%',TEALD),('Margin vs. last year','31%','-2 pts',PINKT),('New customers','1,840','+12%',TEALD)]):
    x=30+i*190
    g+=f'<rect x="{x}" y="74" width="176" height="62" rx="6" fill="#fff" stroke="{RULE}"/>'
    g+=f'<text x="{x+14}" y="93" fill="{GRAY}" style="{F};font-size:11px">{l}</text>'
    g+=f'<text x="{x+14}" y="122" fill="{INK}" style="{SERIF};font-size:22px;font-weight:600">{v}</text>'
    g+=f'<text x="{x+162}" y="122" text-anchor="end" fill="{c}" style="{F};font-size:12px;font-weight:700">{d}</text>'
g+=f'<rect x="30" y="148" width="300" height="160" rx="6" fill="#fff" stroke="{RULE}"/><text x="44" y="168" fill="{GRAY}" style="{F};font-size:11px">Monthly margin by region</text>'
n=12; xs=[50+i*262/(n-1) for i in range(n)]
for s in range(3):
    g+=f'<polyline points="{poly(xs,walk(s+30,n,206+s*12,0,3))}" fill="none" stroke="#D5D9DE" stroke-width="1.6"/>'
hy=[200+i*6.0+walk(5,n,0,0,1.5)[i] for i in range(n)]
g+=f'<polyline class="hl" points="{poly(xs,hy)}" fill="none" stroke="{PINK}" stroke-width="2.8" stroke-linecap="round" pathLength="1"/><circle class="dot" cx="{xs[-1]:.1f}" cy="{hy[-1]:.1f}" r="4" fill="{PINK}"/>'
g+=f'<text x="52" y="296" fill="{PINKT}" style="{F};font-size:11px;font-weight:700">East slipping</text>'
g+=f'<rect x="344" y="148" width="246" height="160" rx="6" fill="#fff" stroke="{RULE}"/><text x="358" y="168" fill="{GRAY}" style="{F};font-size:11px">Growth by region</text>'
for i,(r,v,c) in enumerate([('West',150,TEALD),('Central',96,'#C9CED6'),('South',78,'#C9CED6'),('East',34,PINK)]):
    y=182+i*29
    g+=f'<text x="358" y="{y+13}" fill="{INK}" style="{F};font-size:11px">{r}</text><rect class="bar" x="410" y="{y}" width="{v}" height="17" rx="2" fill="{c}"/>'
g+=f'<g class="rec"><path d="M590 {196} C 612 200, 618 214, 626 220" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4 3"/>'
g+=f'<rect x="626" y="196" width="160" height="112" rx="8" fill="{TEAL}"/>'
g+=f'<text x="640" y="218" fill="{INK}" style="{F};font-size:11px;font-weight:700">The ask</text>'
for k,line in enumerate(['Move Q1 budget','from East to West.','Review East','in 90 days.']):
    g+=f'<text x="640" y="{240+k*16}" fill="{INK}" style="{F};font-size:12.5px">{line}</text>'
g+='</g>'
g+=beat("A",24,32)+beat("B",24,55)+beat('C',206,74)+beat('D',30,192)+beat('E',626,196)
g+=f'<text x="630" y="30" fill="{TEAL}" style="{F};font-size:11px;font-weight:700;letter-spacing:.12em">THE RECIPE</text>'
for k,(L,t) in enumerate([('A','Audience framing'),('B','Big Idea'),('C','Context'),('D','Design with purpose'),('E','End with the ask')]):
    y=54+k*26
    g+=f'<circle cx="638" cy="{y-4}" r="8" fill="{PINK}"/><text x="638" y="{y}" text-anchor="middle" fill="#fff" style="{F};font-size:10px;font-weight:700">{L}</text><text x="654" y="{y}" fill="#C9CED6" style="{F};font-size:12px">{t}</text>'
svg=(f'<svg class="herochart" viewBox="0 0 {W} {H}" role="img" aria-label="Illustration of a small sales dashboard titled West is growing, East is slipping. '
     f'Pink markers A to E show the five ingredients of a data story: audience, big idea, context, design, and the ask: move Q1 budget from East to West.">{g}</svg>')
open('src/hero-dashboard.svg.inc','w').write(svg)
print(len(svg))
