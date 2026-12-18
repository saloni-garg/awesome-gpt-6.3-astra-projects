#!/usr/bin/env python3
"""Regenerate gallery preview cards and the README gallery table.

Reads data/gallery.json, writes assets/previews/<slug>.svg for each
featured project, and rewrites the README section between the
<!-- gallery:start --> and <!-- gallery:end --> markers.

Preview cards are generated placeholders, not screenshots: this list
links to creator media instead of rehosting it.
"""

import json
import textwrap
import urllib.parse
import xml.sax.saxutils as xml
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUTTON_COLORS = {
    "play": "2ea44f",
    "demo": "0969da",
    "reproduce": "8250df",
    "prompt": "bf8700",
    "post": "24292f",
    "watch": "cf222e",
    "writeup": "57606a",
}


def badge(button):
    label = urllib.parse.quote(button["label"], safe="")
    color = BUTTON_COLORS.get(button["kind"], "57606a")
    img = f"https://img.shields.io/badge/{label}-{color}?style=flat-square"
    return f"[![{button['label']}]({img})]({button['url']})"


def preview_svg(project):
    c1, c2 = project["colors"]
    title_lines = textwrap.wrap(project["title"], width=18)[:2]
    title = "".join(
        f'<text x="48" y="{196 + i * 52}" font-family="Verdana, sans-serif" '
        f'font-size="44" font-weight="bold" fill="#ffffff">{xml.escape(line)}</text>'
        for i, line in enumerate(title_lines)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/>
      <stop offset="1" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="640" height="360" fill="url(#g)"/>
  <circle cx="560" cy="40" r="150" fill="#ffffff" opacity="0.08"/>
  <circle cx="600" cy="320" r="110" fill="#ffffff" opacity="0.06"/>
  <circle cx="60" cy="330" r="80" fill="#000000" opacity="0.12"/>
  <text x="48" y="108" font-size="64">{project["icon"]}</text>
  <rect x="452" y="36" width="140" height="34" rx="17" fill="#2ea44f"/>
  <text x="522" y="59" text-anchor="middle" font-family="Verdana, sans-serif" font-size="17" font-weight="bold" fill="#ffffff">● OPEN IT</text>
  {title}
  <text x="48" y="316" font-family="Verdana, sans-serif" font-size="21" fill="#ffffff" opacity="0.85">{xml.escape(project["creator"])} · {xml.escape(project["platform"])} · {xml.escape(project["category"])}</text>
</svg>
'''


def card_markdown(p):
    post = next((b["url"] for b in p["buttons"] if b["kind"] == "post"),
                p["buttons"][0]["url"])
    cover = p.get("cover") or f'assets/previews/{p["slug"]}.svg'
    tags = " ".join(f"<code>{t}</code>" for t in p.get("tags", []))
    lines = [
        f'<a href="{post}"><img src="{cover}" width="260" alt="{p["title"]}"></a><br>',
        f'<b><a href="{post}">{p["title"]}</a></b><br>',
    ]
    if tags:
        lines.append(f"<sub>{tags}</sub><br>")
    if p.get("how"):
        lines.append(f'<sub><b>How it was made</b>: {p["how"]}</sub><br>')
    creator = p["creator"]
    if creator.startswith("@"):
        creator = f'<a href="https://x.com/{creator[1:]}">{creator}</a>'
    stats = f' · {p["stats"]}' if p.get("stats") else ""
    lines.append(f"<sub>{creator}{stats}</sub><br>")
    links = []
    for b in p["buttons"]:
        label = b["label"]
        if b["kind"] == "post":
            label = "Post"
        elif b["kind"] in ("play", "demo"):
            label = f"<b>{label}</b>"
        elif b["kind"] == "reproduce":
            label = "<b>↻ Reproduce</b>"
        links.append(f'<a href="{b["url"]}">{label}</a>')
        if b["kind"] == "post" and p.get("mp4"):
            links.append(f'<a href="{p["mp4"]}">▶ Watch (MP4)</a>')
    lines.append("<sub>" + " · ".join(links) + "</sub>")
    return '<td width="33%" valign="top">\n' + "\n".join(lines) + "\n</td>"


def gallery_markdown(projects):
    rows = []
    for i in range(0, len(projects), 3):
        cells = [card_markdown(p) for p in projects[i:i + 3]]
        while len(cells) < 3:
            cells.append('<td width="33%"></td>')
        rows.append("<tr>\n" + "\n".join(cells) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def main():
    data = json.loads((ROOT / "data/gallery.json").read_text(encoding="utf-8"))
    projects = data["projects"]
    previews = ROOT / "assets/previews"
    previews.mkdir(parents=True, exist_ok=True)
    for project in projects:
        (previews / f"{project['slug']}.svg").write_text(
            preview_svg(project), encoding="utf-8"
        )

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    start = "<!-- gallery:start -->"
    end = "<!-- gallery:end -->"
    if start not in readme or end not in readme:
        raise SystemExit("gallery markers missing from README.md")
    before, rest = readme.split(start, 1)
    _, after = rest.split(end, 1)
    updated = (
        before + start + "\n" + gallery_markdown(projects) + "\n" + end + after
    )
    readme_path.write_text(updated, encoding="utf-8")
    print(f"{len(projects)} preview cards, README gallery updated")


if __name__ == "__main__":
    main()
