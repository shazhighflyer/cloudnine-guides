"""Static build: content/*.py -> HTML pages, sitemap.xml, robots.txt, 404.html. Run: py -3.12 build.py"""
import html, json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "content"))
from home import PAGE as HOME
from mileage import PAGE as MILEAGE
from fees import PAGE as FEES
from sa import PAGE as SA
from nospend import PAGE as NOSPEND
from new_guides import PAGES as NEW_GUIDES
from share_images import CARDS, alt_text

BASE = "https://shazhighflyer.github.io/cloudnine-guides/"
CHECKED = "26/12/2026"
PAGES = [HOME, MILEAGE, FEES, SA, NOSPEND, *NEW_GUIDES]
ROOT = os.path.dirname(os.path.abspath(__file__))
e = html.escape


def cta_html(p):
    c = p["cta"]
    if not c:
        return ""
    u = e(c["url"])
    if "md" in c:
        import re
        t = e(c["md"], quote=False)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: '<a href="%s" rel="noopener">%s</a>' % (u, m.group(1)), t)
        related = p.get("related", ())
        related_html = ""
        if related:
            links = ", ".join('<a href="%s" rel="noopener">%s</a>' % (e(url), e(label))
                              for label, url in related)
            related_html = "<p>Also available: %s.</p>" % links
        return "<p>%s</p>%s" % (t, related_html)
    return '<p>%s</p><a class="btn" href="%s" rel="noopener">%s</a>' % (e(c["text"]), u, e(c["label"]))


def render(p):
    pre = "" if p["path"] == "" else "../"
    canon = BASE + p["path"]
    image_path = "assets/guide-images/" + (p["slug"] or "home") + ".jpg"
    image_alt = e(alt_text(CARDS[p["slug"] or "home"]))
    nav = '<a href="%s">All guides</a>' % (pre or "./")
    nav += '<a href="%s" rel="noopener">Etsy shop</a>' % e(HOME["cta"]["url"])
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in p["faq"])
    src_html = "".join(('<li><a href="%s" rel="noopener">%s</a>%s</li>' % (e(x[1]), e(x[0]), e(x[2])) if x[0] else "<li>%s</li>" % e(x[2]))
                       for x in (s3 if len(s3) == 3 else (s3[0], s3[1], "") for s3 in p["sources"]))
    tax_guide = p["slug"] in {"uk-mileage-rate-2026-27", "self-assessment-deadline-2027",
                            "etsy-fees-uk", "longer-commute-for-more-money-uk"}
    if tax_guide:
        disclaimer = "Information only, not tax advice."
        footer = disclaimer + " Rates and rules can change. Check the sources above."
    else:
        disclaimer = "Information only."
        plain_footer = not p["slug"] or p["slug"] in {
            "import-digital-planner-goodnotes", "goodnotes-planner-links-not-working",
            "use-goodnotes-planner-ipad", "notion-exam-countdown"
        }
        footer = disclaimer if plain_footer else disclaimer + " The example is fictional."
    scripts = "".join('<script src="%sassets/%s" defer></script>' % (pre, s) for s in p.get("scripts", []))
    if p.get("checked"):
        copy_note = "<!-- Copy: content/%s. Sources are listed below. -->" % p["_file"]
    else:
        copy_note = "<!-- Copy: C78 (content/%s). Facts checked against gov.uk and the studio taster file on 20/12/2026. -->" % p["_file"]
    cta = cta_html(p)
    return """<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(canon)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Cloud Nine Paper Studio guides">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="%(image_url)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(image_alt)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#D7DFCF">
<link rel="stylesheet" href="%(pre)sassets/style.css">
<script type="application/ld+json">%(ld)s</script>
</head>
<body>
%(copy_note)s
<header class="site"><div class="wrap"><a class="brand" href="%(home)s">Cloud Nine Paper Studio</a><nav aria-label="Guides">%(nav)s</nav></div></header>
<main class="wrap">
<h1>%(h1)s</h1>
<img class="guide-image" src="%(image_src)s" width="1200" height="630" alt="%(image_alt)s">
<p class="answer">%(answer)s</p>
<p class="meta">Last checked %(checked)s. %(disclaimer)s</p>
%(body)s
%(cta)s
<h2>Frequently asked questions</h2>
%(faq)s
<h2>Sources</h2>
<ul>%(src)s</ul>
</main>
<footer class="site"><div class="wrap"><p>%(footer)s Last checked %(checked)s.</p><p>Cloud Nine Paper Studio, UK. Not affiliated with Etsy, GOV.UK or HMRC.</p></div></footer>
%(scripts)s
</body>
</html>
""" % dict(title=e(p["title"]), desc=e(p["description"]), canon=canon, pre=pre, ld=json.dumps(faq_ld, ensure_ascii=False),
           copy_note=copy_note, home=pre or "./", nav=nav, h1=e(p["h1"]), answer=e(p["answer"]),
           checked=p.get("checked", CHECKED), disclaimer=e(disclaimer), footer=e(footer), body=p["body"], cta=('<div class="cta">%s</div>' % cta) if cta else "",
           faq=faq_html, src=src_html, scripts=scripts, image_url=e(BASE + image_path),
           image_src=e(pre + image_path), image_alt=image_alt)


files = {"home": HOME, "mileage": MILEAGE, "fees": FEES, "sa": SA, "nospend": NOSPEND}
for k, p in files.items():
    p["_file"] = {"home": "home.py", "mileage": "guide1.md", "fees": "guide2.md", "sa": "guide3.md", "nospend": "guide4.md"}[k]
for p in PAGES:
    out = os.path.join(ROOT, p["path"], "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(render(p))

# 404 (absolute paths because it can be served from any depth)
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8", newline="\n").write("""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Cloud Nine Paper Studio guides</title>
<meta name="description" content="That page could not be found. Go back to the Cloud Nine Paper Studio guides.">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/cloudnine-guides/assets/style.css">
</head>
<body>
<header class="site"><div class="wrap"><a class="brand" href="/cloudnine-guides/">Cloud Nine Paper Studio</a></div></header>
<main class="wrap"><h1>Page not found</h1><p class="answer">That page does not exist. Try the guides on the home page.</p><p><a class="btn" href="/cloudnine-guides/">Go to the guides</a></p></main>
<footer class="site"><div class="wrap"><p>Information only, not tax advice.</p></div></footer>
</body>
</html>
""")

urls = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n" %
               (BASE + p["path"], "-".join(reversed(p.get("checked", CHECKED).split("/")))) for p in PAGES)
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
    "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % BASE)
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print("built", len(PAGES), "pages")
