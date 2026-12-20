# BUILD DRAFT COPY: to be replaced by Codex 2's C78 copy when it lands.
# 1 January 2027 is a Friday, so with Monday-start weeks the grid has 4 blank cells first.
import calendar
_days = "".join('<button type="button" data-d="%d" aria-pressed="false" aria-label="January %d">%d</button>' % (d, d, d) for d in range(1, 32))
_blank = '<span class="blank"></span>' * calendar.weekday(2027, 1, 1)
_dow = "".join('<div class="dow">%s</div>' % w for w in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
PAGE = dict(
    slug="no-spend-january-2027", path="no-spend-january-2027/", nav="No spend January",
    title="No spend January 2027: rules and a tracker",
    description="Simple rules for a no spend January 2027, what counts as essential, and a free 31 day tracker to tick off each day.",
    h1="No spend January 2027: rules and a tracker",
    answer="A no spend January means spending only on essentials from 1 to 31 January 2027, and nothing on extras. Decide your essentials list before you start, write down the rules, and tick off each day you stick to them. Use the free 31 day tracker below.",
    body="""
<h2>Rules to write down first</h2>
<ol>
<li><strong>Essentials list.</strong> Rent or mortgage, bills, groceries, travel to work, medicine and anything already committed.</li>
<li><strong>Extras are off the list.</strong> Takeaways, clothes, gadgets, impulse buys and new subscriptions.</li>
<li><strong>Pause, do not cancel by accident.</strong> Decide what to do with subscriptions and direct debits before 1 January.</li>
<li><strong>Use up what you have.</strong> Cook from the cupboards and read, wear and use what you already own.</li>
<li><strong>Allow one slip.</strong> If you spend on an extra, note it and carry on the next day.</li>
<li><strong>Plan for February.</strong> Decide now how you will spend again, so January does not end in a splurge.</li>
</ol>

<h2>31 day tracker</h2>
<p>Tap a day when you kept to your rules. Weeks start on Monday. Your ticks are saved in this browser only.</p>
<div class="panel">
<div class="days" aria-hidden="true">""" + _dow + """</div>
<div class="days" id="days">""" + _blank + _days + """</div>
<p><strong><span id="count">0</span> of 31 days</strong> kept. <button type="button" id="reset">Clear all</button></p>
<noscript><p class="meta">The tracker needs JavaScript. On paper, list 1 to 31 January and tick each day.</p></noscript>
</div>

<h2>Ways to make it easier</h2>
<ul>
<li>Note your usual monthly extras first, so you can see what you saved in January.</li>
<li>Move the saved amount into a separate pot on the day you would have spent it.</li>
<li>Tell someone, or do it together with a friend.</li>
</ul>
""",
    faq=[
        ("What is a no spend January?", "It is a month of spending only on essentials, from 1 to 31 January 2027, and nothing on extras."),
        ("What counts as an essential?", "That is your choice. Most people include rent or mortgage, bills, groceries, travel to work and medicine. Write your list before you start."),
        ("What if I spend on something by mistake?", "Note it and carry on the next day. The tracker is for your own record, not a test."),
        ("Does the tracker save my ticks?", "Yes, in your own browser on this device only. Nothing is sent anywhere."),
    ],
    sources=[("GOV.UK: Cost of living support", "https://www.gov.uk/cost-of-living")],
    cta=dict(text="Our No Spend January 2027 challenge spreadsheet has daily streaks, savings baselines and a February plan, in Google Sheets and Excel.", label="See the No Spend January spreadsheet on Etsy",
             url="https://www.etsy.com/uk/listing/4624403638"),
    scripts=["tracker.js"],
)
