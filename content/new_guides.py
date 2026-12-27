"""Pages added to the guides site in December 2026."""
from _c78 import load


def guide(source, slug, nav, listing_url):
    copy = load(source)
    closing = copy.pop("cta_md")
    return dict(
        **copy,
        slug=slug,
        path=slug + "/",
        nav=nav,
        _file=source,
        checked="26/12/2026",
        cta=dict(md=closing, url=listing_url),
    )


PAGES = [
    guide("guide5.md", "split-bills-house-share-uk", "House share", "https://cloudninepaperstudio.etsy.com/uk/listing/4646610540/bill-splitter-spreadsheet-uk-house-share"),
    guide("guide6.md", "student-budget-uk", "Student", "https://cloudninepaperstudio.etsy.com/uk/listing/4620702413/uk-student-budget-spreadsheet-for-google"),
    guide("guide7.md", "cornell-notes-method", "Cornell", "https://cloudninepaperstudio.etsy.com/uk/listing/4620713286/cornell-notes-digital-notebook-for-ipad"),
    guide("guide8.md", "split-bills-couples-uk", "Couples", "https://cloudninepaperstudio.etsy.com/uk/listing/4624398691/uk-couples-joint-budget-spreadsheet-for"),
    guide("guide9.md", "longer-commute-for-more-money-uk", "Commute", "https://cloudninepaperstudio.etsy.com/uk/listing/4624403966/job-offer-comparison-spreadsheet-uk"),
]
