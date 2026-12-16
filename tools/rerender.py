"""Re-renders every tutorial section in src/ from tools/tutorials.py, adding the What-this-means notes."""
import re, sys, copy
sys.path.insert(0, 'tools')
from tutorials import TUTORIALS, COMBINE, render
from means import MEANS, READING

def with_means(fn, t):
    t = copy.deepcopy(t)
    parts = []
    for ptitle, steps in t['parts']:
        steps = list(steps)
        for (f, pref, i), m in MEANS.items():
            if f == fn and ptitle.startswith(pref):
                assert ' MEANS: ' not in steps[i], (fn, ptitle, i)
                steps[i] = steps[i] + ' MEANS: ' + m
        parts.append((ptitle, steps))
    t['parts'] = parts
    if fn.startswith('chapter1') and 'How to read a formula' not in t['extra']:
        t['extra'] = t['extra'] + '\n' + READING
    return t

def replace_section(path, sid, t):
    s = open(path).read()
    a = s.index(f'<h2 id="{sid}">')
    m = re.search(r'\n<h2 id=', s[a + 5:])
    b = a + 5 + m.start() + 1 if m else len(s)
    num = re.search(r'<span class="num">(\d+)</span>', s[a:b]).group(1)
    keep = ''
    if 'Questions you could ask our guests' in s[a:b]:
        g = s.index('<div class="callout callout-ai"><strong>Questions you could ask our guests</strong>', a)
        keep = s[g:s.index('</div>', g) + 6] + '\n\n'
    s = s[:a] + render(num, sid, t) + keep + s[b:]
    open(path, 'w').write(s)

used = set()
for fn, t in TUTORIALS.items():
    replace_section('src/' + fn, 'tutorial', with_means(fn, t))
replace_section('src/cleaning.html', 'combine-tutorial', COMBINE)
missing = [k for k in MEANS if k[0] not in TUTORIALS]
print('done', missing)
