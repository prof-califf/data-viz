# LEGACY one-time script (Dec 2026). The course is now ER only; edit the chapters directly. Do not rerun.
"""This week's business question, one per lab week per track. Inserted at the top of each chapter's Part 2."""
VAL = 'Valerie Lindqvist, VP of Strategy, Ampere Charging'
CAM = 'Camille Hartley, Director of Emergency Services, Cascade Valley'
Q = {
 "chapter2-choosing-the-right-visual.html": dict(week="Week 2",
  ev=("Welcome to Ampere! Quick one to start. Our board deck says the average country sold about 350,000 EVs last year, so we've been planning every new market around that number. Can you check it? I want to know what a typical market actually looks like before we pick our next three.",
      "How big to plan each new market, and which few countries deserve a closer look.",
      "what Valerie means by \"typical.\" The average market and the typical market are not always the same thing."),
  er=("Welcome! Good news, I think. The quarterly report says our average wait is 39 minutes. Our target is under 45, so leadership is happy. Before I tell them we're fine, can you check? I want to know what waiting here is actually like for patients.",
      "Whether Camille tells leadership \"we're fine,\" or asks for changes.",
      "what patients actually live through, not just the middle number. Ask her what \"too long\" means.")),
 "chapter3-building-dashboards-that-tell-a-story.html": dict(week="Week 3",
  ev=("Our CEO wants a five-minute update on Friday: where does the EV market stand right now, and what should we be watching? One page. She'll read the title and the top left, so make those count.",
      "What the CEO walks away believing about the market, and where Ampere pays attention next.",
      "what the CEO will ask first. Whatever that is goes in the top left."),
  er=("I get five minutes at Thursday's board meeting. They always ask, \"How is the ER doing?\" I need one page I can stand behind. Heads up: one board member is convinced the new parking garage is what's hurting our satisfaction scores.",
      "What the board believes about the ER, and whether they go after the right problem.",
      "when things changed. A good dashboard lets the board see the timing for themselves.")),
 "chapter5-seeing-change-over-time.html": dict(week="Week 5",
  ev=("Our CEO read a headline that says the EV boom is over, and now she wants to pause expansion. Is the market really slowing down? If it is, is it everywhere, or just in a few places?",
      "Pause, slow down, or keep expanding, and where.",
      "the difference between \"growing more slowly\" and \"shrinking.\" They're not the same thing, and headlines mix them up all the time."),
  er=("Two things. First, the ER feels busier every year. Is it really, or is that just winter talking? Second, we started a fast-track lane for minor cases in July 2025. I need to know if it actually cut waits before I ask for money to keep it.",
      "Whether to plan for more staff, and whether to keep paying for the fast track.",
      "what Camille compares against. Busier than when? Faster than what? Chapter 5's confidence intervals were made for her second question.")),
 "chapter6-showing-how-parts-make-up-the-whole.html": dict(week="Week 7",
  ev=("We have the budget to open one new region next year. Everyone keeps saying go where the market is biggest. I'm not so sure. Where is the growth actually coming from, and where is it heading?",
      "Which region gets next year's expansion budget.",
      "whether Valerie cares more about size or about growth. They point to different answers. Your data has countries, not regions, so you'll group them yourself, and say how you did it."),
  er=("I can hire one specialist next year, and every department head says it should be theirs. Which department's demand is really growing? And is that growth doing anything to our waits?",
      "Which department gets the new specialist.",
      "counts vs. shares. A department can gain visits just because the whole ER got busier. Ask Camille which one she'd call \"really growing.\"")),
}
def box(fn):
    d = Q[fn]
    def card(track, who, t):
        msg, dec, hint = t
        return (f'<div class="bq-card"><p class="bq-who"><b>{track} track</b><span>{who}</span></p>'
                f'<p class="bq-msg">{msg}</p>'
                f'<p><strong>The decision:</strong> {dec}</p>'
                f'<p><strong>Listen for:</strong> {hint}</p></div>')
    return ('<div class="bq" id="business-question"><p class="bq-label">This week\'s business question &middot; ' + d["week"] + '</p>'
            '<div class="bq-tracks">' + card('EV', VAL, d['ev']) + card('ER', CAM, d['er']) + '</div>'
            '<p class="bq-foot">This is how the request shows up in your <a href="clients.html">AI Client</a> workspace. '
            'It\'s where you start, not everything you need. Interview your client to find out the rest.</p></div>\n')
