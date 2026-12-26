# Home page copy (Build). Card titles follow the C78 guide H1s.
import sys, os
PAGE = dict(
    slug="", path="", nav="Home",
    title="Cloud Nine Paper Studio: nine practical UK guides",
    description="Seven plain guides on mileage, Etsy fees, Self Assessment records, No Spend January, house share bills, student budgets, Cornell notes, splitting bills as a couple and comparing a pay rise with a longer commute.",
    h1="Cloud Nine Paper Studio: practical UK guides",
    checked="26/12/2026",
    answer="Cloud Nine Paper Studio is a small UK shop making spreadsheets and digital planners. These nine guides cover work, household money and study, from keeping mileage records to splitting bills and comparing a longer commute. Each guide includes a fictional example you can follow on paper or in your own file.",
    body="""
<h2>The nine guides</h2>
<ul class="cards">
<li><a href="uk-mileage-rate-2026-27/">Mileage log example UK: what to write for each journey</a><br>The 55p and 25p car and van bands, with a worked example and a small calculator.</li>
<li><a href="etsy-fees-uk/">Etsy fees UK: what is left from a £12 sale?</a><br>How to read the fee lines on an order, using a fictional £12 sale.</li>
<li><a href="self-assessment-deadline-2027/">What do I need for my Self Assessment tax return? 2025/26</a><br>A folder and index for your 2025/26 income, expense and journey records.</li>
<li><a href="no-spend-january-2027/">No Spend January 2027 rules: what counts and what doesn't</a><br>Rules, essentials, a fictional weekly example and a 31 day tracker.</li>
<li><a href="split-bills-house-share-uk/">How to split rent and bills when someone moves in mid-month</a><br>Room-size rent, shared bills and a fictional mid-month move.</li>
<li><a href="student-budget-uk/">How much can I spend a week from my student loan?</a><br>A weekly forecast from starting cash, expected payments and planned costs.</li>
<li><a href="cornell-notes-method/">How do I take Cornell notes, step by step?</a><br>Set up the cues, notes and summary areas, then try a short worked example.</li>
<li><a href="split-bills-couples-uk/">How to split bills with your partner based on income (UK)</a><br>Split joint bills by take-home pay, with a worked 60/40 example.</li>
<li><a href="longer-commute-for-more-money-uk/">Longer commute for more money: is it worth it? UK example</a><br>Compare pay, travel costs and extra hours with two fictional offers.</li>
</ul>
<h2>Who we are</h2>
<p>Cloud Nine Paper Studio is a UK Etsy shop. We make spreadsheets and digital planners for work, home and study. These guides explain the methods in plain English, with links to the sources.</p>
""",
    faq=[
        ("Are these guides tax advice?", "No. They are information only and not tax advice. Check figures with gov.uk or a qualified adviser before you rely on them."),
        ("How often are the guides checked?", "Each page shows the date it was last checked."),
        ("Where can I see the templates?", "The Cloud Nine Paper Studio shop on Etsy has the spreadsheets and digital planners. Each listing gives its format."),
    ],
    sources=[("Cloud Nine Paper Studio on Etsy", "https://www.etsy.com/uk/shop/CloudNinePaperStudio?utm_source=guides&utm_medium=site&utm_campaign=home"),
             ("GOV.UK: Self Assessment tax returns", "https://www.gov.uk/self-assessment-tax-returns")],
    cta=dict(text="See the templates in the Cloud Nine Paper Studio shop.", label="Visit the shop on Etsy",
             url="https://www.etsy.com/uk/shop/CloudNinePaperStudio"),
)
