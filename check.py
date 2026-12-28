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
        s.in_ld = False; s.answer = None; s.in_answer = False; s.assets = []; s.canon = None; s.og = set(); s.meta = {}; s.images = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "a" and a.get("href"): s.links.append(a["href"])
        if t == "h1": s.h1 += 1
        if t == "img": s.images.append(a)
        if t == "meta":
            key = a.get("property") or a.get("name")
            if key:
                s.meta.setdefault(key, []).append(a.get("content", ""))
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
def jpeg_dimensions(data):
    """Read JPEG dimensions and reject optional metadata containers."""
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        return None
    offset = 2
    dimensions = None
    while offset + 4 <= len(data) and data[offset] == 255:
        marker = data[offset + 1]
        size = int.from_bytes(data[offset + 2:offset + 4], "big")
        if size < 2 or offset + 2 + size > len(data):
            return None
        segment = data[offset + 4:offset + 2 + size]
        if marker == 0xDA:
            return dimensions
        if marker == 0xE0 and (len(segment) != 14 or not segment.startswith(b"JFIF\0")):
            return None
        if 0xE1 <= marker <= 0xEF or marker == 0xFE:
            return None
        if marker in (0xC0, 0xC2) and len(segment) >= 5:
            dimensions = (int.from_bytes(segment[3:5], "big"),
                          int.from_bytes(segment[1:3], "big"))
        offset += 2 + size
    return None


print("\n== Guide image, dimensions, file size and sharing metadata")
for p, page in parsed.items():
    rel = os.path.relpath(p, ROOT)
    if rel == "404.html":
        continue
    slug = "home" if rel == "index.html" else os.path.basename(os.path.dirname(p))
    asset = f"assets/guide-images/{slug}.jpg"
    expected_src = asset if slug == "home" else "../" + asset
    image = page.images[0] if len(page.images) == 1 else {}
    prefix = os.path.join(ROOT, asset)
    data = b""
    if os.path.isfile(prefix):
        with open(prefix, "rb") as image_file:
            data = image_file.read()
    ok = (image.get("src") == expected_src
          and image.get("width") == "1200" and image.get("height") == "630"
          and bool(image.get("alt", "").strip())
          and 0 < len(data) < 200_000 and jpeg_dimensions(data) == (1200, 630)
          and page.meta.get("og:image") == [BASE + asset]
          and page.meta.get("og:image:width") == ["1200"]
          and page.meta.get("og:image:height") == ["630"]
          and page.meta.get("og:image:alt") == [image.get("alt")]
          and page.meta.get("twitter:card") == ["summary_large_image"])
    fail += not ok
    print("  %-4s %s | %d bytes" % ("OK" if ok else "FAIL", rel, len(data)))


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
        "budget-paid-every-four-weeks": 0,
        "notion-exam-countdown": 0,
    }
    slug = os.path.basename(os.path.dirname(p))
    expected = 0 if rel in {"index.html", "404.html"} else exceptions.get(slug, 1)
    ok = len(listings) == len(owned) == expected and not legacy
    with open(p, encoding="utf-8") as page_file:
        ok = ok and not re.search(r"\bLINK-[A-Z0-9-]+|\bpending\b", page_file.read(), re.I)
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
