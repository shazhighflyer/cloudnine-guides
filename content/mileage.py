# BUILD DRAFT COPY: to be replaced by Codex 2's C78 copy when it lands.
PAGE = dict(
    slug="uk-mileage-rate-2026-27", path="uk-mileage-rate-2026-27/", nav="Mileage",
    title="UK mileage rates 2026-27: 55p a mile explained",
    description="From 6 April 2026 the flat rate is 55p a mile for the first 10,000 business miles in a car or van, then 25p. Rates table and a small calculator.",
    h1="UK mileage rates 2026-27: 55p explained",
    answer="From 6 April 2026, the flat rate for business miles in a car or van is 55p a mile for the first 10,000 miles in the tax year, then 25p a mile after that. Motorcycles are 24p a mile. Before 6 April 2026 the first 10,000 miles were 45p. Keep a log of every journey.",
    body="""
<h2>The flat rates per business mile</h2>
<table>
<thead><tr><th>Vehicle</th><th class="n">From 6 April 2026</th><th class="n">Before 6 April 2026</th></tr></thead>
<tbody>
<tr><td>Car or van, first 10,000 miles</td><td class="n">55p</td><td class="n">45p</td></tr>
<tr><td>Car or van, after 10,000 miles</td><td class="n">25p</td><td class="n">25p</td></tr>
<tr><td>Motorcycle</td><td class="n">24p</td><td class="n">24p</td></tr>
</tbody></table>
<p>The employer approved mileage page on GOV.UK also lists bikes at 20p a mile. The 10,000 mile threshold counts business miles in the tax year, which runs from 6 April to 5 April.</p>

<h2>Mileage estimate calculator</h2>
<form id="calc" class="panel" autocomplete="off">
<label for="miles">Business miles in the tax year</label>
<input id="miles" name="miles" type="number" min="0" step="1" inputmode="decimal" value="12000">
<div class="grid2">
<div><label for="rate1">Rate for the first miles (pence)</label><input id="rate1" name="rate1" type="number" min="0" step="0.5" value="55"></div>
<div><label for="threshold">First band (miles)</label><input id="threshold" name="threshold" type="number" min="0" step="1" value="10000"></div>
<div><label for="rate2">Rate after that (pence)</label><input id="rate2" name="rate2" type="number" min="0" step="0.5" value="25"></div>
</div>
<p class="result" id="calc-out" aria-live="polite">£6,000.00</p>
<p class="meta">An estimate from the rates you enter, for your own records. It is not a claim figure. For 12,000 miles: 10,000 x 55p plus 2,000 x 25p.</p>
<noscript><p class="meta">The calculator needs JavaScript. By hand: first 10,000 miles x 55p, then every mile after that x 25p.</p></noscript>
</form>

<h2>A worked example</h2>
<p>GOV.UK gives an example of 11,000 business miles in the year: 10,000 x 55p = £5,500 and 1,000 x 25p = £250, a total of £5,750 using the flat rates.</p>

<h2>What to keep in a mileage log</h2>
<p>A clear log makes your own totals easy to check. For each business journey, note the date, where you went from and to, the reason, the miles and which vehicle you used. Keep private miles out of the business total.</p>
""",
    faq=[
        ("What is the UK mileage rate for 2026-27?", "For cars and vans it is 55p a mile for the first 10,000 business miles from 6 April 2026, then 25p a mile. Motorcycles are 24p a mile."),
        ("What was the rate before 6 April 2026?", "Before 6 April 2026 the first 10,000 miles were 45p a mile for cars and vans. The rate after 10,000 miles stayed at 25p."),
        ("How do I work out 12,000 business miles?", "Use 10,000 x 55p = £5,500, plus 2,000 x 25p = £500. The total is £6,000."),
        ("Is the calculator a claim?", "No. It gives an estimate from the rates you enter, for your own records. Check your own figures against GOV.UK."),
    ],
    sources=[("GOV.UK: simplified expenses, vehicles", "https://www.gov.uk/simpler-income-tax-simplified-expenses/vehicles"),
             ("GOV.UK: employer mileage rules for tax", "https://www.gov.uk/expenses-and-benefits-business-travel-mileage/rules-for-tax")],
    cta=dict(text="Our UK Self Assessment tracker keeps income, expenses and mileage in one Google Sheets and Excel spreadsheet.", label="See the Self Assessment tracker on Etsy",
             url="https://www.etsy.com/uk/listing/4624391368"),
    scripts=["mileage.js"],
)
