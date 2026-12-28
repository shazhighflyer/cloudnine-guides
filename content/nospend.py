# Copy: C78 Guide 4 (content/guide4.md, verbatim). The 31 day tracker below is a tool added by Build.
import calendar
from _c78 import load
_d = load("guide4.md")
_days = "".join('<button type="button" data-d="%d" aria-pressed="false" aria-label="January %d">%d</button>' % (d, d, d) for d in range(1, 32))
_blank = '<span class="blank"></span>' * calendar.weekday(2027, 1, 1)
_dow = "".join('<div class="dow">%s</div>' % w for w in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
_tracker = """
<h2>31 day tracker</h2>
<p>Tap a day when you kept to your rules. Weeks start on Monday. Your ticks are saved in this browser only.</p>
<div class="panel">
<div class="days" aria-hidden="true">""" + _dow + """</div>
<div class="days" id="days">""" + _blank + _days + """</div>
<p><strong><span id="count">0</span> of 31 days</strong> kept. <button type="button" id="reset">Clear all</button></p>
<noscript><p class="meta">The tracker needs JavaScript. On paper, list 1 to 31 January and tick each day.</p></noscript>
</div>
"""
PAGE = dict(
    slug="no-spend-january-2027", path="no-spend-january-2027/", nav="No Spend", checked="28/12/2026",
    title=_d["title"], description=_d["description"], h1=_d["h1"], answer=_d["answer"],
    body=_d["body"] + _tracker, faq=_d["faq"], sources=_d["sources"],
    cta=dict(md=_d["cta_md"], url="https://cloudninepaperstudio.etsy.com/uk/listing/4624403638/no-spend-january-2027-challenge-google"),
    scripts=["tracker.js"],
)
