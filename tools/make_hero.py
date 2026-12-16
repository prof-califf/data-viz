"""Builds the animated dashboard on the home page from real Sample - Superstore numbers
(latest year vs. the year before). Students rebuild it in the Chapter 3 tutorial.
Writes src/hero-dashboard.svg.inc"""
INK='#14181D'; GRAY='#5A626C'; LG='#9AA1AB'; RULE='#E7E7E2'; PINK='#FF3D8A'; PINKT='#D61F69'
TEAL='#2FD3B5'; TEALD='#0E8F78'; F="font-family:Inter,Helvetica,Arial,sans-serif"; SERIF="font-family:Fraunces,Georgia,serif"
def poly(xs,ys): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in zip(xs,ys))
def beat(L,x,y): return (f'<g class="beat"><circle cx="{x}" cy="{y}" r="10" fill="{PINK}"/>'
    f'<text x="{x}" y="{y+4}" text-anchor="middle" fill="#fff" style="{F};font-size:11px;font-weight:700">{L}</text></g>')
# Profit ratio (%) by region, four years, and sales growth in the latest year (Sample - Superstore)
PR={'East':[14.0,13.5,11.3,15.7],'South':[11.4,11.7,18.9,7.2],'West':[13.4,14.7,12.9,17.6],'Central':[0.5,11.4,13.5,5.1]}
GROWTH=[('West',37,TEALD,'+37%'),('South',31,'#C9CED6','+31%'),('East',19,'#C9CED6','+19%'),('Central',0,PINK,'-1%')]
KPIS=[('Revenue vs. last year','$746K','+21%',TEALD),('Profit ratio vs. last year','12.9%','-0.6 pts',PINKT),('Customers vs. last year','700','+8%',TEALD)]
W,H=800,340; g=''
g+=f'<rect x="10" y="10" width="600" height="314" rx="10" fill="#FCFCFA"/>'
g+=f'<text x="40" y="36" fill="{LG}" style="{F};font-size:11px">For: VP of Sales &#183; latest year vs. the year before</text>'
g+=f'<text x="40" y="60" fill="{INK}" style="{SERIF};font-size:18px;font-weight:600">West is growing. Central is slipping.</text>'
g+=f'<text x="590" y="36" text-anchor="end" fill="{LG}" style="{F};font-size:11px">Sample - Superstore</text>'
for i,(l,v,d,c) in enumerate(KPIS):
    x=30+i*190
    g+=f'<rect x="{x}" y="74" width="176" height="62" rx="6" fill="#fff" stroke="{RULE}"/>'
    g+=f'<text x="{x+14}" y="93" fill="{GRAY}" style="{F};font-size:11px">{l}</text>'
    g+=f'<text x="{x+14}" y="122" fill="{INK}" style="{SERIF};font-size:22px;font-weight:600">{v}</text>'
    g+=f'<text x="{x+162}" y="122" text-anchor="end" fill="{c}" style="{F};font-size:12px;font-weight:700">{d}</text>'
# trend panel
g+=f'<rect x="30" y="148" width="300" height="160" rx="6" fill="#fff" stroke="{RULE}"/><text x="44" y="168" fill="{GRAY}" style="{F};font-size:11px">Profit ratio by region, last four years</text>'
xs=[62+i*76 for i in range(4)]
def yv(v): return 284-v*5.4
for r in ['East','South','West','Central']:
    vals=PR[r]; col={'West':TEALD,'Central':PINK}.get(r,'#D5D9DE'); w=2.8 if r in ('West','Central') else 1.6
    cls=' class="hl" pathLength="1"' if r=='Central' else ''
    g+=f'<polyline{cls} points="{poly(xs,[yv(v) for v in vals])}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
g+=f'<circle class="dot" cx="{xs[-1]}" cy="{yv(5.1):.1f}" r="4" fill="{PINK}"/>'
g+=f'<text x="{xs[-1]+9}" y="{yv(5.1)+4:.1f}" fill="{PINKT}" style="{F};font-size:10.5px;font-weight:700">Central</text>'
g+=f'<text x="{xs[-1]+9}" y="{yv(17.6)+4:.1f}" fill="{TEALD}" style="{F};font-size:10.5px;font-weight:700">West</text>'
g+=f'<text x="{xs[0]}" y="302" text-anchor="middle" fill="{LG}" style="{F};font-size:10px">4 yrs ago</text><text x="{xs[-1]}" y="302" text-anchor="middle" fill="{LG}" style="{F};font-size:10px">Last year</text>'
# growth panel
g+=f'<rect x="344" y="148" width="246" height="160" rx="6" fill="#fff" stroke="{RULE}"/><text x="358" y="168" fill="{GRAY}" style="{F};font-size:11px">Sales growth by region, last year</text>'
for i,(r,v,c,t) in enumerate(GROWTH):
    y=182+i*29; wd=max(v*3.9,2)
    g+=f'<text x="358" y="{y+13}" fill="{INK}" style="{F};font-size:11px">{r}</text><rect class="bar" x="410" y="{y}" width="{wd}" height="17" rx="2" fill="{c}"/>'
    g+=f'<text x="{410+wd+6}" y="{y+13}" fill="{GRAY}" style="{F};font-size:10.5px">{t}</text>'
# the ask
g+=f'<g class="rec"><path d="M590 196 C 612 200, 618 214, 626 220" fill="none" stroke="{TEAL}" stroke-width="1.6" stroke-dasharray="4 3"/>'
g+=f'<rect x="626" y="196" width="160" height="112" rx="8" fill="{TEAL}"/>'
g+=f'<text x="640" y="218" fill="{INK}" style="{F};font-size:11px;font-weight:700">The ask</text>'
for k,line in enumerate(['Move Q1 growth','budget to West.','Cap Central','discounts at 20%.']):
    g+=f'<text x="640" y="{240+k*16}" fill="{INK}" style="{F};font-size:12.5px">{line}</text>'
g+='</g>'
g+=beat('A',24,32)+beat('B',24,55)+beat('C',206,74)+beat('D',30,192)+beat('E',626,196)
g+=f'<text x="630" y="30" fill="{TEAL}" style="{F};font-size:11px;font-weight:700;letter-spacing:.12em">THE RECIPE</text>'
for k,(L,t) in enumerate([('A','Audience framing'),('B','Big Idea'),('C','Context'),('D','Design with purpose'),('E','End with the ask')]):
    y=54+k*26
    g+=f'<circle cx="638" cy="{y-4}" r="8" fill="{PINK}"/><text x="638" y="{y}" text-anchor="middle" fill="#fff" style="{F};font-size:10px;font-weight:700">{L}</text><text x="654" y="{y}" fill="#C9CED6" style="{F};font-size:12px">{t}</text>'
svg=(f'<svg class="herochart" viewBox="0 0 {W} {H}" role="img" aria-label="A sales dashboard built on Tableau\'s Sample Superstore data, titled West is growing, Central is slipping. '
     f'Revenue is up 21 percent, profit ratio is 12.9 percent, down 0.6 points, and customers are up 8 percent. Central\'s profit ratio fell to 5.1 percent last year while West rose to 17.6 percent. '
     f'Sales grew 37 percent in West and fell 1 percent in Central. Pink markers A to E show the five ingredients of a data story. The ask: move Q1 growth budget to West and cap Central discounts at 20 percent.">{g}</svg>')
open('src/hero-dashboard.svg.inc','w').write(svg)
print(len(svg))
