"""Pages added to the guides site in December 2026."""
from _c78 import load


def guide(source, slug, nav, listing=None):
    copy = load(source)
    closing = copy.pop("cta_md")
    return dict(
        **copy,
        slug=slug,
        path=slug + "/",
        nav=nav,
        _file=source,
        checked="26/12/2026",
        cta=dict(md=closing, url="https://www.etsy.com/uk/listing/" + listing) if listing else None,
    )


PAGES = [
    guide("guide5.md", "split-bills-house-share-uk", "House share", "4646610540"),
    guide("guide6.md", "student-budget-uk", "Student", "4620702413"),
    guide("guide7.md", "cornell-notes-method", "Cornell", "4620713286"),
    guide("guide8.md", "split-bills-couples-uk", "Couples"),
    guide("guide9.md", "longer-commute-for-more-money-uk", "Commute", "4624403966"),
]
