# Guide 2 and its signed-out verified taster link.
from _c78 import load
_d = load("guide2.md")
_taster = """
<h2>Free fee check spreadsheet</h2>
<p><a href="https://docs.google.com/spreadsheets/d/19-U1AftGakchtz1H4LK_GRFM3Brhrgwsou6deGwCDCA/copy" rel="noopener">Make a copy of the free fee check spreadsheet</a>. Sign in to Google to save your copy.</p>
"""
PAGE = dict(
    slug="etsy-fees-uk", path="etsy-fees-uk/", nav="Etsy fees", checked="26/12/2026",
    title=_d["title"], description=_d["description"], h1=_d["h1"], answer=_d["answer"],
    body=_d["body"] + _taster, faq=_d["faq"], sources=_d["sources"],
    cta=dict(md=_d["cta_md"], url="https://cloudninepaperstudio.etsy.com/uk/listing/4621031421/uk-etsy-fees-profit-calculator"),
)
