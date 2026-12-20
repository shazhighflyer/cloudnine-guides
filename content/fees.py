# Copy: C78 Guide 2 (content/guide2.md, verbatim). The taster placeholder box is Build's addition.
from _c78 import load
_d = load("guide2.md")
_taster = """
<h2>Free fee check spreadsheet</h2>
<!-- TASTER-LINK-PLACEHOLDER: replace the span below with a link to the free taster copy on 26/12/2026 -->
<p><span class="placeholder" data-href="TASTER-LINK-PLACEHOLDER">Free fee check spreadsheet: link coming 26/12/2026</span></p>
"""
PAGE = dict(
    slug="etsy-fees-uk", path="etsy-fees-uk/", nav="Etsy fees",
    title=_d["title"], description=_d["description"], h1=_d["h1"], answer=_d["answer"],
    body=_d["body"] + _taster, faq=_d["faq"], sources=_d["sources"],
    cta=dict(md=_d["cta_md"], url="https://www.etsy.com/uk/listing/4621031421"),
)
