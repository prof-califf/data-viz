"""Writes src/schedule.html as week cards (same layout as the Intro to AI schedule)."""
C1='chapter1-thinking-like-an-analyst.html'; C2='chapter2-choosing-the-right-visual.html'
C3='chapter3-building-dashboards-that-tell-a-story.html'; C4='chapter4-designing-interactive-dashboards.html'
C5='chapter5-seeing-change-over-time.html'; C6='chapter6-showing-how-parts-make-up-the-whole.html'
C7='chapter7-cut-the-noise-then-direct-attention.html'; C8='chapter8-ai-and-the-data-storyteller.html'
WU=lambda n: f'HoA {n}<span class="tag">due</span>'
WUP='Your write-up for Camille, organized by the <a href="recipe.html#writeup">recipe</a>, A to E, with your Tableau Public profile link at the top. Attach your Tableau files (.twbx). 11:59 pm in Canvas.'
WEEKS=[
 (1,'Thinking Like an Analyst','Jan 4 &ndash; 10',None,[
  ('quiet','Monday','No class','The quarter begins Wednesday.'),
  ('','Wednesday &middot; self-guided',f'<a href="first-day.html">First day</a> &middot; <a href="{C1}">Chapter 1</a>','No class meeting. Watch the welcome video, and start HoA 1: get set up, then find a data story you admire. Read Chapter 1: what makes a data story, and the recipe.'),
  ('due','Sunday &middot; 11:59','HoA 1: get set up, and explore Tableau Public<span class="tag">due</span>','Part 1: setup. Part 2: three questions on Chapter 1. Part 3: pick two vizzes on Tableau Public and look at them with a critical eye. One document in Canvas.')]),
 (2,'Match the Chart to the Question','Jan 11 &ndash; 17','guests',[
  ('','Monday &middot; guests',f'First day in the room &middot; <a href="hoa-2.html#fernway">HoA 2, Part 1</a>','Course intro and how analysts think. Then your first 25 minutes in Tableau, with running shoe data. Then guests from Brooks Running: "Thinking Like an Analyst at Brooks Running," with time for your questions. No pod meeting this week. Brooks internship applications close Jan 22.'),
  ('','Wednesday &middot; practice + workday',f'<a href="{C2}">Chapter 2</a> &middot; meet your pod and your client','Meet your pod (assigned in Canvas): it&rsquo;s also your team for the cases and the Group Project. Five minutes of introductions. Then finish <a href="hoa-2.html#fernway">HoA 2, Part 1</a> (Fernway, Steps 6 to 9), and read the first brief from Camille, your manager, and start HoA 2, Part 2. Whatever you don&rsquo;t finish in class is homework.'),
  ('due','Sunday &middot; 11:59',WU(2),WUP)]),
 (3,'Building Dashboards That Tell a Story','Jan 18 &ndash; 24','m1',[
  ('quiet','Monday','No class','Martin Luther King Jr. Day.'),
  ('','Wednesday &middot; lecture + HoA',f'<a href="{C3}">Chapter 3</a>','One class day this week, so: pod meeting, the lecture, your first interview with Camille in the AI Client, then work on HoA 3 at your own pace (Part 1, build the dashboard from the front of this book; Part 2, Camille&rsquo;s board page). Last 15 minutes: project work time. Before your team combines its data, do the <a href="cleaning.html#combine-tutorial">combine tables tutorial</a>. Anything you don&rsquo;t finish in class is homework, due Sunday.'),
  ('due','Sunday &middot; 11:59','HoA 3 and Project Milestone 1<span class="tag">due</span>','Milestone 1: your project brief, story card, team charter, and data check. See <a href="project.html">The Group Project</a>.')]),
 (4,'Designing Interactive Dashboards','Jan 25 &ndash; 31','case',[
  ('','Monday &middot; lecture + case',f'<a href="{C4}">Chapter 4</a> &middot; Case Competition 1 kickoff',f'Pod meeting, lecture, then teams get the case: <a href="hoa-4.html#case-brief">Harbor Lane Coffee</a>. Clean the data, find the story, build. The <a href="hoa-4.html#tutorial">HoA 4, Part 1</a> tutorial is homework before Wednesday; your team needs its skills.'),
  ('','Wednesday &middot; presentations','Case Competition 1 pitches','Every team presents a five-minute pitch.'),
  ('due','Sunday &middot; 11:59','HoA 4: Case 1 team write-up<span class="tag">due</span>','One write-up per team, A to E. See <a href="hoa-4.html">HoA 4</a>.')]),
 (5,'Seeing Change Over Time','Feb 1 &ndash; 7','pitch',[
  ('','Monday &middot; pitches + HoA',f'Milestone 1 pitches &middot; <a href="{C5}">Chapter 5</a>','Three-minute project pitches, then the lecture and HoA 5, Part 1 (practice).'),
  ('','Wednesday &middot; lab','Your own analysis &middot; project work time','Your workday: a short demo of the five-step data check, then HoA 5, Part 2, for Camille (you&rsquo;ll run the check on her data yourself). Last 35 minutes: project work time to plan your rough cut and your outside check.'),
  ('due','Sunday &middot; 11:59',WU(5),WUP)]),
 (6,'Midterm','Feb 8 &ndash; 14','mid',[
  ('','Monday &middot; new tool + project time','Databricks demo &middot; midterm overview &middot; project work time','About 30 minutes on Databricks, a newer data platform with its own AI-powered dashboards (see <a href="chapter1-thinking-like-an-analyst.html#behind">Chapter 1, section 2.3</a>). Then a 15-minute midterm overview and about an hour of project work time. Build a first draft of your dashboard for Milestone 2. The take-home midterm opens after class. The take-home midterm opens at 2:00 pm, right after class.'),
  ('quiet','Wednesday','No class: exam work day','Work on the midterm. It opened Monday at 2:00 pm.'),
  ('due','Tuesday Feb 16 &middot; 11:59 pm','Take-home midterm<span class="tag">due</span>','Also a <a href="portfolio.html#checkpoints">portfolio checkpoint</a>: pick and polish your best three.')]),
 (7,'Showing How Parts Make Up the Whole','Feb 15 &ndash; 21','m2',[
  ('quiet','Monday','No class',"Presidents' Day."),
  ('','Wednesday &middot; rough cuts + HoA',f'Milestone 2 rough-cut stories &middot; <a href="{C6}">Chapter 6</a>','Your team tells its rough-cut story to a partner team, and you trade feedback (about 40 minutes, in place of the pod meeting). One class day this week, so then a shorter lecture and time to start HoA 6 at your own pace. Whatever you don&rsquo;t finish is homework.'),
  ('due','Sunday &middot; 11:59','HoA 6 and Milestone 2 write-up<span class="tag">due</span>','See <a href="project.html">The Group Project</a> for what goes in Milestone 2.')]),
 (8,'Make Your Point Obvious','Feb 22 &ndash; 28','case',[
  ('','Monday &middot; lecture + case',f'<a href="{C7}">Chapter 7</a> &middot; Case Competition 2 kickoff',f'Pod meeting, lecture, then your pod gets the case: <a href="hoa-7.html#case-brief">Cedar Ridge Outfitters</a>. The <a href="hoa-7.html#tutorial">HoA 7, Part 1</a> tutorial is homework before Wednesday; your team needs its skills.'),
  ('','Wednesday &middot; presentations','Case Competition 2 pitches','Every team presents, with guests from industry helping judge.'),
  ('due','Sunday &middot; 11:59','HoA 7: Case 2 team write-up<span class="tag">due</span>','One write-up per team, A to E. See <a href="hoa-7.html">HoA 7</a>.')]),
 (9,'AI and the Data Storyteller','Mar 1 &ndash; 7',None,[
  ('','Monday &middot; lecture + tutorial',f'<a href="{C8}">Chapter 8</a>','Pod meeting, lecture, then HoA 8: Part 1, fact-check an AI summary of Superstore; then Part 2: fact-check your own team&rsquo;s project story before Milestone 3.'),
  ('','Wednesday &middot; project work time','Project work time &middot; dress rehearsal','The whole class period is for your project. It ends with a dress rehearsal with your week 7 partner team.'),
  ('due','Sunday &middot; 11:59',WU(8),WUP)]),
 (10,'Project Presentations','Mar 8 &ndash; 12','final',[
  ('','Monday &middot; pitches','Final pitches, day 1<span class="tag">due</span>','Milestone 3 (pitch, client report, dashboard) is due before class. About half the teams pitch to the class and guests from industry.'),
  ('','Wednesday &middot; pitches','Final pitches, day 2','The rest of the teams pitch.'),
  ('','Wednesday &middot; 2:00 pm','Take-home final exam opens<span class="tag">exam</span>','The take-home final opens in Canvas at 2:00 pm, right after class. Due one week later, Wednesday, Mar 17, at 2:00 pm.')]),
 ('Finals','Final exam','Week of Mar 15',None,[
  ('due','Wednesday &middot; 2:00 pm','Take-home final exam<span class="tag">due</span>','Due in Canvas at 2:00 pm.'),
  ('','Optional','Build a portfolio site','Want more than your Tableau Public profile? Build a one-page <a href="portfolio.html#final">portfolio site with Claude</a>. Recommended, not required.')]),
]
out=['''<header class="chaphead schedhead">
<p class="eyebrow">Western Washington University &middot; MIS 435 &middot; Winter 2027</p>
<h1>The <span class="hl">Schedule</span></h1>
<p class="anchor">One chapter a week, one rhythm all quarter. Mondays and Wednesdays, 12:00 to 1:50 pm, PH 047.
Canvas has the final due dates. Grading and policies are in the <a href="syllabus.html">syllabus</a>.</p>
<p class="factline">First class Wed Jan 6 &middot; Brooks guests Mon Jan 11 &middot; case competitions weeks 4 and 8 &middot; midterm due Tue Feb 16 &middot; final pitches Mar 8 and 10 &middot; final exam due Wed Mar 17</p>
</header>

<div class="rhythm"><div class="label">The weekly rhythm &middot; every week unless marked</div>
<p><b>Monday:</b> a <a href="speaking.html">pod meeting</a> in your pod, the lecture, then <b>Part 1 of the week's hands-on assignment (HoA)</b>: the practice tutorial, the week's skill step by step on practice data.</p>
<p><b>Wednesday:</b> <b>Part 2 of the HoA, your own analysis</b>: the same skills on Cascade Valley's ER data, answering Camille's real business question. Think of it as a workday: you're a junior analyst, and your manager has this week's task waiting for you (see <a href="#wednesday">how Wednesday works</a>). Finish it as homework.</p>
<p><b>Sunday, 11:59 pm:</b> the HoA is due, Parts 1 and 2 in one document. One assignment a week, always Sunday.</p>
<p><b>One-day weeks (3 and 7):</b> the lecture, then time to work on your HoA.</p>
<p><b>Case weeks (4 and 8):</b> the case is the HoA. Teams get it Monday and pitch Wednesday.</p>
</div>

<div class="callout" id="wednesday"><strong>How Wednesday works: your workday</strong>
<p>On Wednesdays you're a junior analyst on the emergency services team at Cascade Valley Medical Center. You sit down, your manager, Camille, has a new task waiting for you, and your job is to get it done well. Everyone in the room has the same task, so when you're stuck, ask a coworker. That's what coworkers are for.</p>
<p><strong>12:00, team huddle (about 10 minutes).</strong> We fix the most common snags from Monday's tutorial, then read this week's task out loud. Save your work to OneDrive or a USB drive all day: lab computers erase your files when you log out.</p>
<p><strong>Then, at your own pace, like a real workday:</strong></p>
<ol>
<li><strong>Get the details from your manager.</strong> Open the AI Client and ask your questions before you build. Then fill in your requirements brief.</li>
<li><strong>Do the work.</strong> Build the chart or dashboard that answers her question.</li>
<li><strong>Ask a coworker to look.</strong> When you think you're done, find someone else who's done and swap seats. Read only their title and say their point back to them. If they can't say your point back, fix your title.</li>
<li><strong>Then pick one:</strong> the stretch step in the tutorial, your team project, helping a coworker who's stuck, or check in with me and head out.</li>
</ol>
<p>Still going at 1:50? That's normal. Your manager needs it by Sunday at 11:59 p.m., in the write-up, with an email that tells her what you found and what she should do.</p></div>

<div class="legend"><span>HoA Part 1 Monday</span><span>HoA Part 2 Wednesday</span><span>HoA due Sunday, 11:59 pm</span><span>No class Jan 18 or Feb 15</span><span>No class Wed Feb 10</span></div>
''']
for num,title,dates,kind,slots in WEEKS:
    wl=f'Week {num}' if isinstance(num,int) else num
    out.append(f'<div class="wk" id="week{num}"><div class="whead"><div><span class="wnum">{wl}</span><h3>{title}</h3></div><div class="dates">{dates}</div></div>')
    for cls,when,h,p in slots:
        out.append(f'<div class="slot {cls}"><div class="when">{when}</div><div><h4>{h}</h4><p>{p}</p></div></div>')
    out.append('</div>')
out.append('''
<div class="callout"><strong>Every lab week you'll turn in</strong>
<p>One <a href="recipe.html#writeup">weekly write-up</a>, organized by the recipe:</p>
<ul>
<li><strong>A.</strong> Audience, plus the questions you asked Camille and what you learned</li>
<li><strong>B.</strong> Your Big Idea, matching your dashboard title</li>
<li><strong>C.</strong> Context and guardrails</li>
<li><strong>D.</strong> Your Tableau Public link and why you chose that chart</li>
<li><strong>E.</strong> Your client email, ending with the ask</li>
<li><strong>Reflection:</strong> AI declaration, pod meeting note, resume bullet</li>
</ul></div>
''')
open('src/schedule.html','w').write('\n'.join(out))
