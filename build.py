"""Builds the site: wraps every page in src/ with the shared head, navigation,
and scripts, and writes the finished page to the repo root.

    python3 build.py

Edit pages in src/, never the built copies in the root. Add a chapter by
writing src/<file>.html and flipping its entry in CHAPTERS from None to the file.
"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
BOOK = "Data Visualization &amp; Storytelling in an AI World"
SHORT = "Data Viz &amp; Storytelling"

# (file or None if not written yet, label, title)
CHAPTERS = [
    ("chapter1-thinking-like-an-analyst.html", "Chapter 1 &middot; Week 1", "Thinking Like an Analyst"),
    ("chapter2-choosing-the-right-visual.html", "Chapter 2 &middot; Week 2", "Match the Chart to the Question"),
    ("chapter3-building-dashboards-that-tell-a-story.html", "Chapter 3 &middot; Week 3", "Building Dashboards That Tell a Story"),
    ("chapter4-designing-interactive-dashboards.html", "Chapter 4 &middot; Week 4", "Designing Interactive Dashboards"),
    ("chapter5-seeing-change-over-time.html", "Chapter 5 &middot; Week 5", "Seeing Change Over Time"),
    ("chapter6-showing-how-parts-make-up-the-whole.html", "Chapter 6 &middot; Week 7", "Showing How Parts Make Up the Whole"),
    ("chapter7-cut-the-noise-then-direct-attention.html", "Chapter 7 &middot; Week 8", "Make Your Point Obvious"),
    ("chapter8-ai-and-the-data-storyteller.html", "Chapter 8 &middot; Week 9", "AI and the Data Storyteller"),
]

COURSE = [
    ("syllabus.html", "", "Syllabus"),
    ("schedule.html", "", "Schedule"),
    ("project.html", "", "Group Project"),
    ("portfolio.html", "", "Portfolio"),
    ("recipe.html", "", "Data Story Recipe"),
    ("chart-chooser.html", "", "Chart Chooser"),
    ("speaking.html", "", "Pod Meetings"),
    ("about.html", "", "About This Book"),
]

HOAS = [("assignments.html", "Start here", "All HoAs: how they work and how they're graded")] + [
    (f"hoa-{n}.html", f"HoA {n} &middot; {lbl}", t) for n, lbl, t in [
    (1, "Week 1 &middot; Due Sun Jan 10", "Get set up, and explore Tableau Public"),
    (2, "Week 2 &middot; Due Sun Jan 17", "Get to know Tableau, and meet your manager"),
    (3, "Week 3 &middot; Due Sun Jan 24", "Your first story dashboard"),
    (4, "Week 4 &middot; Due Sun Jan 31", "Case competition 1: Harbor Lane Coffee"),
    (5, "Week 5 &middot; Due Sun Feb 7", "What's changing, and is it real?"),
    (6, "Week 7 &middot; Due Sun Feb 21", "What's the mix, and where is it moving?"),
    (7, "Week 8 &middot; Due Sun Feb 28", "Case competition 2: Cedar Ridge Outfitters"),
    (8, "Week 9 &middot; Due Sun Mar 7", "Fact-check the AI, then your own story"),
]]

AI_PAGES = [
    ("primer.html", "Read first", "How to use AI for data viz and storytelling"),
    ("clients.html", "Week 3 on", "Meet your manager: Camille at Cascade Valley"),
]

DATA = [
    ("data.html", "", "Data Dictionary"),
    ("cleaning.html", "", "Cleaning Your Data"),
    ("data/cascade-valley-er.csv", "", "Cascade Valley ER data (.csv)"),
    ("data/electric-car-sales.csv", "", "Electric car sales (.csv)"),
]

# (src file, page title, kind)
PAGES = [
    ("index.html", BOOK, "home"),
    ("about.html", "About this book", "page"),
    ("portfolio.html", "Your Data Viz Portfolio", "page"),
    ("recipe.html", "The Data Story Recipe", "page"),
    ("chart-chooser.html", "Chart Chooser", "page"),
    ("syllabus.html", "Syllabus", "page"),
    ("schedule.html", "Schedule", "page"),
    ("data.html", "Data Dictionary", "page"),
    ("cleaning.html", "Cleaning Your Data", "page"),
    ("clients.html", "Meet Your Manager", "page"),
    ("project.html", "The Group Project", "page"),
    ("first-day.html", "First day", "page"),
    ("speaking.html", "Talking data", "page"),
    ("primer.html", "How to Use AI for Data Viz and Storytelling", "page"),
 ("assignments.html", "Hands-on Assignments", "page"),
] + [(f, t, "chapter") for f, _, t in CHAPTERS if f] + [(f, f"HoA {i}: {t}", "chapter") for i, (f, _, t) in enumerate(HOAS[1:], 1)]


def menu(items, current):
    out = []
    for href, label, title in items:
        if href is None:
            out.append(f'<a class="soon" href="#"><span class="lbl">{label}</span>{title} (coming soon)</a>')
        else:
            cls = ' class="current"' if href == current else ""
            lbl = f'<span class="lbl">{label}</span>' if label else ""
            out.append(f'<a{cls} href="{href}">{lbl}{title}</a>')
    return "\n      ".join(out)


def nav(current):
    return f'''<nav class="topnav" aria-label="Site">
  <div class="topnav-in">
    <a class="topnav-brand" href="./">{SHORT}</a>
    <div class="dd">
      <button class="dd-btn" aria-expanded="false" aria-haspopup="true" data-dd="ddk">Course<span class="caret">&#9660;</span></button>
      <div class="dd-menu" id="ddk">
      {menu(COURSE, current)}
      </div>
    </div>
    <div class="dd">
      <button class="dd-btn" aria-expanded="false" aria-haspopup="true" data-dd="ddc">Chapters<span class="caret">&#9660;</span></button>
      <div class="dd-menu" id="ddc">
      {menu(CHAPTERS, current)}
      </div>
    </div>
    <div class="dd">
      <button class="dd-btn" aria-expanded="false" aria-haspopup="true" data-dd="ddh">HoAs<span class="caret">&#9660;</span></button>
      <div class="dd-menu" id="ddh">
      {menu(HOAS, current)}
      </div>
    </div>
    <div class="dd">
      <button class="dd-btn" aria-expanded="false" aria-haspopup="true" data-dd="dda">AI<span class="caret">&#9660;</span></button>
      <div class="dd-menu" id="dda">
      {menu(AI_PAGES, current)}
      </div>
    </div>
    <div class="dd">
      <button class="dd-btn" aria-expanded="false" aria-haspopup="true" data-dd="ddd">Data<span class="caret">&#9660;</span></button>
      <div class="dd-menu" id="ddd">
      {menu(DATA, current)}
      </div>
    </div>
    <button class="theme-btn" id="themebtn" type="button" aria-label="Switch to dark mode" title="Light or dark"><span class="ico-moon" aria-hidden="true">&#9790;</span><span class="ico-sun" aria-hidden="true">&#9788;</span></button>
  </div>
</nav>'''


SCRIPTS = '''<script>
(function(){
  var btns=[].slice.call(document.querySelectorAll('.dd-btn[data-dd]'));
  function closeAll(){btns.forEach(function(b){var m=document.getElementById(b.getAttribute('data-dd'));m.classList.remove('open');b.setAttribute('aria-expanded','false');});}
  btns.forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();var m=document.getElementById(b.getAttribute('data-dd'));var open=m.classList.contains('open');closeAll();if(!open){m.classList.add('open');b.setAttribute('aria-expanded','true');}});});
  document.addEventListener('click',closeAll);
  document.querySelectorAll('ul.checklist').forEach(function(ul,ui){[].slice.call(ul.children).forEach(function(li,i){var k='ck:'+location.pathname+':'+ui+':'+i;li.setAttribute('role','checkbox');li.setAttribute('tabindex','0');var set=function(on){li.classList.toggle('done',on);li.setAttribute('aria-checked',on?'true':'false');};var v=null;try{v=localStorage.getItem(k);}catch(e){}set(v==='1');var flip=function(e){if(e.target.closest('a'))return;e.stopPropagation();var on=!li.classList.contains('done');set(on);try{localStorage.setItem(k,on?'1':'0');}catch(err){}};li.addEventListener('click',flip);li.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();flip(e);}});});});
  document.querySelectorAll('[data-expires]').forEach(function(el){if(new Date()>=new Date(el.getAttribute('data-expires')+'T00:00:00'))el.remove();});
  var th=document.getElementById('themebtn');
  if(th){var setLbl=function(){var d=document.documentElement.getAttribute('data-theme')==='dark';th.setAttribute('aria-label',d?'Switch to light mode':'Switch to dark mode');};setLbl();
    th.addEventListener('click',function(){var d=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',d);try{localStorage.setItem('theme',d);}catch(e){}setLbl();});}
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll();});
  var t=document.getElementById('toc'),tb=document.getElementById('tocbtn');
  if(t&&tb){var u=function(){tb.hidden=t.getBoundingClientRect().bottom>0;};window.addEventListener('scroll',u,{passive:true});u();}
  var pb=document.querySelector('.partbar');
  if(pb){var nv=document.querySelector('.topnav');var wr=pb.parentNode,sub=wr.querySelector('.pb-sub'),btn=sub.querySelector('.pb-btn'),now=sub.querySelector('.pb-now'),menu=sub.querySelector('.pb-menu');var links=[].slice.call(pb.querySelectorAll('a[data-pb]'));
    var secs=links.map(function(a){return document.getElementById(a.getAttribute('data-pb'));});
    var top=function(){return (nv?nv.offsetHeight:0);};
    wr.style.top=top()+'px';
    /* the jump-to menu: every heading inside each part */
    var groups=secs.map(function(){return [];});
    document.querySelectorAll('main h3[id]').forEach(function(h){if(h.closest('details'))return;var k=-1;
      secs.forEach(function(s,i){if(s&&(s.compareDocumentPosition(h)&4))k=i;});if(k<0)return;
      var t=h.querySelector('.ttl'),c=(t||h).cloneNode(true),l=c.querySelector('.bq-label');if(l)l.remove();
      var m=/^step-([0-9]+)$/.exec(h.id);groups[k].push({h:h,n:m?m[1]:'',t:c.textContent.trim()});});
    var showMenu=function(o){menu.hidden=!o;btn.setAttribute('aria-expanded',o?'true':'false');};
    btn.addEventListener('click',function(){showMenu(menu.hidden);});
    document.addEventListener('click',function(e){if(!sub.contains(e.target)||e.target.closest('.pb-menu a'))showMenu(false);});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!menu.hidden){showMenu(false);btn.focus();}});
    var fill=function(p){menu.textContent='';(groups[p]||[]).forEach(function(x){var a=document.createElement('a');a.href='#'+x.h.id;
      if(x.n){var b=document.createElement('b');b.textContent='Step '+x.n;a.appendChild(b);}
      a.appendChild(document.createTextNode(x.t));menu.appendChild(a);});};
    var label=function(p,y){var g=groups[p]||[],j=-1;g.forEach(function(x,i){if(x.h.getBoundingClientRect().top<=y)j=i;});
      var steps=g.filter(function(x){return x.n;}).length,x=g[j];
      now.textContent=x?(x.n?'Step '+x.n+' of '+steps+': ':'')+x.t:(steps?'Jump to a step':'Jump to a section');
      [].forEach.call(menu.children,function(a,i){a.classList.toggle('on',i===j);if(i===j)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');});};
    var upd=function(){var y=Math.max(top()+pb.offsetHeight+80,window.innerHeight*0.4),cur=-1;secs.forEach(function(h,i){if(h&&h.getBoundingClientRect().top<=y)cur=i;});
      var start=secs[0]?secs[0].getBoundingClientRect().top>y:true;
      links.forEach(function(a,i){a.classList.toggle('on',i===cur);});
      if(cur>=0&&cur!==pb._c){pb._c=cur;var a=links[cur];pb.scrollLeft=a.offsetLeft-pb.offsetLeft-8;}
      pb.classList.toggle('pb-pre',start);
      var has=cur>=0&&!start&&groups[cur].length>0;if(sub._p!==cur){sub._p=cur;showMenu(false);fill(cur);}sub.hidden=!has;if(has)label(cur,y);};
    window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',function(){wr.style.top=top()+'px';upd();});upd();}
  window.addEventListener('beforeprint',function(){document.querySelectorAll('details').forEach(function(d){d.open=true;});});
})();
</script>'''


def number_h3(body):
    """Give h3s outside <details> a number like 2.1, after their h2."""
    out, h2, sub, depth, pos = [], None, 0, 0, 0
    for m in re.finditer(r'<details|</details>|<h2 id="[^"]+"><span class="num">(\d+)</span>|<h3 id="([^"]+)">', body):
        t = m.group(0)
        if t == "<details": depth += 1
        elif t == "</details>": depth -= 1
        elif t.startswith("<h2"): h2, sub = m.group(1), 0
        elif depth == 0 and h2:
            sub += 1
            out.append(body[pos:m.end()] + f'<span class="num">{h2}.{sub}</span>')
            pos = m.end()
    out.append(body[pos:])
    return "".join(out)


import hashlib
CSSV = hashlib.md5(open(os.path.join(ROOT, "site.css"), "rb").read()).hexdigest()[:8]


def part_badges(fname, body):
    """On HoA pages, 'Step 2' badges become 'Part 1 &middot; Step 2'."""
    if not fname.startswith("hoa-"):
        return body
    out, part, pos = [], None, 0
    for m in re.finditer(r'<h2 id="[^"]+">Part (\d+)|<h2 |<span class="badge">(Step [^<]*)</span>', body):
        if m.group(1): part = m.group(1)
        elif m.group(0) == "<h2 ": part = None
        elif part:
            out.append(body[pos:m.start()] + f'<span class="badge"><span class="b-part">Part {part}</span> {m.group(2)}</span>')
            pos = m.end()
    out.append(body[pos:])
    return "".join(out)


def part_heads(fname, body):
    """On HoA pages, the 'Part N' at the start of each part heading becomes a teal pill."""
    if not fname.startswith("hoa-"):
        return body
    return re.sub(r'<h2 id="([^"]+)">Part (\d+)\s*(?:\([^)]*\))?:?\s*', r'<h2 id="\1" class="part-h"><span class="part-pill">Part \2</span> ', body)

def partbar(fname, body):
    """Sticky 'you are here' bar for HoA pages, built from the part h2s."""
    if not fname.startswith("hoa-"):
        return body
    items = []
    for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', body):
        hid, txt = m.group(1), re.sub(r"<[^>]+>", "", m.group(2))
        pm = re.match(r"Part (\d+)\s*(?:\(([^)]*)\))?:\s*(.*)", txt)
        if pm:
            when = f'<span class="pb-when">{pm.group(2)}</span>' if pm.group(2) else ""
            items.append(f'<a href="#{hid}" data-pb="{hid}"><span class="pb-n">Part {pm.group(1)}</span><span class="pb-t">{pm.group(3)}</span>{when}</a>')
        elif "upload" in txt.lower():
            items.append(f'<a href="#{hid}" data-pb="{hid}" class="pb-up"><span class="pb-n">&#8679; Upload</span><span class="pb-t">to Canvas</span></a>')
    if len(items) < 2:
        return body
    bar = ('<div class="pbwrap"><nav class="partbar" aria-label="Parts of this assignment"><span class="pb-lbl">You are here:</span>' + "".join(items) + "</nav>"
           '<div class="pb-sub" hidden><button type="button" class="pb-btn" aria-expanded="false" aria-controls="pb-menu"><span class="pb-now"></span><span class="pb-car" aria-hidden="true">&#9662;</span></button>'
           '<div class="pb-menu" id="pb-menu" hidden></div></div></div>\n')
    k = body.find("<h2 ")
    return body[:k] + bar + body[k:]


def page(fname, title, kind, body):
    full_title = title if kind == "home" else f"{title} | {SHORT}"
    if kind == "home":
        main = body
    else:
        main = f'<main class="chapwrap" id="main">\n{body}\n</main>'
    tocbtn = '<a href="#toc" class="tocbtn" id="tocbtn" hidden>Contents &uarr;</a>' if 'id="toc"' in body else ""
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<script>(function(){{var t=null;try{{t=localStorage.getItem('theme');}}catch(e){{}}if(!t){{t=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}}document.documentElement.setAttribute('data-theme',t);}})();</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full_title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v={CSSV}">
</head>
<body>
<a href="#main" class="skiplink">Skip to content</a>
{nav(fname)}
{main}
{tocbtn}
{SCRIPTS}
</body></html>
'''


def main():
    for fname, title, kind in PAGES:
        body = open(os.path.join(SRC, fname), encoding="utf-8").read()
        if "<!--HERO-->" in body:
            body = body.replace("<!--HERO-->", open(os.path.join(SRC, "hero-dashboard.svg.inc"), encoding="utf-8").read())
        if kind == "chapter":
            body = number_h3(body)
        body = part_badges(fname, body)
        body = partbar(fname, body)
        body = part_heads(fname, body)
        html = page(fname, title, kind, body)
        if "—" in html or "&mdash;" in html:
            raise SystemExit(f"{fname}: em dash found. The house style uses none.")
        open(os.path.join(ROOT, fname), "w", encoding="utf-8").write(html)
        print("built", fname)


if __name__ == "__main__":
    main()
