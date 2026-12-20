# Copy: C78 Guide 1 (content/guide1.md, verbatim). The calculator below is a tool added by Build.
from _c78 import load
_d = load("guide1.md")
_calc = """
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
<p class="meta">An estimate from the rates you enter, for your own records. It is not a claim figure.</p>
<noscript><p class="meta">The calculator needs JavaScript. By hand: first 10,000 miles x 55p, then every mile after that x 25p.</p></noscript>
</form>
"""
PAGE = dict(
    slug="uk-mileage-rate-2026-27", path="uk-mileage-rate-2026-27/", nav="Mileage",
    title=_d["title"], description=_d["description"], h1=_d["h1"], answer=_d["answer"],
    body=_d["body"] + _calc, faq=_d["faq"], sources=_d["sources"],
    # C78 closing line says "Mileage Log Spreadsheet UK ... [LINK NEEDED]". Until 250 is live (28/12) this points at 234,
    # so the sentence names 234 honestly. See marketing/guides/TODO-250-URL.md in the studio repo.
    cta=dict(md="If you’d like a spreadsheet with separate places for journeys and editable rate cells, the [UK Self Assessment Tracker](x) on Etsy includes a mileage log.",
             url="https://www.etsy.com/uk/listing/4624391368"),
    scripts=["mileage.js"],
)
