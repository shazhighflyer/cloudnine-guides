# Home page copy (Build). Card titles follow the C78 guide H1s.
import sys, os
PAGE = dict(
    slug="", path="", nav="Home",
    title="Cloud Nine Paper Studio guides: UK spreadsheets and money records",
    description="Short, plain UK guides from Cloud Nine Paper Studio on mileage rates, Etsy fees, Self Assessment records and a no spend January.",
    h1="Cloud Nine Paper Studio: UK spreadsheet guides",
    answer="Cloud Nine Paper Studio is a small UK shop making spreadsheet templates for Google Sheets and Excel. These four short guides cover the 2026–27 mileage rates, reading Etsy fees on a £12 sale, a Self Assessment records checklist and planning a no spend January. They are information only, not tax advice.",
    body="""
<h2>The four guides</h2>
<ul class="cards">
<li><a href="uk-mileage-rate-2026-27/">2026–27 UK mileage rates for cars and vans</a><br>The 55p and 25p car and van bands, with a worked example and a small calculator.</li>
<li><a href="etsy-fees-uk/">How Etsy fees work for UK sellers</a><br>How to read the fee lines on an order, using a fictional £12 sale.</li>
<li><a href="self-assessment-deadline-2027/">Self Assessment records checklist for 31 January 2027</a><br>A folder and index for your 2025–26 income, expense and journey records.</li>
<li><a href="no-spend-january-2027/">How to plan No Spend January 2027</a><br>Rules, essentials, a fictional weekly example and a 31 day tracker.</li>
</ul>
<h2>Who we are</h2>
<p>Cloud Nine Paper Studio is a UK Etsy shop. We make spreadsheet templates for sole traders, Etsy sellers and households. We write these guides to explain the numbers behind our templates in plain English, with links to the official sources.</p>
""",
    faq=[
        ("Are these guides tax advice?", "No. They are information only and not tax advice. Check figures with gov.uk or a qualified adviser before you rely on them."),
        ("How often are the guides checked?", "Each page shows the date it was last checked. The current check date is 20/12/2026."),
        ("Where can I see the templates?", "The templates are sold in the Cloud Nine Paper Studio shop on Etsy, for Google Sheets and Excel."),
    ],
    sources=[("Cloud Nine Paper Studio on Etsy", "https://www.etsy.com/uk/shop/CloudNinePaperStudio?utm_source=guides&utm_medium=site&utm_campaign=home"),
             ("GOV.UK: Self Assessment tax returns", "https://www.gov.uk/self-assessment-tax-returns")],
    cta=dict(text="See the spreadsheet templates in the Cloud Nine Paper Studio shop.", label="Visit the shop on Etsy",
             url="https://www.etsy.com/uk/shop/CloudNinePaperStudio"),
)
