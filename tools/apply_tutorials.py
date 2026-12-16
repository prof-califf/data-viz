import re, sys
sys.path.insert(0, 'tools')
from tutorials import TUTORIALS, render

def section_bounds(s, sid):
    a = s.index(f'<h2 id="{sid}">')
    m = re.search(r'\n<h2 id=|\n<details class="srcbox">', s[a+5:])
    return a, a + 5 + m.start() + 1

for fn, t in TUTORIALS.items():
    p = 'src/' + fn
    s = open(p).read()
    sid = 'minicase' if '<h2 id="minicase">' in s else 'practice'
    a, b = section_bounds(s, sid)
    num = re.search(r'<span class="num">(\d+)</span>', s[a:b]).group(1)
    keep = ''
    if fn.startswith('chapter1'):
        g = s.index('<div class="callout callout-ai"><strong>Questions you could ask our guests</strong>', a)
        keep = s[g:s.index('</div>', g) + 6] + '\n\n'
    s = s[:a] + render(num, 'tutorial', t) + keep + s[b:]
    s = re.sub(r'<a href="#%s"><span class="tnum">(\d+)\.</span> [^<]*</a>' % sid,
               lambda m: f'<a href="#tutorial"><span class="tnum">{m.group(1)}.</span> {t["title"]}</a>', s)
    open(p, 'w').write(s)
    print(fn, sid, num)
