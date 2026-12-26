"""Parse a verbatim C78 guide section (content/guideN.md) into page fields."""
import html, re, os

HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape


def _inline(s):
    s = e(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: '<a href="%s" rel="noopener">%s</a>' % (e(m.group(2)), m.group(1)), s)


def _blocks(lines):
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("### "):
            out.append("<h2>%s</h2>" % _inline(l[4:])); i += 1
        elif re.match(r"\d+\. ", l):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append("<li>%s</li>" % _inline(re.sub(r"^\d+\. ", "", lines[i]))); i += 1
            out.append("<ol>%s</ol>" % "".join(items))
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            al = ["n" if c.endswith(":") else "" for c in rows[1]]
            def tr(r, tag, last=False):
                cells = "".join('<%s%s>%s</%s>' % (tag, ' class="n"' if a else "", _inline(c), tag) for c, a in zip(r, al))
                return "<tr%s>%s</tr>" % (' class="total"' if last else "", cells)
            body = rows[2:]
            out.append("<table><thead>%s</thead><tbody>%s</tbody></table>" % (
                tr(rows[0], "th"), "".join(tr(r, "td", last=(k == len(body) - 1 and r[0].lower() == "total")) for k, r in enumerate(body))))
        else:
            out.append("<p>%s</p>" % _inline(l)); i += 1
    return "\n".join(out)


def load(name):
    raw = open(os.path.join(HERE, name), encoding="utf8").read()
    meta = {}
    for k, key in (("H1", "h1"), ("HTML title", "title"), ("Meta description", "description")):
        meta[key] = re.search(r"^- %s · (.+)$" % k, raw, re.M).group(1).strip()
    rest = raw.split(meta["description"], 1)[1].lstrip("\n")
    answer, rest = rest.split("\n", 1)
    main, faqs = rest.split("### FAQs", 1)
    faqs, srcs = faqs.split("### Sources", 1)
    faq = [(q, a) for q, a in re.findall(r"\*\*(.+?)\*\*\s*\n\s*\n(.+?)(?=\n\s*\n\*\*|\s*$)", faqs.strip(), flags=re.S)]
    faq = [(q.strip(), a.strip()) for q, a in faq]
    src_lines = [l[2:] for l in srcs.strip().split("\n") if l.startswith("- ")]
    sources = []
    for l in src_lines:
        m = re.match(r"\[([^\]]+)\]\(([^)]+)\)(.*)$", l)
        sources.append((m.group(1), m.group(2), m.group(3)) if m else (None, None, l))
    closing = [l for l in srcs.strip().split("\n") if l.strip() and not l.startswith("- ")]
    cta_md = closing[-1] if closing else None
    return dict(h1=meta["h1"], title=meta["title"], description=meta["description"], answer=answer.strip(),
                body=_blocks(main.strip().split("\n")), faq=faq, sources=sources, cta_md=cta_md)
