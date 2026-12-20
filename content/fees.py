# BUILD DRAFT COPY: to be replaced by Codex 2's C78 copy when it lands.
PAGE = dict(
    slug="etsy-fees-uk", path="etsy-fees-uk/", nav="Etsy fees",
    title="What Etsy fees take from a £12 sale (UK)",
    description="A line-by-line example of Etsy UK seller fees on a £12.00 digital sale: listing, transaction, processing, regulatory and VAT. You keep about £10.00.",
    h1="What Etsy fees take from a £12 sale (UK)",
    answer="On a £12.00 digital sale, Etsy fees come to about £2.00 for a UK seller charged VAT on fees: £0.15 listing, £0.78 transaction, £0.68 processing, £0.06 regulatory and £0.33 VAT. You keep about £10.00, or 83.3%, before any costs of your own.",
    body="""
<h2>The fees on a £12.00 sale</h2>
<table>
<thead><tr><th>Fee</th><th>Rate</th><th class="n">Charged</th></tr></thead>
<tbody>
<tr><td>Listing fee (per item)</td><td>about £0.15</td><td class="n">£0.15</td></tr>
<tr><td>Transaction fee</td><td>6.5%</td><td class="n">£0.78</td></tr>
<tr><td>Payment processing</td><td>4%</td><td class="n">£0.48</td></tr>
<tr><td>Payment processing, fixed</td><td>£0.20 per sale</td><td class="n">£0.20</td></tr>
<tr><td>Regulatory operating fee</td><td>0.48%</td><td class="n">£0.06</td></tr>
<tr><td>VAT on Etsy fees</td><td>20%</td><td class="n">£0.33</td></tr>
<tr class="total"><td>Total Etsy fees</td><td></td><td class="n">£2.00</td></tr>
<tr class="total"><td>You keep</td><td>83.3% of £12.00</td><td class="n">£10.00</td></tr>
</tbody></table>
<p>The VAT line is 20% of the five fees above it: £1.67 x 20% = £0.33. Each line is rounded to the penny, so a real Etsy statement can differ by a penny.</p>

<h2>What this example assumes</h2>
<ul>
<li>A digital item with no postage, no gift wrap and no buyer tax.</li>
<li>A UK seller who is charged 20% VAT on Etsy fees. Check your own statement.</li>
<li>No Offsite Ads. If an order comes through them, a further fee applies.</li>
<li>The listing fee is set by Etsy in US dollars (US$0.20), so £0.15 is an estimate. Rates can change, so check Etsy's fee pages.</li>
</ul>

<h2>Check your own price</h2>
<p>These figures come from a free fee check spreadsheet where you type your own sale price and edit the rates if Etsy changes them.</p>
<!-- TASTER-LINK-PLACEHOLDER: replace the span below with a link to the free taster copy on 26/12/2026 -->
<p><span class="placeholder" data-href="TASTER-LINK-PLACEHOLDER">Free fee check spreadsheet: link coming 26/12/2026</span></p>
""",
    faq=[
        ("How much does Etsy take from a £12 sale in the UK?", "In this example about £2.00 in fees, so you keep about £10.00 (83.3%) before your own costs."),
        ("Why is there VAT on Etsy fees?", "Etsy charges VAT on its fees to sellers where it applies. This example uses 20% on the five fee lines, which adds £0.33."),
        ("Is the £0.15 listing fee exact?", "No. Etsy sets the listing fee in US dollars (US$0.20), so £0.15 is an estimate that changes with the exchange rate."),
        ("Will my statement match this exactly?", "It may differ by a penny because each line is rounded. Offsite Ads, postage or buyer tax would also change the figures."),
    ],
    sources=[("Etsy Help: what is a Regulatory Operating Fee?", "https://help.etsy.com/hc/en-gb/articles/1500011073202-What-is-a-Regulatory-Operating-Fee"),
             ("Etsy Help: payment processing fees", "https://help.etsy.com/hc/en-gb/articles/115015628847"),
             ("Etsy Help: how VAT is collected on seller fees", "https://help.etsy.com/hc/en-gb/articles/360040584433-How-VAT-Is-Collected-on-Seller-Fees")],
    cta=dict(text="Our UK Etsy fees and profit calculator works out fees and profit for your own prices in Google Sheets and Excel.", label="See the fees calculator on Etsy",
             url="https://www.etsy.com/uk/listing/4621031421"),
)
