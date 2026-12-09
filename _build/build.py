"""Build index.html from pubs.json + template.html + graphics.py.

Usage (from the repo root): python3 _build/build.py index.html
To add a paper: add {"href": ..., "text": ...} to pubs.json (any order; sorted by year here).
"""
import html, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import graphics

pubs = json.load(open(os.path.join(here, "pubs.json"), encoding="utf-8"))


def year(t):
    m = re.search(r"\((\d{4})\)", t)
    return int(m.group(1)) if m else 0


order = {id(p): i for i, p in enumerate(pubs)}
pubs.sort(key=lambda p: (-year(p["text"]), order[id(p)]))


def fmt(t):
    e = html.escape(t, quote=False)
    return re.sub(r"(Hanson,? J\.? ?L?\.?|Hanson JL|Hanson, J\.(?= ?[,(&]))", r"<strong>\1</strong>", e, count=1)


groups = []
for p in pubs:
    y = year(p["text"])
    if not groups or groups[-1][0] != y:
        groups.append((y, []))
    groups[-1][1].append(p)

out = []
for y, items in groups:
    out.append(f'<div class="yr"><h3 class="year" id="y{y}">{y}</h3>\n<ol class="pubs">')
    for p in items:
        body = fmt(p["text"])
        if p["href"]:
            body += f' <a class="pub-link" href="{html.escape(p["href"])}">Read</a>'
        out.append(f"  <li>{body}</li>")
    out.append("</ol></div>")

counts = {}
for p in pubs:
    counts[year(p["text"])] = counts.get(year(p["text"]), 0) + 1

page = open(os.path.join(here, "template.html"), encoding="utf-8").read()
for k, v in {"{{HERO_ART}}": graphics.trajectory_figure(), "{{THEMES}}": graphics.themes_html(),
             "{{CHART}}": graphics.pubs_chart(counts), "{{PUBS}}": "\n".join(out), "{{N}}": str(len(pubs))}.items():
    page = page.replace(k, v)
assert "{{" not in page
open(sys.argv[1], "w", encoding="utf-8").write(page)
print(f"{len(pubs)} publications, {len(groups)} years -> {sys.argv[1]}")
