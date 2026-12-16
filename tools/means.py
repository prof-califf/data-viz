"""Plain-language "What this means" notes, added under formula and table-calc steps.
Keyed by (file, start of part title, step index)."""
MEANS = {
 ("chapter1-thinking-like-an-analyst.html","Part 5",0):
  "Add up every pair returned, then divide by every pair sold. The answer is the share of pairs that came back, so 0.08 means 8 out of 100. Tableau does this for each mark in your chart, so each shoe line gets its own rate.",
 ("chapter2-choosing-the-right-visual.html","Part A, step 2",1):
  "Your Sales column is text like \"$1,240\", so Tableau can't add it up. Read it from the inside out: the inner REPLACE swaps every \"$\" for nothing, the outer REPLACE does the same for every comma, and FLOAT turns what's left, \"1240\", into a real number.",
 ("chapter2-choosing-the-right-visual.html","Part A, step 2",2):
  "Month is stored as text like \"2025-03\". DATEPARSE tells Tableau the pattern of that text: four digits for the year (yyyy), a dash, then two for the month (MM). Now Tableau treats it as a real date and can put the months in order on a time axis.",
 ("chapter2-choosing-the-right-visual.html","Part A, step 3",1):
  "A rule, row by row: if the wait is 300 minutes or more (impossible for a coffee shop), leave it blank (NULL). Otherwise keep the wait as it is. Blanks are skipped in averages, so one bad entry can't drag your numbers. Every IF needs an END.",
 ("chapter2-choosing-the-right-visual.html","Part B",3):
  "A quick table calculation does math on the numbers already in your chart. Percent of Total divides each segment's sales by the total of all segments, so the pieces add to 100%.",
 ("chapter3-building-dashboards-that-tell-a-story.html","Part 2",0):
  "YEAR([Order Date]) pulls the year out of each date, and MAX finds the biggest one. The curly braces with FIXED say: work this out once for the whole data set, not separately for each bar. So every row knows which year is \"this year,\" and next version's data will still work.",
 ("chapter3-building-dashboards-that-tell-a-story.html","Part 2",1):
  "Each one is a rule for every order: if the order is from this year (or last year), use its sales or profit. Otherwise leave it blank. You end up with columns that only hold one year's numbers, so you can put this year and last year side by side.",
 ("chapter3-building-dashboards-that-tell-a-story.html","Part 2",2):
  "Sales Growth divides this year by last year and takes away 1, so 1.21 becomes 0.21, or +21%. Profit ratio is profit per dollar of sales. Profit Ratio Change subtracts last year's ratio from this year's and multiplies by 100, so the answer is in percentage points (-0.6 pts), not percent.",
 ("chapter3-building-dashboards-that-tell-a-story.html","Part 2",3):
  "COUNTD means count distinct: count each different customer once, however many orders they placed. The first formula counts this year's customers. The second divides this year's count by last year's and takes away 1, the same growth math as sales.",
 ("chapter3-building-dashboards-that-tell-a-story.html","Part 3",1):
  "These number formats only change how the number looks, not the number. In +0%;-0%, the part before the semicolon is for positive numbers and the part after is for negatives, so you always see a + or - sign. Text in quotes, like \"pts\", is printed as is.",
 ("chapter3-building-dashboards-that-tell-a-story.html","Stretch",0):
  "A rule that sorts every order into one of three groups by its discount: none, 20% or less, or more than 20%. ELSEIF adds a second test if the first one fails. Groups like this let you compare profit across discount levels.",
 ("chapter5-seeing-change-over-time.html","Part 3",1):
  "Year over Year Growth compares each month with the same month one year earlier, so January is compared to last January, not to December. That takes the seasons out. Specific Dimensions tells Tableau to step through years, not through months.",
 ("chapter5-seeing-change-over-time.html","Part 4",0):
  "A moving average replaces each month with the average of it and the months just before it (by default, the two before). Single odd months matter less, so the trend underneath is easier to see.",
 ("chapter5-seeing-change-over-time.html","Part 5",1):
  "LOOKUP(SUM([Sales]), FIRST()) grabs the sales from the first month in the chart. Dividing each month by that first month and multiplying by 100 makes every line start at 100. A category at 130 has grown 30% since the start, whatever its size, so big and small categories are compared fairly.",
 ("chapter6-showing-how-parts-make-up-the-whole.html","Part 2",1):
  "Percent of Total divides each piece by the total of all the pieces in the chart, so the shares add to 100%.",
 ("chapter6-showing-how-parts-make-up-the-whole.html","Part 3",1):
  "Compute Using tells Tableau what \"total\" means. Computing by Segment means: within each region's bar, divide each segment by that region's total. So every bar adds to 100%, and you compare the mix, not the size.",
 ("chapter6-showing-how-parts-make-up-the-whole.html","Part 5",1):
  "A running total adds each bar to everything before it, so each bar shows where the total stands after that step.",
 ("chapter6-showing-how-parts-make-up-the-whole.html","Part 5",3):
  "The minus sign flips each profit. Used as Size on a Gantt bar, it draws each bar downward from the running total by that step's profit, which is what makes the bars float.",
 ("chapter7-cut-the-noise-then-direct-attention.html","Part 3",0):
  "A rule for each mark: if its total profit is below zero, label it \"Losing money\". Otherwise, \"Making money\". Put it on Color, and you get exactly two colors, with a meaning you chose.",
}
READING = """<div class="callout"><strong>How to read a formula</strong>
<p>You'll write your first calculated field today. Five things to know:</p>
<ul>
<li><code>[Square brackets]</code> hold a field name, spelled exactly as it is in the Data pane.</li>
<li><code>SUM( )</code> adds up all the rows in each mark (each bar or dot). <code>COUNTD( )</code> counts how many <em>different</em> values there are.</li>
<li><code>"Quotes"</code> mean text. Numbers have no quotes.</li>
<li><code>IF ... THEN ... ELSE ... END</code> is a rule: if this is true, use that, otherwise use the other. Every IF needs an END.</li>
<li>Tableau runs the formula separately for each mark in your chart, so one formula gives each region, month, or product its own answer.</li>
</ul>
<p>Every formula in this book has a "What this means" note under it. Read it before you move on.</p></div>"""
