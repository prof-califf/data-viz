"""Tutorial content for every chapter, rendered into the chapter pages by tools/apply_tutorials.py.

Each tutorial follows the same shape as Chris's older Tableau tutorials: what you need, what you'll be
able to do, then numbered steps in parts, with a "You should see" check after key steps.
A step string may end with " SEE: ..." to add a check line.
"""

TUTORIALS = {}

TUTORIALS["chapter1-thinking-like-an-analyst.html"] = dict(
    title="Tutorial: your first look at data in Tableau (Fernway Running)",
    when="Part 1 of this week's assignment &middot; In class, Monday Jan 11, after the lecture &middot; about 25 minutes",
    situation="""Today two analysts from Brooks Running visit class, so your first time in Tableau is about running
shoes too. Fernway Running Co. sells three lines of shoes. Its VP of sales has budget to push one line harder next
season. Her question: <strong>"Which shoe line should we bet on, and where?"</strong> Work with the person next to you.""",
    need=["Tableau (on the lab computers, or your own laptop: see <a href=\"hoa-1.html#hoa1-setup\">HoA 1, Part 1</a>)",
          "Data: <a href=\"data/fernway-running.csv\">fernway-running.csv</a> (fictional; not Brooks data). Every column is explained in the <a href=\"data.html#fernway\">Data Dictionary</a>."],
    able=["Connect Tableau to a file", "Tell dimensions from measures", "Build and sort a bar chart, and a line chart over time",
          "Use a filter", "Write a simple calculated field"],
    extra="""<table class="sumtable">
<tr><th>Shoe line</th><th>What it is</th></tr>
<tr><td><strong>Road</strong></td><td>Everyday running shoes for pavement. The most common kind.</td></tr>
<tr><td><strong>Trail</strong></td><td>Grippy, protective shoes for dirt and mountain trails.</td></tr>
<tr><td><strong>Racing</strong></td><td>Lightweight, snug shoes for races and fast workouts, often with a carbon plate in the sole. The most expensive.</td></tr>
</table>
<p>Channels: <em>Running stores</em> are independent shops that carry Fernway; <em>Online</em> is Fernway's website; <em>Fernway stores</em> are the brand's own stores.</p>""",
    parts=[
        ("Part 1: Connect and meet the data", [
            "Download fernway-running.csv. Open Tableau. On the start page, under <em>To a File</em>, click <em>Text file</em> and choose the file. SEE: the Data Source page, with a grid of rows at the bottom.",
            "Read the first few rows. Each row is one shoe model, in one region, through one channel, in one month.",
            "Click <em>Sheet 1</em> at the bottom. SEE: the Data pane on the left, listing the fields. Tableau turns column names like <em>shoe_line</em> into friendlier ones like <em>Shoe Line</em>.",
            "Notice the two groups of fields. <strong>Dimensions</strong> (like Region and Shoe Line) are categories you slice the data by. <strong>Measures</strong> (like Sales and Pairs Sold) are the numbers you measure.",
        ]),
        ("Part 2: What sells the most?", [
            "Drag <em>Sales</em> to the Columns shelf. SEE: one long bar, total sales for the year.",
            "Drag <em>Shoe Line</em> to the Rows shelf. SEE: three bars, one per line.",
            "Click the <em>Sort Descending</em> button in the toolbar. SEE: Road on top.",
            "Hover over a bar. SEE: a tooltip with the exact sales number.",
            "Right-click the <em>Sheet 1</em> tab, choose <em>Rename</em>, and call it <strong>Sales by Line</strong>.",
            "Easy answer: Road. But is the biggest line the best bet for next season? Keep going.",
        ]),
        ("Part 3: What's growing?", [
            "Click the <em>New Worksheet</em> icon <img class=\"ui-icon\" src=\"img/tableau-new-worksheet.png\" alt=\"New Worksheet icon: a small bar chart with a plus sign\"> (next to the sheet tabs).",
            "Drag <em>Month</em> to Columns. Right-click it and choose the second <em>Month</em> in the list (the one that shows a month and year, like May 2026). SEE: the pill turns green.",
            "Drag <em>Sales</em> to Rows and <em>Shoe Line</em> to Color on the Marks card. SEE: three lines, one per shoe line.",
            "Which line is climbing? Which is flat? Rename the sheet <strong>Sales over Time</strong>.",
        ]),
        ("Part 4: Where?", [
            "New worksheet. Drag <em>Region</em> to Rows and <em>Sales</em> to Columns. Sort descending.",
            "Drag <em>Shoe Line</em> to the Filters shelf. Uncheck everything except the line you're most interested in from Part 3, and click OK.",
            "Right-click the Shoe Line filter and choose <em>Show Filter</em>. SEE: a filter box on the right. Try switching lines.",
            "Rename the sheet <strong>Line by Region</strong>.",
        ]),
        ("Part 5: Is anything odd? (if you have time)", [
            "From the <em>Analysis</em> menu, choose <em>Create Calculated Field</em>. Name it <strong>Return Rate</strong> and type: <code>SUM([Pairs Returned]) / SUM([Pairs Sold])</code>. Click OK. SEE: Return Rate in the Data pane.",
            "Right-click Return Rate in the Data pane, choose <em>Default Properties</em>, <em>Number Format</em>, then <em>Percentage</em> with 1 decimal.",
            "New worksheet. Drag <em>Shoe Line</em> to Rows, <em>Channel</em> to Columns, and <em>Return Rate</em> to Text. SEE: a small table of return rates. One cell is much higher than the rest.",
            "Drag <em>Return Rate</em> to Color too, so the odd cell stands out. Rename the sheet <strong>Returns</strong>.",
        ]),
    ],
    turnin="""<p>A screenshot of the one chart that best supports your answer, plus three sentences:</p>
<ul>
<li><strong>B.</strong> Your Big Idea for the VP: which line, where, and why it matters.</li>
<li><strong>C.</strong> What you compared to get there, and one thing that makes you less sure.</li>
<li><strong>E.</strong> What you'd ask her to do.</li>
</ul>
<p>Notice what happened: the first chart gave you an easy answer. Thinking like an analyst means asking the next
question. Keep your answer in mind when our guests talk.</p>""",
)

TUTORIALS["chapter2-choosing-the-right-visual.html"] = dict(
    title="Tutorial: clean the data, then six questions, six charts",
    when="Part 1 of this week's assignment &middot; In class, Wednesday Jan 13 &middot; about 50 minutes, finish on your own",
    situation="""Two short tutorials. First, clean a small messy file using the five-step check from section 6. Then
answer six quick questions from Superstore's new regional manager, Dana, each with the chart type that fits it
best.""",
    need=["Tableau",
          "Data: <a href=\"data/practice-messy-coffee.csv\">practice-messy-coffee.csv</a> (for Part A) and Sample - Superstore, which comes with Tableau (for Part B). See the <a href=\"data.html#superstore\">Data Dictionary</a> for what Superstore's fields mean."],
    able=["Run the five-step data check and keep a cleaning log",
          "Fix text numbers, impossible values, spellings, test rows, and duplicates",
          "Build a bar, line, 100% stacked bar, histogram, scatterplot, and big-number chart",
          "Compare a mean and a median"],
    extra="",
    parts=[
        ("Part A, step 1: Connect and find out what one row is", [
            "Open Tableau. On the start page, under <em>To a File</em>, click <em>Text file</em> and choose practice-messy-coffee.csv.",
            "On the Data Source page, read the grid at the bottom. Each row is one store in one month.",
            "Do the math: 3 stores &times; 8 months = 24 rows expected. SEE: Tableau shows 28 rows just above the grid. Four rows are extra. Write that down.",
        ]),
        ("Part A, step 2: Check the types", [
            "Look at the small icon above each column: <strong>#</strong> number, <strong>Abc</strong> text, a calendar for dates. SEE: <em>sales</em> shows Abc, because of the \"$\" and commas.",
            "Click <em>Sheet 1</em>. From the <em>Analysis</em> menu, choose <em>Create Calculated Field</em>. Name it <strong>Sales ($)</strong> and type: <code>FLOAT(REPLACE(REPLACE([Sales], \"$\", \"\"), \",\", \"\"))</code>. SEE: Sales ($) in the Data pane with a # icon.",
            "Make another calculated field called <strong>Month (date)</strong>: <code>DATEPARSE(\"yyyy-MM\", [Month])</code>. SEE: a calendar icon next to it.",
        ]),
        ("Part A, step 3: Check the ranges", [
            "In the Data pane, click <em>Wait Minutes</em>. Open <em>Show Me</em> (top right) and click the histogram. SEE: most bars between about 8 and 16, and a lonely bar way out at 999.",
            "No coffee shop has a 16-hour wait. Blank out just the bad values, keeping the rows' sales. Create a calculated field called <strong>Wait (clean)</strong>: <code>IF [Wait Minutes] &gt;= 300 THEN NULL ELSE [Wait Minutes] END</code>. Make the histogram again with it. SEE: the 999 bar is gone.",
        ]),
        ("Part A, step 4: Check the categories", [
            "New sheet. Drag <em>Store</em> to Rows. SEE: five names: College Way, Market Square, Pier St., Pier Street, and TEST.",
            "In the Data pane, right-click <em>Store</em>, choose <em>Create</em>, then <em>Group</em>. Ctrl-click (Cmd-click on a Mac) <em>Pier St.</em> and <em>Pier Street</em>, click <em>Group</em>, and name it <strong>Pier Street</strong>. Use <strong>Store (group)</strong> from now on.",
            "Drag Store (group) to Filters and uncheck <em>TEST</em>. Right-click the filter, choose <em>Apply to Worksheets</em>, then <em>All Using This Data Source</em>.",
            "Drag <em>Month (date)</em> to Rows next to the store, right-click it, and choose the second <em>Month</em>. Drag the count field at the bottom of the Data pane (<em>practice-messy-coffee.csv (Count)</em>) to Text. SEE: every row shows 1, except two that show 2: Market Square in March and May.",
            "Tableau Desktop can't delete one row, so fix it at the source. Open the CSV in Notepad (Windows) or TextEdit (Mac), delete one copy of each repeated line, and save. In Tableau, choose the <em>Data</em> menu, then <em>Refresh</em>. SEE: the 2s are now 1s, and there are 24 store-months.",
        ]),
        ("Part A, step 5: Decide and log", [
            "Make a bar chart: Store (group) on Rows, Sales ($) on Columns. SEE: a small note at the bottom right of the view, like \"2 nulls.\" Two months have no sales recorded. Flag them; don't guess.",
            "Write your cleaning log: for sales as text, the 999 waits, the two spellings, the TEST store, the duplicates, and the blanks, say what you did (fix, exclude, or flag) and why.",
        ]),
        ("Part B: Six questions, six charts (Sample - Superstore)", [
            "Connect to <em>Sample - Superstore</em> (start page, under Saved Data Sources). Make each chart on its own sheet and name the sheet for its question.",
            "<strong>\"Which sub-categories sell the most?\"</strong> (ranking): <em>Sub-Category</em> to Rows, <em>Sales</em> to Columns, sort descending.",
            "<strong>\"How have sales changed over time?\"</strong> (change): <em>Order Date</em> to Columns, right-click, choose the second <em>Month</em>. <em>Sales</em> to Rows.",
            "<strong>\"What share of sales comes from each customer segment?\"</strong> (parts of a whole): <em>Sales</em> to Columns, <em>Segment</em> to Color. Drag <em>Sales</em> onto Label, right-click it, Quick Table Calculation, <em>Percent of Total</em>. SEE: one bar split into three labeled shares.",
            "<strong>\"How big is a typical order?\"</strong> (distribution): click <em>Sales</em>, Show Me, histogram. Then on a new sheet drag <em>Sales</em> to Text, right-click, <em>Measure</em>, <em>Average</em>; do it again with <em>Median</em>. SEE: the average is much bigger than the median. A few huge orders pull it up.",
            "<strong>\"Do customers who buy more also bring more profit?\"</strong> (relationship): <em>Sales</em> to Columns, <em>Profit</em> to Rows, <em>Customer Name</em> to Detail. SEE: a cloud of dots, one per customer.",
            "<strong>\"What were total sales?\"</strong> (one number): <em>Sales</em> to Text. Click Text on the Marks card and make the font large. Give it a title that says what the number is.",
        ]),
    ],
    turnin="""<p>Your cleaning log from Part A. Then pick the one Part B chart Dana should see first, fix it up using
section 7 (title, axis labels with units, readable numbers), and submit a screenshot with two sentences:</p>
<ul>
<li><strong>B.</strong> Your Big Idea for Dana, in one sentence.</li>
<li><strong>D.</strong> Why that chart type fits her question better than the others you made.</li>
</ul>""",
)

TUTORIALS["chapter3-building-dashboards-that-tell-a-story.html"] = dict(
    title="Tutorial: build the dashboard on the front of this book",
    when="Part 1 of this week's assignment &middot; In class, Wednesday Jan 20 &middot; about 55 minutes",
    situation="""Superstore's VP of Sales has to lock next quarter's budget on Friday. She asks:
<strong>"Where are we growing, where are we slipping, and what should I do about it? One screen."</strong>
You'll build the dashboard from the <a href="index.html">home page of this book</a>, with real numbers:
three tiles, a trend, a comparison, and the ask. Every piece matches one ingredient of the
<a href="recipe.html">recipe</a>.""",
    need=["Tableau", "Data: Sample - Superstore (comes with Tableau)", "A sheet of paper or sticky notes"],
    able=["Storyboard a dashboard with the recipe, A to E",
          "Write calculated fields that compare this year to last year",
          "Build big-number tiles that show the change, not only the total",
          "Use color to point at the one region that matters",
          "Assemble a dashboard with a takeaway title and an ask"],
    extra="""<div class="callout"><strong>Check your version</strong>
<p>This tutorial uses the Superstore that comes with current Tableau (2025 and later): orders from 2023
to 2026, and a <em>Customer Name</em> field but no Customer ID. Older versions shift the years and some
numbers a little. The formulas always use the latest year in your data, so they work either way. The
numbers in "You should see" are rounded.</p></div>""",
    parts=[
        ("Part 1: Storyboard with the recipe (5 minutes, no Tableau)", [
            "On paper, write five lines: <strong>A</strong> who it's for (the VP of Sales), <strong>B</strong> leave blank for your Big Idea, <strong>C</strong> what you'll compare to (last year, other regions), <strong>D</strong> which region you'll color (blank for now), <strong>E</strong> leave blank for the ask.",
            "Sketch the layout from the home page: a title on top, three tiles in a row, a trend chart on the left, a bar chart on the right, and the ask in a box.",
        ]),
        ("Part 2: Calculated fields for this year vs. last year (10 minutes)", [
            "Connect to <em>Sample - Superstore</em>. Choose <em>Analysis</em>, <em>Create Calculated Field</em>. Name it <strong>Latest Year</strong> and type <code>{ FIXED : MAX(YEAR([Order Date])) }</code>. Click OK. SEE: a new field in the Data pane. This finds the last year in your data, whatever it is.",
            "Make four more the same way:<br><strong>This Year Sales</strong>: <code>IF YEAR([Order Date]) = [Latest Year] THEN [Sales] END</code><br><strong>Last Year Sales</strong>: <code>IF YEAR([Order Date]) = [Latest Year] - 1 THEN [Sales] END</code><br><strong>This Year Profit</strong>: <code>IF YEAR([Order Date]) = [Latest Year] THEN [Profit] END</code><br><strong>Last Year Profit</strong>: <code>IF YEAR([Order Date]) = [Latest Year] - 1 THEN [Profit] END</code>",
            "Now the comparisons:<br><strong>Sales Growth</strong>: <code>SUM([This Year Sales]) / SUM([Last Year Sales]) - 1</code><br><strong>This Year Profit Ratio</strong>: <code>SUM([This Year Profit]) / SUM([This Year Sales])</code><br><strong>Profit Ratio Change</strong>: <code>(SUM([This Year Profit]) / SUM([This Year Sales]) - SUM([Last Year Profit]) / SUM([Last Year Sales])) * 100</code>",
            "And customers:<br><strong>This Year Customers</strong>: <code>COUNTD(IF YEAR([Order Date]) = [Latest Year] THEN [Customer Name] END)</code><br><strong>Customer Growth</strong>: <code>COUNTD(IF YEAR([Order Date]) = [Latest Year] THEN [Customer Name] END) / COUNTD(IF YEAR([Order Date]) = [Latest Year] - 1 THEN [Customer Name] END) - 1</code>",
            "Typo check: if a field shows a red error at the bottom of the box, compare it letter by letter with the formula above. Brackets and capital letters matter.",
        ]),
        ("Part 3: Three tiles (10 minutes)", [
            "New sheet. Drag <em>This Year Sales</em> to <em>Text</em> on the Marks card. Then drag <em>Sales Growth</em> to <em>Text</em> too. SEE: two numbers, about $746K and 0.21.",
            "Right-click <em>Sales Growth</em> in the Data pane, <em>Default Properties</em>, <em>Number Format</em>, <em>Custom</em>, and type <code>+0%;-0%</code>. Do the same for <em>Customer Growth</em>. For <em>Profit Ratio Change</em>, type <code>+0.0 \"pts\";-0.0 \"pts\"</code>. For <em>This Year Profit Ratio</em>, choose <em>Percentage</em>, 1 decimal. SEE: the tile now reads about $746K and +21%.",
            "Click <em>Text</em> on the Marks card, then the <em>...</em> button. Put a small gray line on top, \"Revenue vs. last year.\" Make the dollar amount big (about 24 pt) and the +21% bold and teal. Rename the sheet <strong>Tile Sales</strong>.",
            "Right-click the sheet tab, <em>Duplicate</em>. Swap the two fields for <em>This Year Profit Ratio</em> and <em>Profit Ratio Change</em>, change the top line to \"Profit ratio vs. last year,\" and make the change <strong>pink</strong>, because it went down. Rename it <strong>Tile Profit</strong>. SEE: about 12.9% and -0.6 pts.",
            "Duplicate again for <em>This Year Customers</em> and <em>Customer Growth</em>, \"Customers vs. last year,\" in teal. Rename it <strong>Tile Customers</strong>. SEE: about 700 and +8%.",
        ]),
        ("Part 4: The trend, with one region in color (10 minutes)", [
            "New sheet. Drag <em>Order Date</em> to Columns (it shows as YEAR). Drag <em>Profit Ratio</em> to Rows. Drag <em>Region</em> to <em>Color</em>. SEE: four lines, one per region. If your data has no <em>Profit Ratio</em> field, create it: <code>SUM([Profit]) / SUM([Sales])</code>.",
            "Look at the last year. SEE: Central drops from about 13.5% to about 5%. South dips too, but its sales grew a lot (you'll see that next). Central is your story.",
            "Click <em>Color</em>, <em>Edit Colors</em>. Make Central pink, West teal, and East and South light gray. Click a region on the left, then a color on the right. To match the book exactly, double-click a color square and type the hex code: pink <code>#FF3D8A</code>, teal <code>#2FD3B5</code>.",
            "Click <em>Label</em> on the Marks card, check <em>Show mark labels</em>, and choose <em>Line Ends</em>. Double-click the title and write what it shows, like \"Central's margin fell to 5% last year.\" Rename the sheet <strong>Trend</strong>.",
        ]),
        ("Part 5: Growth by region (5 minutes)", [
            "New sheet. <em>Region</em> to Rows, <em>Sales Growth</em> to Columns. Click the sort-descending button in the toolbar. SEE: West near +37%, South near +31%, East near +19%, and Central about -1%: no growth at all.",
            "Drag <em>Region</em> to <em>Color</em>. SEE: Tableau reuses the colors you picked in Part 4, so Central is pink and West is teal on both charts.",
            "Turn on mark labels. Title it \"Growth by region.\" Rename the sheet <strong>Growth</strong>.",
        ]),
        ("Part 6: The dashboard (10 minutes)", [
            "Click the <em>New Dashboard</em> icon at the bottom. Under <em>Size</em>, choose <em>Automatic</em>.",
            "Drag a <em>Horizontal</em> container to the top, then drop <strong>Tile Sales</strong>, <strong>Tile Profit</strong>, and <strong>Tile Customers</strong> into it, side by side. Drop <strong>Trend</strong> below on the left and <strong>Growth</strong> on the right. Remove the legends (click, then the X).",
            "Check <em>Show dashboard title</em>. Double-click it and write your Big Idea as a sentence, like \"West is growing. Central is slipping.\" That's <strong>B</strong>.",
            "Drag a <em>Text</em> object above the tiles and write who it's for: \"For: VP of Sales.\" That's <strong>A</strong>.",
            "Drag another <em>Text</em> object next to the Growth chart. Write \"The ask\" and one or two actions, like \"Move Q1 growth budget to West. Find out why Central's margin fell.\" With the object selected, open the <em>Layout</em> pane and set <em>Background</em> to teal. That's <strong>E</strong>.",
        ]),
        ("Part 7: Read it like the VP (5 minutes)", [
            "Put your dashboard next to the <a href=\"index.html\">home page</a>. Find A to E on yours, the same way the pink markers show them on the book's. Anything missing? Fix it.",
            "Read only the title, the chart titles, and the ask. Do they tell the whole story without the charts? If not, rewrite them until they do.",
        ]),
        ("Stretch, if you finish early: the why", [
            "Create <strong>Discount Band</strong>: <code>IF [Discount] = 0 THEN \"No discount\" ELSEIF [Discount] <= 0.2 THEN \"Up to 20%\" ELSE \"Over 20%\" END</code>.",
            "New sheet. <em>Discount Band</em> to Rows, <em>This Year Profit</em> to Columns. Drag <em>Region</em> to Filters and keep only Central. SEE: Central's orders discounted over 20% lost about $19.6K last year. That's the why, and it sharpens your ask: \"Cap Central's discounts at 20%.\"",
        ]),
    ],
    turnin="""<p>A screenshot of your dashboard, plus five lines, one per ingredient:</p>
<ul>
<li><strong>A to E:</strong> who it's for, your Big Idea, your comparison, the one thing you colored and why, and your ask.</li>
</ul>""",
)

TUTORIALS["chapter4-designing-interactive-dashboards.html"] = dict(
    title="Tutorial: build an interactive dashboard",
    when="Part 1 of this week's assignment &middot; On your own before Wednesday &middot; about 45 minutes. Your team will need these skills for the case.",
    situation="""Superstore's regional managers each want to explore their own part of the business. You'll build one
dashboard they can all use: a map, a trend, and a breakdown, with a filter, click actions, and tooltips that talk.""",
    need=["Tableau", "Data: Sample - Superstore"],
    able=["Add a filter that changes every chart", "Create a filter action and a highlight action",
          "Rewrite a tooltip as a sentence", "Make a title that changes with the filter", "Test a dashboard as a first-time user"],
    extra="",
    parts=[
        ("Part 1: Three sheets", [
            "<strong>Profit Map:</strong> double-click <em>State/Province</em> (called <em>State</em> in some versions). SEE: a map. Drag <em>Profit</em> to Color. Click Color, Edit Colors, and pick a diverging palette so losses and profits look different. Rename the sheet <strong>Profit Map</strong>.",
            "<strong>Sales over Time:</strong> new sheet. <em>Order Date</em> to Columns (second <em>Month</em>), <em>Sales</em> to Rows. Rename it <strong>Sales over Time</strong>.",
            "<strong>Sub-Category Profit:</strong> new sheet. <em>Sub-Category</em> to Rows, <em>Profit</em> to Columns, sort descending, <em>Profit</em> to Color. Rename it <strong>Sub-Category Profit</strong>.",
        ]),
        ("Part 2: The dashboard", [
            "New dashboard. Drag Profit Map to the top, and the other two side by side below it.",
            "Check <em>Show dashboard title</em> and title it \"Where Superstore makes and loses money.\"",
        ]),
        ("Part 3: A filter for everything", [
            "Click the map on the dashboard, then its small arrow, <em>Filters</em>, <em>Region</em>. SEE: a Region filter card.",
            "Click the filter card's arrow and choose <em>Single Value (dropdown)</em>. Then its arrow again, <em>Apply to Worksheets</em>, <em>All Using This Data Source</em>.",
            "Click the filter's arrow, <em>Edit Title</em>, and type \"Pick a region.\" Try each region. SEE: all three charts change.",
        ]),
        ("Part 4: Click a state to filter (a filter action)", [
            "From the <em>Dashboard</em> menu, choose <em>Actions</em>, then <em>Add Action</em>, then <em>Filter</em>.",
            "Name it \"State selection.\" Under <em>Source Sheets</em>, check only Profit Map. Under <em>Run action on</em>, choose <em>Select</em>. Under <em>Target Sheets</em>, check the other two. Click OK, then OK.",
            "Click a state on the map. SEE: the trend and the sub-categories change to that state. Click it again to clear.",
        ]),
        ("Part 5: Hover to highlight (a highlight action)", [
            "<em>Dashboard</em>, <em>Actions</em>, <em>Add Action</em>, <em>Highlight</em>. Source: Sub-Category Profit. Run action on: <em>Hover</em>. Click OK, then OK.",
            "Hover over a sub-category. SEE: matching marks light up elsewhere, and everything else fades.",
        ]),
        ("Part 6: A tooltip that talks", [
            "Go to the Sub-Category Profit sheet. On the Marks card, click <em>Tooltip</em>. Delete what's there.",
            "Type a sentence, using <em>Insert</em> to add fields: \"&lt;Sub-Category&gt; made &lt;SUM(Profit)&gt; in profit on &lt;SUM(Sales)&gt; in sales.\" Click OK. SEE: hovering shows a sentence, not a database readout.",
        ]),
        ("Part 7: A title that keeps up, and instructions", [
            "Go to Sales over Time. Double-click its title, type \"Sales over time: \" and use <em>Insert</em> to add &lt;Region&gt;. SEE: the title changes when you change the region.",
            "Back on the dashboard, drag a <em>Text</em> object under the title: \"Pick a region. Click a state to focus on it. Hover over a sub-category for details.\"",
        ]),
        ("Part 8: Test it", [
            "Try every region in the dropdown. Does any view go empty or look confusing? Fix it or remove that option.",
            "Ask someone who hasn't seen it to use it while you stay quiet. Where do they get stuck?",
        ]),
    ],
    turnin="""<p>Nothing separate to turn in: this week's case is the assignment. Use these skills in your team's
Harbor Lane dashboard.</p>""",
)

TUTORIALS["chapter5-seeing-change-over-time.html"] = dict(
    title="Tutorial: should we worry about January?",
    when="Part 1 of this week's assignment &middot; In class, Monday Feb 1, after project pitches and the lecture &middot; about 40 minutes",
    situation="""Superstore's CFO looks at a monthly sales report and sees January fell hard from December. <strong>"Is
something wrong with the business?"</strong> You'll compare like with like, smooth out the wiggles, compare growth
fairly, and test whether the trend is real.""",
    need=["Tableau", "Data: Sample - Superstore"],
    able=["Build a time series", "Show one line per year", "Use year over year growth and moving averages",
          "Index series to 100", "Annotate an event", "Add a trend line and read its p-value", "Show an average with a 95% confidence interval"],
    extra="",
    parts=[
        ("Part 1: The scary chart", [
            "Connect to Sample - Superstore. <em>Order Date</em> to Columns, right-click it, choose the second <em>Month</em>. <em>Sales</em> to Rows. SEE: a jagged line with a big drop every January.",
            "Rename the sheet <strong>Monthly Sales</strong>.",
        ]),
        ("Part 2: One line per year", [
            "New sheet. Drag <em>Order Date</em> to Columns and choose the first <em>Month</em> (just the month name). SEE: January to December along the bottom.",
            "Drag <em>Order Date</em> again, this time to Color. SEE: it shows as YEAR(Order Date), one line per year.",
            "Drag <em>Sales</em> to Rows. Do the years have the same shape? Rename the sheet <strong>Years Compared</strong>.",
        ]),
        ("Part 3: Year over year growth", [
            "Duplicate the Years Compared sheet (right-click its tab, <em>Duplicate</em>).",
            "Right-click <em>SUM(Sales)</em> on Rows, <em>Quick Table Calculation</em>, <em>Year over Year Growth</em>. If the numbers look wrong, right-click it again, <em>Edit Table Calculation</em>, <em>Specific Dimensions</em>, and check only <em>Year of Order Date</em>. SEE: each month's growth vs. the same month last year.",
            "Is January usually up or down compared to the January before?",
        ]),
        ("Part 4: Smooth it", [
            "Duplicate Monthly Sales. Right-click <em>SUM(Sales)</em>, <em>Quick Table Calculation</em>, <em>Moving Average</em>. SEE: a smoother line.",
            "Right-click it, <em>Edit Table Calculation</em>, and set it to average the 3 previous values. What's the long-run direction?",
        ]),
        ("Part 5: Index the categories", [
            "New sheet. <em>Order Date</em> to Columns (as YEAR), <em>Sales</em> to Rows, <em>Category</em> to Color. SEE: three lines of different sizes.",
            "<em>Analysis</em>, <em>Create Calculated Field</em>. Name it <strong>Index</strong>: <code>SUM([Sales]) / LOOKUP(SUM([Sales]), FIRST()) * 100</code>.",
            "Replace <em>Sales</em> on Rows with <em>Index</em>. Right-click it, <em>Compute Using</em>, <em>Order Date</em>. SEE: every line starts at 100. Which category grew fastest?",
            "Rename the sheet <strong>Indexed Growth</strong>.",
        ]),
        ("Part 6: Mark what happened", [
            "On Monthly Sales, right-click the highest point, <em>Annotate</em>, <em>Point</em>, and type a short note, like \"Holiday peak.\"",
        ]),
        ("Part 7: Is the trend real?", [
            "On Monthly Sales, open the Analytics pane and drag <em>Trend Line</em> onto the view, dropping it on <em>Linear</em>. SEE: a straight line through the data.",
            "Hover over the trend line. SEE: an equation, R-squared, and a p-value. Write one sentence on what the p-value tells you, and one on what it doesn't (section 6).",
        ]),
        ("Part 8: An average with its range", [
            "New sheet. <em>Category</em> to Rows. Drag <em>Sales</em> to Columns, right-click it, <em>Measure</em>, <em>Average</em>. SEE: average order line size per category.",
            "From the Analytics pane, drag <em>Average with 95% CI</em> onto the view and drop it on <em>Cell</em>. SEE: a shaded band around each average. Where do the bands overlap?",
        ]),
    ],
    turnin="""<p>A screenshot of your Years Compared chart, plus three sentences:</p>
<ul>
<li><strong>B.</strong> Your answer to the CFO, in one sentence.</li>
<li><strong>C.</strong> The comparison that supports it, with a number.</li>
<li><strong>C.</strong> What the trend line's p-value tells you, in plain words, and what it doesn't.</li>
</ul>""",
)

TUTORIALS["chapter6-showing-how-parts-make-up-the-whole.html"] = dict(
    title="Tutorial: where does the money come from?",
    when="Part 1 of this week's assignment &middot; In class, Wednesday Feb 17, after the rough-cut stories &middot; about 35 minutes, finish on your own",
    situation="""Superstore's new CEO asks: <strong>"Where does our money actually come from, and where are we losing
it?"</strong> You'll show the parts five ways and decide which one answers her best.""",
    need=["Tableau", "Data: Sample - Superstore"],
    able=["Build a treemap", "Show shares with Percent of Total", "Build a 100% stacked bar", "Make a map that uses a rate, not a count",
          "Build a waterfall chart (stretch)"],
    extra="",
    parts=[
        ("Part 1: Treemap", [
            "Connect to Sample - Superstore. Click <em>Sub-Category</em>, then Ctrl-click (Cmd on a Mac) <em>Sales</em> and <em>Profit</em>. Open Show Me and click the treemap.",
            "Make sure <em>SUM(Sales)</em> is on Size and <em>SUM(Profit)</em> is on Color (drag them there if not). Click Color, Edit Colors, and pick a diverging palette. SEE: big boxes for big sellers, with money-losers in a different color.",
            "Rename the sheet <strong>Treemap</strong>. Which big boxes are losing money?",
        ]),
        ("Part 2: Shares that add up", [
            "New sheet. <em>Category</em> to Rows, <em>Sales</em> to Columns, sort.",
            "Drag <em>Sales</em> onto Label. Right-click that label pill, <em>Quick Table Calculation</em>, <em>Percent of Total</em>. SEE: three shares that add to 100%.",
            "Rename the sheet <strong>Category Share</strong>.",
        ]),
        ("Part 3: The mix by region (100% stacked bar)", [
            "New sheet. <em>Region</em> to Rows, <em>Sales</em> to Columns, <em>Segment</em> to Color.",
            "Right-click <em>SUM(Sales)</em> on Columns, <em>Quick Table Calculation</em>, <em>Percent of Total</em>. Right-click it again, <em>Compute Using</em>, <em>Segment</em>. SEE: every bar is now 100%, split by segment.",
            "Drag <em>Sales</em> onto Label and repeat the Percent of Total steps so each piece is labeled. Does the mix differ by region? Rename the sheet <strong>Mix by Region</strong>.",
        ]),
        ("Part 4: A fair map", [
            "New sheet. Double-click <em>State/Province</em> (or <em>State</em>). Drag <em>Profit</em> to Color. SEE: big states look dramatic.",
            "Now drag <em>Profit Ratio</em> onto Color to replace Profit. SEE: the picture changes. A rate compares states fairly, whatever their size.",
            "Rename the sheet <strong>Profit Ratio Map</strong>.",
        ]),
        ("Part 5 (stretch): A waterfall", [
            "New sheet. <em>Sub-Category</em> to Columns, <em>Profit</em> to Rows. Sort by profit, descending.",
            "Right-click <em>SUM(Profit)</em>, <em>Quick Table Calculation</em>, <em>Running Total</em>.",
            "On the Marks card, open the dropdown that says Automatic and pick <em>Gantt Bar</em>.",
            "Create a calculated field called <strong>Negative Profit</strong>: <code>-[Profit]</code>. Drag it to Size. SEE: floating bars that step up and down.",
            "Drag <em>Profit</em> to Color, then from the <em>Analysis</em> menu choose <em>Totals</em>, <em>Show Row Grand Totals</em>. SEE: a waterfall from zero to total profit, with each sub-category's push up or pull down.",
        ]),
    ],
    turnin="""<p>A screenshot of the one chart you'd show the CEO, plus three sentences:</p>
<ul>
<li><strong>B.</strong> Where the money comes from (and where it leaks), in one sentence.</li>
<li><strong>C.</strong> One guardrail: what a raw total would have made you get wrong, or what doesn't add up.</li>
<li><strong>D.</strong> Why that chart type beats the others you made.</li>
</ul>""",
)

TUTORIALS["chapter7-cut-the-noise-then-direct-attention.html"] = dict(
    title="Tutorial: declutter, highlight, and find the outlier",
    when="Part 1 of this week's assignment &middot; On your own before Wednesday &middot; about 40 minutes. Your team will need these skills for the case.",
    situation="""You'll take a default Superstore chart and make it client-ready: cut the clutter, use color only for
the point, add a performance rule (a KPI), write a takeaway title, and find the months that don't fit.""",
    need=["Tableau", "Data: Sample - Superstore"],
    able=["Remove gridlines, borders, axes, and legends", "Use gray plus one color with a calculated field",
          "Set a KPI threshold and show it with color or shapes", "Write a takeaway title", "Find outliers with a standard deviation band"],
    extra="",
    parts=[
        ("Part 1: Start with the default", [
            "Connect to Sample - Superstore. <em>Sub-Category</em> to Rows, <em>Profit</em> to Columns, <em>Category</em> to Color. SEE: a busy chart with three colors and a legend.",
            "Duplicate the sheet so you can compare before and after later. Rename the copy <strong>Clean</strong>.",
        ]),
        ("Part 2: Cut the clutter", [
            "Sort descending. Drag <em>Category</em> off Color. SEE: one color.",
            "<em>Format</em> menu, <em>Lines</em>. Set Grid Lines to None. <em>Format</em> menu, <em>Borders</em>, and set Row Divider to None.",
            "Click <em>Show Mark Labels</em> in the toolbar. Right-click the Profit axis and uncheck <em>Show Header</em>.",
            "Right-click a label, <em>Format</em>, and set the number to Currency (Custom) with 0 decimals. SEE: a clean list of bars with round labels.",
        ]),
        ("Part 3: Gray, plus one color, with a rule", [
            "<em>Analysis</em>, <em>Create Calculated Field</em>. Name it <strong>Profit KPI</strong>: <code>IF SUM([Profit]) &lt; 0 THEN \"Losing money\" ELSE \"Making money\" END</code>.",
            "Drag Profit KPI to Color. Click Color, Edit Colors: gray for Making money, a strong color for Losing money. SEE: the money-losers jump out.",
            "Hide the legend (click it on the sheet's right side, then the X or <em>Hide Card</em>). The title will do its job.",
        ]),
        ("Part 4: A takeaway title", [
            "Double-click the title. Replace it with your point as a sentence, like \"Three sub-categories lose money; Tables loses the most.\"",
            "Add a second, smaller line: \"Profit by sub-category, all years.\" Make it gray.",
            "Flip between your original sheet and Clean. Which one shows the point in one second?",
        ]),
        ("Part 5: Find the outliers", [
            "New sheet. <em>Order Date</em> to Columns (second <em>Month</em>), <em>Profit</em> to Rows. Change the mark type to <em>Circle</em>.",
            "From the Analytics pane, drag <em>Distribution Band</em> onto the view and drop it on <em>Table</em>. Set the value to <em>Standard Deviation</em>, factors <strong>-2, 2</strong>, and click OK. SEE: a shaded band; most months sit inside it.",
            "Right-click any month outside the band, <em>Annotate</em>, <em>Mark</em>. For each one, decide: error, noise, or story? Write one line on each.",
        ]),
    ],
    turnin="""<p>Nothing separate to turn in: this week's case is the assignment. Use these skills on your team's
Cedar Ridge dashboard.</p>""",
)

TUTORIALS["chapter8-ai-and-the-data-storyteller.html"] = dict(
    title="Tutorial: fact-check the AI",
    when="Part 1 of this week's assignment &middot; In class, Monday Mar 1, after the pod meeting and lecture &middot; about 40 minutes",
    situation="""Superstore's VP of sales turned on an AI summary feature and forwarded you what it wrote. She's about to
send it to the leadership team. Before she does, check every claim against the data.""",
    need=["Tableau", "Data: Sample - Superstore"],
    able=["Turn a written claim into a chart that tests it", "Mark a claim true, false, or misleading with evidence",
          "Spot a correlation being sold as a cause", "Rewrite an AI summary as an honest Big Idea and ask"],
    extra="""<div class="callout"><p><em>"Superstore had a strong year across the board. (1) Technology leads all categories in
sales. (2) Furniture is our most profitable category, with Tables as a star performer thanks to strong sales. (3)
Heavy discounting is clearly driving profit by bringing in more volume. (4) The Central region is our biggest
profit center. Recommendation: increase discounts on Furniture to grow profit further."</em></p></div>""",
    parts=[
        ("Part 1: Claim 1, Technology leads in sales", [
            "Connect to Sample - Superstore. <em>Category</em> to Rows, <em>Sales</em> to Columns, sort. SEE: which category is on top?",
            "Rename the sheet <strong>Claim 1</strong>. Write: true, false, or misleading, and one sentence of evidence.",
        ]),
        ("Part 2: Claim 2, Furniture and Tables", [
            "Duplicate Claim 1. Swap <em>Sales</em> for <em>Profit</em>. SEE: is Furniture most profitable?",
            "New sheet. <em>Sub-Category</em> to Rows. Drag <em>Sales</em> to Columns, then drag <em>Profit</em> to Columns next to it. SEE: two bar charts side by side. Find Tables in both.",
            "Rename it <strong>Claim 2</strong>. Is \"star performer\" true, false, or misleading?",
        ]),
        ("Part 3: Claim 3, discounts drive profit", [
            "New sheet. Right-click <em>Discount</em> in the Data pane and choose <em>Convert to Dimension</em>. Drag it to Columns.",
            "Drag <em>Profit</em> to Rows. SEE: what happens to profit as discounts grow?",
            "Even if the pattern went the other way, could the chart prove that discounts <em>cause</em> profit? What would you need? (Hint: section 4.) Rename it <strong>Claim 3</strong>.",
        ]),
        ("Part 4: Claim 4, Central is the biggest profit center", [
            "New sheet. <em>Region</em> to Rows, <em>Profit</em> to Columns, sort. Rename it <strong>Claim 4</strong>.",
        ]),
        ("Part 5: Rewrite it", [
            "Look at your four verdicts. Then write the summary the VP should actually send: a Big Idea (B) and a recommendation (E) that the data supports.",
        ]),
    ],
    turnin="""<ul>
<li>For each claim: <strong>true, false, or misleading</strong>, with one sentence of evidence.</li>
<li>A screenshot of the one chart that most changes the story.</li>
<li>Your rewrite of the summary as <strong>B</strong> (one sentence) and <strong>E</strong> (what the VP should actually recommend).</li>
</ul>""",
)


def render(num, sid, t):
    import re
    out = [f'<h2 id="{sid}"><span class="num">{num}</span>{t["title"]}</h2>',
           f'<p class="eyebrow">{t["when"]}</p>',
           '<div class="tut-head">',
           f'<p><strong>The situation.</strong> {t["situation"]}</p>',
           '<p><strong>You will need:</strong></p><ul>' + "".join(f"<li>{x}</li>" for x in t["need"]) + "</ul>",
           '<p><strong>When you finish, you will be able to:</strong></p><ul>' + "".join(f"<li>{x}</li>" for x in t["able"]) + "</ul>",
           '</div>']
    if t.get("extra"):
        out.append(t["extra"])
    for ptitle, steps in t["parts"]:
        out.append(f"<h3>{ptitle}</h3>")
        out.append('<ol class="steps">')
        for st in steps:
            means = ""
            if " MEANS: " in st:
                st, m = st.split(" MEANS: ", 1)
                means = f' <span class="means">{m}</span>'
            if " SEE: " in st:
                a, b = st.split(" SEE: ", 1)
                out.append(f'<li>{a} <span class="see">{b}</span>{means}</li>')
            else:
                out.append(f"<li>{st}{means}</li>")
        out.append("</ol>")
    out.append('<div class="callout"><strong>Turn in (complete/incomplete)</strong>' + t["turnin"] + "</div>")
    return "\n".join(out) + "\n\n"


COMBINE = dict(
 title="Tutorial: combine tables",
 when="Before Project Milestone 1 &middot; Homework, assigned Wednesday Jan 13, finish before class Wednesday Jan 20 &middot; about 25 minutes",
 situation='''Superstore's VP of Sales wants to know: <strong>"Which region has the most returns, and who's the
manager there?"</strong> The answer lives in three tables: Orders, Returns, and People. You'll see how Tableau
connects them, break the connection on purpose, and practice a union. Do this before your team combines its
own data for Milestone 1.''',
 need=["Tableau","Data: Sample - Superstore (comes with Tableau; it has Orders, People, and Returns tables)",
       'Two small practice files: <a href="data/coffee-q1.csv">coffee-q1.csv</a> and <a href="data/coffee-q2.csv">coffee-q2.csv</a>'],
 able=["Read a relationship: which tables, and which key connects them","Explain inner vs. left joins, and spot the inner-join trap",
       "Union two files and merge mismatched columns","Check any combination with a row count and a known total",
       "Tell AI exactly how to combine files, and check what it gives you"],
 extra="",
 parts=[
  ("Part 1: See how the tables connect (5 minutes)",[
   "Connect to <em>Sample - Superstore</em> and open the <em>Data Source</em> tab. SEE: Orders on the left, with curved lines to People and Returns. MEANS: Tableau already connected the three tables for you. Each curved line (Tableau calls it a noodle) is a <strong>relationship</strong>: a note that says how two tables match up. Orders is the main table, one row per product in an order. Returns lists only the orders that came back. People lists one manager per region.",
   "Click the line between Orders and Returns. SEE: <em>Order ID</em> = <em>Order ID (Returns)</em>. MEANS: this is the <strong>key</strong>, the column both tables share. An order in Orders matches a row in Returns when the Order IDs are the same. When two tables have a column with the same name, Tableau adds the table name in parentheses so you can tell them apart.",
   "Click the line between Orders and People. SEE: <em>Region</em> = <em>Region (People)</em>. MEANS: each order's region is matched to the manager of that region.",
   "Click <em>Orders</em> and look at the row count above the data grid. SEE: about 10,194 rows. Write it down. MEANS: this is your before number. Any time you combine tables, compare against it.",
  ]),
  ("Part 2: Return rate by region (7 minutes)",[
   "Go to <em>Sheet 1</em>. Drag <em>Sales</em> to Text. SEE: about $2.33M. Write it down. MEANS: your known total. With relationships, Tableau still counts each order once, so this matches Orders on its own.",
   "Create a calculated field <strong>Return Rate</strong>: <code>COUNTD(IF [Returned] = \"Yes\" THEN [Order ID] END) / COUNTD([Order ID])</code>. Format it as a percentage. MEANS: an order can have several rows (one per product), so we count orders with <code>COUNTD</code>, which counts each different Order ID once. The top half counts only orders marked \"Yes\" in Returns; for every other order the IF gives a blank, and COUNTD skips blanks. The bottom half counts all orders. Top divided by bottom: the share of orders that came back.",
   "Put <em>Region</em> and <em>Regional Manager</em> on Rows and <em>Return Rate</em> on Columns. Sort. SEE: Central about 3.3% (Roxanne Rodriguez), East about 3.0% (Chuck Magee), South about 2.9% (Fred Suzuki), and West about 11.5% (Sadie Pawthorne). West stands out: nearly four times the others. Title the sheet with the answer, like \"West's return rate is nearly four times the rest.\" MEANS: Tableau used both noodles at once: Returns to mark the returned orders, People to add the managers.",
  ]),
  ("Part 3: Break it on purpose: inner vs. left (7 minutes)",[
   "Back on the <em>Data Source</em> tab, double-click <em>Orders</em>. A new box opens. Drag <em>Returns</em> from the left pane into that box, next to Orders. SEE: a Venn diagram icon between them, and the new table may be called <em>Returns1</em> (Tableau adds a 1 because Returns is already in use). MEANS: this is an old-style <strong>join</strong>. Unlike a relationship, a join glues the two tables into one big table before you build anything, so its type matters a lot.",
   "Click the Venn icon. Tableau picked <em>Inner</em> for you. Look at the row count just above the data grid (click <em>Update Now</em> if the grid is empty). SEE: 800 rows, down from 10,194. MEANS: an inner join keeps only rows that match in <em>both</em> tables. Returns only lists returned orders, so the 9,394 rows for orders that weren't returned just disappeared. And Inner is Tableau's default: if you don't look, this is what you get. (Want to see it row by row? Try the <a href=\"#join-types\">join explorer</a>.)",
   "Go back to your Return Rate sheet. SEE: every region shows 100% instead of about 3% to 12%, and total sales collapsed. MEANS: nothing errored. Tableau did exactly what you asked. This is why you always check the row count and a known total.",
   "Switch the join to <em>Left</em>. SEE: 10,194 rows again, about $2.33M again, and normal return rates. MEANS: a left join keeps every row from the left table (Orders) and adds the return info where it exists. That's what you want for a rate.",
   "Drag <em>Returns</em> back out of the Orders box, so it's a relationship again. MEANS: relationships decide this for you, chart by chart, which is why they're Tableau's default. Now you know what can go wrong underneath.",
  ]),
  ("Part 4: Union two files (5 minutes)",[
   "Choose <em>Data</em>, <em>New Data Source</em>, <em>Text file</em>, and pick <em>coffee-q1.csv</em>. Note: 9 rows.",
   "In the left pane, drag <em>coffee-q2.csv</em> onto the canvas, directly under coffee-q1, onto <em>Drag table to union</em>. SEE: 18 rows, plus a <em>Table Name</em> column showing which file each row came from. MEANS: a <strong>union</strong> stacks files with the same columns on top of each other: more rows, same columns. Use it when data comes in pieces by time or place.",
   "Look at the columns. SEE: two money columns, <em>Sales</em> and <em>Revenue $</em>, each half empty. Select both, right-click, <em>Merge Mismatched Fields</em>. SEE: one column, no gaps. MEANS: the two files called the same thing by different names, so Tableau couldn't tell they were the same. Merging tells it they are.",
  ]),
  ("Part 5: Have AI do it, then check (3 minutes)",[
   'Read <a href="#yours">section 7</a>. Copy the AI prompt and fill in the blanks for coffee-q1 and coffee-q2: key, level of detail, and "keep every row."',
   "Run it in Claude or ChatGPT with the two files attached. Compare its row count and total sales with what Tableau gave you in Part 4. MEANS: AI can do the work, but you're the one who signs off. If its numbers don't match Tableau's, find out why before you use its file.",
  ]),
 ],
 turnin='''<p>A screenshot of your Return Rate by region chart (with managers), plus three lines:</p>
<ul>
<li>Row count and total sales before and after the inner join. What would you have told the VP if you hadn't checked?</li>
<li>Did the AI's union match Tableau's? If not, what was different?</li>
<li>Your team's plan: which files you'll combine for the project, on what key, and at what level of detail.</li>
</ul>''')
