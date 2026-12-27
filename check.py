"""Local checks. Run: py -3.12 check.py [--external]  (external = one plain GET per external URL)"""
import json, os, re, sys, urllib.request, urllib.error, subprocess
from html.parser import HTMLParser
ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://shazhighflyer.github.io/cloudnine-guides/"
pages = [os.path.join(dp, f) for dp, _, fs in os.walk(ROOT) for f in fs if f.endswith(".html") and ".git" not in dp]
pages.sort()


class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.links = []; s.h1 = 0; s.title = ""; s.desc = ""; s.ld = []; s.in_title = False
        s.in_ld = False; s.answer = None; s.in_answer = False; s.assets = []; s.canon = None; s.og = set()
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "a" and a.get("href"): s.links.append(a["href"])
        if t == "h1": s.h1 += 1
        if t == "title": s.in_title = True
        if t == "meta" and a.get("name") == "description": s.desc = a.get("content", "")
        if t == "meta" and (a.get("property") or "").startswith("og:"): s.og.add(a["property"])
        if t == "link" and a.get("rel") == "canonical": s.canon = a["href"]
        if t == "link" and a.get("href") and a.get("rel") == "stylesheet": s.assets.append(a["href"])
        if t == "script" and a.get("src"): s.assets.append(a["src"])
        if t == "script" and a.get("type") == "application/ld+json": s.in_ld = True; s.ld.append("")
        if t == "p" and a.get("class") == "answer": s.in_answer = True; s.answer = ""
    def handle_endtag(s, t):
        if t == "title": s.in_title = False
        if t == "script": s.in_ld = False
        if t == "p": s.in_answer = False
    def handle_data(s, d):
        if s.in_title: s.title += d
        if s.in_ld: s.ld[-1] += d
        if s.in_answer and s.answer is not None: s.answer += d


def pathfor(page, href):
    href = href.split("#")[0].split("?")[0]
    if not href: return page
    if href.startswith("/cloudnine-guides/"): href = href[len("/cloudnine-guides/"):]; t = os.path.join(ROOT, href)
    else: t = os.path.normpath(os.path.join(os.path.dirname(page), href))
    return os.path.join(t, "index.html") if os.path.isdir(t) else t


print("== Pages"); [print(" ", os.path.relpath(p, ROOT)) for p in pages]
parsed = {}
for p in pages:
    s = P(); s.feed(open(p, encoding="utf-8").read()); parsed[p] = s
fail = 0
print("\n== Internal links and assets (must resolve to a file)")
for p, s in parsed.items():
    for h in s.links + s.assets:
        if re.match(r"https?:|mailto:", h): continue
        t = pathfor(p, h); ok = os.path.isfile(t); fail += (not ok)
        print("  %-4s %s -> %s" % ("OK" if ok else "FAIL", os.path.relpath(p, ROOT), h))
print("\n== Sitemap URLs map to files")
for u in re.findall(r"<loc>(.*?)</loc>", open(os.path.join(ROOT, "sitemap.xml")).read()):
    t = os.path.join(ROOT, u[len(BASE):], "index.html"); ok = os.path.isfile(t); fail += (not ok)
    print("  %-4s %s" % ("OK" if ok else "FAIL", u))
print("\n== JSON-LD (valid FAQPage), H1 count, canonical, OG, direct-answer word count")
for p, s in parsed.items():
    rel = os.path.relpath(p, ROOT)
    if rel == "404.html": continue
    try:
        d = json.loads(s.ld[0]); ok = d["@type"] == "FAQPage" and len(d["mainEntity"]) >= 3 and all(
            q["@type"] == "Question" and q["acceptedAnswer"]["text"] for q in d["mainEntity"]); n = len(d["mainEntity"])
    except Exception as ex:
        ok = False; n = str(ex)
    w = len(s.answer.split()); wok = 40 <= w <= 60
    cok = s.canon and s.canon.startswith(BASE) and {"og:title", "og:description", "og:url"} <= s.og
    fail += (not (ok and wok and s.h1 == 1 and cok))
    print("  %-34s JSON-LD %s (%s Q) | H1=%d | answer=%d words %s | canonical+OG %s" % (
        rel, "valid" if ok else "INVALID", n, s.h1, w, "OK" if wok else "FAIL", "OK" if cok else "FAIL"))
print("\n== Unique title and description")
t = [s.title for p, s in parsed.items()]; d = [s.desc for p, s in parsed.items()]
print("  titles unique:", len(set(t)) == len(t), "| descriptions unique:", len(set(d)) == len(d))
fail += not (len(set(t)) == len(t) and len(set(d)) == len(d))
for p, s in parsed.items(): print("   ", os.path.relpath(p, ROOT), "|", len(s.title), "chars title |", len(s.desc), "chars desc")
print("\n== Direct shop and listing links")
shop = "https://cloudninepaperstudio.etsy.com"
for p, s in parsed.items():
    rel = os.path.relpath(p, ROOT)
    legacy = [h for h in s.links if re.match(r"https://www\.etsy\.com/(?:uk/)?(?:listing|shop)/", h)]
    owned = [h for h in s.links if h.startswith(shop + "/")]
    listings = [h for h in owned if re.fullmatch(re.escape(shop) + r"/uk/listing/\d+/[a-z0-9-]+", h)]
    exceptions = {
        "import-digital-planner-goodnotes": 3,
    }
    slug = os.path.basename(os.path.dirname(p))
    expected = 0 if rel in {"index.html", "404.html"} else exceptions.get(slug, 1)
    pending = False
    if slug == "budget-paid-every-four-weeks":
        text = open(p, encoding="utf-8").read()
        pending = (text.count('data-pending-listing="LINK-281"') == 1
                   and "LINK-281 (listing link pending)" in text)
    ok = len(listings) == len(owned) == (0 if pending else expected) and not legacy
    ok = ok and (rel == "404.html" or shop in s.links)
    fail += not ok
    print("  %-4s %s | %d listing links | %d legacy links" % ("OK" if ok else "FAIL", rel, len(listings), len(legacy)))
if "--external" in sys.argv:
    print("\n== External links (one plain GET each, no retry)")
    seen = set()
    for p, s in parsed.items():
        for h in s.links:
            if h.startswith("http") and h not in seen:
                seen.add(h)
                try:
                    r = urllib.request.urlopen(urllib.request.Request(h, headers={"User-Agent": "Mozilla/5.0"}), timeout=30); c = r.status
                except urllib.error.HTTPError as ex: c = ex.code
                except Exception as ex: c = "ERR " + type(ex).__name__
                print("  %s  %s" % (c, h))
print("\nFAIL COUNT (excluding external):", fail)
sys.exit(1 if fail else 0)
