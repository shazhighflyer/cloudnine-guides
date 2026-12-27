"""Pages added to the guides site in December 2026."""
from _c78 import load


def guide(source, slug, nav, listing_url, checked="26/12/2026", related=()):
    copy = load(source)
    closing = copy.pop("cta_md")
    return dict(
        **copy,
        slug=slug,
        path=slug + "/",
        nav=nav,
        _file=source,
        checked=checked,
        related=related,
        cta=dict(md=closing, url=listing_url) if listing_url and closing else None,
    )


PAGES = [
    guide("guide5.md", "split-bills-house-share-uk", "House share", "https://cloudninepaperstudio.etsy.com/uk/listing/4646610540/bill-splitter-spreadsheet-uk-house-share"),
    guide("guide6.md", "student-budget-uk", "Student", "https://cloudninepaperstudio.etsy.com/uk/listing/4620702413/uk-student-budget-spreadsheet-for-google"),
    guide("guide7.md", "cornell-notes-method", "Cornell", "https://cloudninepaperstudio.etsy.com/uk/listing/4620713286/cornell-notes-digital-notebook-for-ipad"),
    guide("guide8.md", "split-bills-couples-uk", "Couples", "https://cloudninepaperstudio.etsy.com/uk/listing/4624398691/uk-couples-joint-budget-spreadsheet-for"),
    guide("guide9.md", "longer-commute-for-more-money-uk", "Commute", "https://cloudninepaperstudio.etsy.com/uk/listing/4624403966/job-offer-comparison-spreadsheet-uk"),
    guide("guide10.md", "import-digital-planner-goodnotes", "Import into Goodnotes",
          "https://cloudninepaperstudio.etsy.com/uk/listing/4621429940/undated-goodnotes-planner-for-ipad-new",
          "27/12/2026", related=(
              ("UK Student Planner", "https://cloudninepaperstudio.etsy.com/uk/listing/4621422311/2027-uk-student-planner-for-goodnotes-on"),
              ("Cornell Notes Notebook", "https://cloudninepaperstudio.etsy.com/uk/listing/4620713286/cornell-notes-digital-notebook-for-ipad"),
          )),
    guide("guide11.md", "budget-paid-every-four-weeks", "Four-weekly pay", None, "27/12/2026"),
    guide("guide12.md", "goodnotes-planner-links-not-working", "Goodnotes links",
          "https://cloudninepaperstudio.etsy.com/uk/listing/4620713286/cornell-notes-digital-notebook-for-ipad",
          "27/12/2026"),
    guide("guide13.md", "use-goodnotes-planner-ipad", "Use a Goodnotes planner",
          "https://cloudninepaperstudio.etsy.com/uk/listing/4621422311/2027-uk-student-planner-for-goodnotes-on",
          "27/12/2026"),
    guide("guide14.md", "notion-exam-countdown", "Notion exam countdown", None, "27/12/2026"),
]
