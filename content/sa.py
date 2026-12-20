# BUILD DRAFT COPY: to be replaced by Codex 2's C78 copy when it lands.
PAGE = dict(
    slug="self-assessment-deadline-2027", path="self-assessment-deadline-2027/", nav="Self Assessment",
    title="Self Assessment 31 January 2027: a records checklist",
    description="The online Self Assessment deadline for 2025-26 is 31 January 2027. A plain checklist of the income, expense and mileage records to gather first.",
    h1="Self Assessment 31 January 2027: a records checklist",
    answer="The online Self Assessment tax return for 2025-26 must be submitted by 11:59pm on 31 January 2027, and any tax owed must be paid by the same time. The 5 October 2026 deadline to register has passed. Start by gathering your income, expense and mileage records in one place.",
    body="""
<h2>Dates from GOV.UK</h2>
<table>
<thead><tr><th>What</th><th>Date</th></tr></thead>
<tbody>
<tr><td>Register for Self Assessment (new to it for 2025-26)</td><td>5 October 2026 (passed)</td></tr>
<tr><td>Paper tax return received by HMRC</td><td>31 October 2026 (passed)</td></tr>
<tr><td>Online tax return submitted</td><td>11:59pm on 31 January 2027</td></tr>
<tr><td>Tax owed paid</td><td>11:59pm on 31 January 2027</td></tr>
</tbody></table>
<p>GOV.UK says a late online return gets a late filing penalty and late payment gets a penalty too. If you registered after 5 October 2026, HMRC sends a letter or email with a different return deadline.</p>

<h2>A records checklist</h2>
<p>This is a gathering list, not advice on what you can or cannot claim. The tax year is 6 April 2025 to 5 April 2026.</p>
<h3>Income</h3>
<ul>
<li>Invoices, sales reports and payout statements for each platform or client.</li>
<li>Bank statements for the business account, if you have one.</li>
<li>Any other income you need to report, such as interest or rent.</li>
</ul>
<h3>Expenses</h3>
<ul>
<li>Receipts and invoices for software, materials and other business costs.</li>
<li>Platform fee statements, for example Etsy fees by month.</li>
<li>Your business mileage log: date, journey, reason, miles and vehicle.</li>
</ul>
<h3>Other papers</h3>
<ul>
<li>Your Unique Taxpayer Reference and Government Gateway sign-in details.</li>
<li>Notes of anything you are unsure about, to check on GOV.UK or with an adviser.</li>
</ul>
<p>For mileage, the 2025-26 flat rate for cars and vans was 45p for the first 10,000 miles and 25p after. See the <a href="../uk-mileage-rate-2026-27/">mileage rates guide</a> for the rates from 6 April 2026.</p>
""",
    faq=[
        ("When is the Self Assessment deadline for 2025-26?", "The online return and the payment are both due by 11:59pm on 31 January 2027."),
        ("Can I still register for Self Assessment for 2025-26?", "The 5 October 2026 registration deadline has passed. GOV.UK says that if you register after it, HMRC sends a letter or email with a different return deadline."),
        ("What records should I gather first?", "Income records, expense receipts, platform fee statements and your mileage log, plus your Unique Taxpayer Reference."),
        ("Is this tax advice?", "No. It is information only. Use GOV.UK or a qualified adviser for decisions about your own return."),
    ],
    sources=[("GOV.UK: Self Assessment tax return deadlines", "https://www.gov.uk/self-assessment-tax-returns/deadlines"),
             ("GOV.UK: simplified expenses, vehicles", "https://www.gov.uk/simpler-income-tax-simplified-expenses/vehicles")],
    cta=dict(text="Our UK Self Assessment tracker keeps income, expenses and mileage in one Google Sheets and Excel spreadsheet.", label="See the Self Assessment tracker on Etsy",
             url="https://www.etsy.com/uk/listing/4624391368"),
)
