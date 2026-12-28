"""Text for guide preview art. Each answer is drawn from the matching page."""

# slug: (question, answer, fictional figure, tax note)
CARDS = {
    "home": ("What can I learn here?", "14 practical UK guides", False, False),
    "uk-mileage-rate-2026-27": (
        "What goes in a mileage log?", "Date, route, reason and miles", False, True
    ),
    "etsy-fees-uk": (
        "What's left after Etsy fees and costs?", "£6.50 left from a £12 sale", True, True
    ),
    "self-assessment-deadline-2027": (
        "What records go into Self Assessment?", "Income, expenses and mileage", False, True
    ),
    "no-spend-january-2027": (
        "No Spend January: what counts?", "Keep essentials outside the challenge", False, False
    ),
    "split-bills-house-share-uk": (
        "How do we split mid-month bills?", "Split bills by days lived there", False, False
    ),
    "student-budget-uk": (
        "What's my weekly student budget?", "£88.33 a week", True, False
    ),
    "cornell-notes-method": (
        "How do I take Cornell notes?", "Cues, notes and a summary", False, False
    ),
    "split-bills-couples-uk": (
        "How can couples split bills by income?", "A 60/40 split on £1,200 of bills", True, False
    ),
    "longer-commute-for-more-money-uk": (
        "Is a longer commute worth it?", "£24 a year after extra travel", True, True
    ),
    "import-digital-planner-goodnotes": (
        "How do I import into Goodnotes?", "Choose New, then Import", False, False
    ),
    "budget-paid-every-four-weeks": (
        "How do I budget for four-weekly pay?", "13 paydays in 2027", True, False
    ),
    "goodnotes-planner-links-not-working": (
        "Why won't my planner links open?", "Try Read Only Mode in Goodnotes", False, False
    ),
    "use-goodnotes-planner-ipad": (
        "How do I use my iPad planner?", "Follow links, then switch back to write", False, False
    ),
    "notion-exam-countdown": (
        "How do I count down to exams?", "Subtract today from the exam date", False, False
    ),
}

TAX_NOTE = "Records only, not tax advice"


def alt_text(card):
    question, answer, fictional, tax = card
    parts = [question, answer + "."]
    if fictional:
        parts.append("Fictional example.")
    if tax:
        parts.append(TAX_NOTE + ".")
    return " ".join(parts)
