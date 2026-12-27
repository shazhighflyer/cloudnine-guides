# Copy: C78 Guide 3 (content/guide3.md, verbatim).
from _c78 import load
_d = load("guide3.md")
PAGE = dict(
    slug="self-assessment-deadline-2027", path="self-assessment-deadline-2027/", nav="Tax records",
    title=_d["title"], description=_d["description"], h1=_d["h1"], answer=_d["answer"],
    body=_d["body"], faq=_d["faq"], sources=_d["sources"],
    cta=dict(md=_d["cta_md"], url="https://cloudninepaperstudio.etsy.com/uk/listing/4624391368/uk-self-assessment-tax-return-tracker"),
)
