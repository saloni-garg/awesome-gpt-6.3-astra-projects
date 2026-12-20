#!/usr/bin/env python3
"""Build README, category pages, data files and the explorer site.

Sources:
- data/index.json: indexed X works (cover, numbers, links, how it was made)
- data/gallery.json: hand-picked featured cards
- content/curated.md: hand-graded cross-platform picks and claims

Outputs: README.md, cases/*.md, data/cases.jsonl, llms.txt,
docs/index.html and docs/cases.json (searchable explorer for GitHub Pages).
"""

import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATS = [
    ("av", "🎬", "Audio, video & multimodal"),
    ("compare", "⚖️", "Model comparisons"),
    ("3d", "🧊", "3D & physics"),
    ("games", "🎮", "Games & interactive"),
    ("ui", "🖥️", "Front-end UI & web design"),
    ("agents", "🤖", "Agents & automation"),
    ("visuals", "🎨", "Creative visuals, SVG & shaders"),
    ("official", "🚀", "Official launch & benchmark demos"),
    ("engineering", "⚙️", "Code engineering & algorithms"),
    ("dataviz", "📊", "Data visualization & animation"),
    ("education", "🧪", "Education & science simulations"),
    ("more", "✨", "More standouts"),
]
STACKS = [
    ("🧊 Three.js", r"three\.?js"),
    ("🟠 Blender", r"blender"),
    ("🎛️ WebGL, WebGPU and shaders", r"webgl|webgpu|shader|glsl"),
    ("🕹️ Game engines (Unreal, Unity, Godot)", r"unreal|unity|godot"),
    ("⚙️ C++, Rust and other native code", r"c\+\+|rust|wasm|webassembly"),
    ("🐍 Python", r"python"),
    ("🎞️ Video made in code", r"ffmpeg|remotion|manim"),
    ("🌐 HTML, SVG and p5.js", r"\bhtml\b|\bsvg\b|p5\.js"),
    ("🎨 With AI image, video, 3D or music models",
     r"suno|nano banana|seedance|higgsfield|midjourney|\bfal\b|kling|veo"),
    ("💻 Made in Codex", r"codex"),
]


def fmt(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}".rstrip("0").rstrip(".") + "M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}".rstrip("0").rstrip(".") + "K"
    return str(n)


def card(e):
    tags = list(e["tags"])
    grade_tag = "● Open it" if e["grade"] == "open it" else "◐ Watch it"
    if grade_tag not in tags:
        tags.append(grade_tag)
    lines = [
        f'<a href="{e["post"]}"><img src="{e["cover"]}" width="260" '
        f'alt="{e["title"]}"></a><br>',
        f'<b><a href="{e["post"]}">{e["title"]}</a></b><br>',
        "<sub>" + " ".join(f"<code>{t}</code>" for t in tags) + "</sub><br>",
    ]
    if e["how"]:
        lines.append(f'<sub><b>How it was made</b>: {e["how"]}</sub><br>')
    lines.append(
        f'<sub><a href="https://x.com/{e["author"]}">@{e["author"]}</a> · '
        f'{fmt(e["views"])} views · {fmt(e["likes"])} likes · {e["date"]}</sub><br>'
    )
    links = [f'<a href="{e["post"]}">Post</a>']
    if e["mp4"]:
        links.append(f'<a href="{e["mp4"]}">▶ Watch (MP4)</a>')
    if e["demo"]:
        links.append(f'<a href="{e["demo"]}"><b>▶ Demo</b></a>')
    if e["code"]:
        links.append(f'<a href="{e["code"]}"><b>↻ Code</b></a>')
    if e["recipe"]:
        links.append(f'<a href="{e["recipe"]}">📖 Recipe</a>')
    lines.append("<sub>" + " · ".join(links) + "</sub>")
    return '<td width="33%" valign="top">\n' + "\n".join(lines) + "\n</td>"


def grid(entries):
    rows = []
    for i in range(0, len(entries), 3):
        cells = [card(e) for e in entries[i:i + 3]]
        while len(cells) < 3:
            cells.append('<td width="33%"></td>')
        rows.append("<tr>\n" + "\n".join(cells) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def main():
    index = json.loads((ROOT / "data/index.json").read_text(encoding="utf-8"))
    gallery = json.loads((ROOT / "data/gallery.json").read_text(encoding="utf-8"))
    curated = (ROOT / "content/curated.md").read_text(encoding="utf-8").strip()
    index.sort(key=lambda e: -e["views"])

    total = len(index)
    open_it = [e for e in index if e["grade"] == "open it"]
    rebuild = [e for e in index if e["demo"] or e["code"] or e["recipe"]]
    authors = len({e["author"].lower() for e in index})
    total_views = sum(e["views"] for e in index)
    median_views = int(statistics.median(e["views"] for e in index))
    top1 = index[:max(1, total // 100)]
    top1_share = round(100 * sum(e["views"] for e in top1) / total_views)
    one_prompt = sum(1 for e in index
                     if re.search(r"one prompt|one-shot|one shot|single prompt",
                                  (e["title"] + " " + e["how"]).lower()))
    build_time = sum(1 for e in index
                     if re.search(r"\d+\s*(hour|minute|min\b|hr\b)",
                                  e["how"].lower()))
    cat_counts = {slug: sum(1 for e in index if slug in e["categories"])
                  for slug, _, _ in CATS}
    stack_counts = []
    for name, pattern in STACKS:
        n = sum(1 for e in index
                if re.search(pattern, (e["title"] + " " + e["how"]).lower()))
        stack_counts.append((name, n))

    # Category pages
    cases_dir = ROOT / "cases"
    cases_dir.mkdir(exist_ok=True)
    for slug, icon, name in CATS:
        entries = [e for e in index if slug in e["categories"]]
        page = (
            f"# {icon} {name}\n\n"
            f"{len(entries)} works, most viewed first. "
            f"[Back to the full list](../README.md)\n\n"
            + grid(entries) + "\n"
        )
        (cases_dir / f"{slug}.md").write_text(page, encoding="utf-8")

    # Featured gallery: hand-picked cards rendered from gallery.json.
    # (scripts/make_gallery.py still regenerates the preview SVGs.)
    featured = []
    for p in gallery["projects"]:
        post = next((b["url"] for b in p["buttons"] if b["kind"] == "post"),
                    p["buttons"][0]["url"])
        tags = " ".join(f"<code>{t}</code>" for t in p.get("tags", []))
        lines = [
            f'<a href="{post}"><img src="{p["cover"]}" width="260" '
            f'alt="{p["title"]}"></a><br>',
            f'<b><a href="{post}">{p["title"]}</a></b><br>',
            f"<sub>{tags}</sub><br>",
        ]
        if p.get("how"):
            lines.append(f'<sub><b>How it was made</b>: {p["how"]}</sub><br>')
        creator = p["creator"]
        if creator.startswith("@"):
            creator = f'<a href="https://x.com/{creator[1:]}">{creator}</a>'
        stats = f' · {p["stats"]}' if p.get("stats") else ""
        lines.append(f"<sub>{creator}{stats}</sub><br>")
        links = []
        for b in p["buttons"]:
            label = {"post": "Post"}.get(b["kind"], b["label"])
            if b["kind"] in ("play", "demo"):
                label = f"<b>{label}</b>"
            elif b["kind"] == "reproduce":
                label = "<b>↻ Reproduce</b>"
            links.append(f'<a href="{b["url"]}">{label}</a>')
            if b["kind"] == "post" and p.get("mp4"):
                links.append(f'<a href="{p["mp4"]}">▶ Watch (MP4)</a>')
        lines.append("<sub>" + " · ".join(links) + "</sub>")
        featured.append('<td width="33%" valign="top">\n'
                        + "\n".join(lines) + "\n</td>")
    featured_grid = "<table>\n" + "\n".join(
        "<tr>\n" + "\n".join(featured[i:i + 3]) + "\n</tr>"
        for i in range(0, len(featured), 3)) + "\n</table>"

    rebuild_rows = []
    for e in rebuild[:30]:
        gets = []
        if e["demo"]:
            gets.append("▶ Live demo")
        if e["code"]:
            gets.append("↻ Code")
        if e["recipe"]:
            gets.append("📖 Recipe")
        rebuild_rows.append(
            f'| [{e["title"]}]({e["post"]}) | {" · ".join(gets)} | '
            f'[@{e["author"]}](https://x.com/{e["author"]}) | {fmt(e["views"])} |'
        )

    cat_nav = " · ".join(
        f'{icon} [{name}](cases/{slug}.md)' for slug, icon, name in CATS)
    cat_table = "\n".join(
        f"| {icon} [{name}](cases/{slug}.md) | {cat_counts[slug]} |"
        for slug, icon, name in CATS)
    stack_line = " · ".join(f"{name} ({n})" for name, n in stack_counts if n)

    readme = f"""<!-- Generated by scripts/build.py from data/index.json, data/gallery.json and content/curated.md. Do not edit by hand. -->
<div align="center">

# Awesome GPT-6.3 Astra Projects

**{total:,} things people made with GPT-6.3 Astra and posted on X, {len(rebuild)} of them with code, a demo or a recipe to start from, plus 49 hand-checked picks from Reddit, GitHub, YouTube, Instagram and Threads.**<br>
Every card shows the post's own cover and links the original post, the MP4, and the code or demo when there is one.

**Graded by evidence, not likes: open it, watch it, or claim only.** ⭐ Star or 👀 Watch the repo to see new ones first.

[🔎 Explorer](https://saloni-garg.github.io/awesome-gpt-6.3-astra-projects/) · [🔥 Featured](#-featured) · [🔥 The 60 hottest](#-the-60-hottest) · [🔧 Ready to rebuild](#-ready-to-rebuild) · [🧱 By stack](#-by-stack) · [📊 What the works tell us](#-what-the-works-tell-us) · [🖐 Hand-checked picks](#hand-checked-cross-platform-picks) · [🤖 For agents](#-use-it-from-your-agent) · [Add a project](CONTRIBUTING.md)

<sub>{total:,} indexed X works by {authors:,} authors · {len(open_it)} open it · {total - len(open_it):,} watch it · numbers read from X on Dec 14, 2026 · snapshot Dec 17, 2026</sub>

<sub>{cat_nav}</sub>

</div>

<a id="top"></a>
## 🔥 Featured

Twelve hand-picked projects, every one graded **open it**: a live demo or public code exists, so every Play, Demo and Reproduce link goes to the real artifact. Covers are shown from the original post or repository address; nothing is copied into this repo.

{featured_grid}

## 🔥 The 60 hottest

Most viewed first. Views are attention, not evidence -- the grade on each card says what you can actually check.

{grid(index[:60])}

## 🔧 Ready to rebuild

**{len(rebuild)} works** come with something to start from: the author's code, a live demo, or a recipe. The most viewed:

| Work | What you get | By | Views |
|---|---|---|---:|
{chr(10).join(rebuild_rows)}

## 🧱 By stack

From the tools each post names. A work can be in more than one stack.

{stack_line}

## 📊 What the works tell us

- **{total:,}** indexed works by **{authors:,}** authors drew **{fmt(total_views)}** views in total; the median work has **{fmt(median_views)}** views.
- Attention is concentrated: the top 1% of works drew **{top1_share}%** of all views.
- **{one_prompt}** authors say their work came from one prompt or one try; **{build_time}** gave a build time in their post.
- Only **{len(open_it)} of {total:,}** works ({round(100 * len(open_it) / total)}%) link a live demo or public code. The rest are watch-it: a video and a claim. That gap is why this list grades evidence.
- The most named stacks: {", ".join(f"{name.split(' ', 1)[1]} ({n})" for name, n in sorted(stack_counts, key=lambda x: -x[1])[:3])}.

## Browse by category

| Category | Projects |
|---|---:|
{cat_table}

## Hand-checked cross-platform picks

The index above is X. These 49 picks were checked by hand across X, Reddit, GitHub, YouTube, Instagram and Threads, graded open it / watch it / claim only, with creator affiliations disclosed and creator-reported numbers labeled as such.

{curated}

## 📚 Resources: start here

| Resource | What it is |
|---|---|
| 🏛️ **[Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)** | OpenAI's launch post: what improved, native audio and video input, persistent mode, prices, and its own benchmark table. |
| 🔧 **[Codex](https://github.com/openai/codex)** | OpenAI's open-source coding agent, the tool behind most builds in this list. |
| 🗂️ **[Flowith's index](https://github.com/flowith-ai/awesome-gpt-6.3-astra)** | The CC0 X index this list builds on for covers, MP4 links and view numbers, credited with thanks. |
| 🎮 **[Awesome GPT-6.3 Astra games](https://github.com/JackChen-me/awesome-gpt-6.3-astra-games)** | A games-only list with playable links and creator prompts. |

## 🤖 Use it from your agent

Give Claude Code, Codex or any agent the whole list as data, so it can find ideas and reference cases for what you are making.

- [`data/cases.jsonl`](data/cases.jsonl) has one work per line, most viewed first: author, original post, numbers, links, grade, and how it was made when the author said.
- [`data/index.json`](data/index.json) is the same index as one JSON array. [`llms.txt`](llms.txt) indexes everything.
- The [searchable explorer](https://saloni-garg.github.io/awesome-gpt-6.3-astra-projects/) has search, category and grade filters, and sort by views. Source: [`docs/index.html`](docs/index.html).

## ✅ How a project gets in

1. The post, or the author's own reply, says GPT-6.3 Astra made it.
2. There is something to see: a video, a playable link or a repository.
3. The author is credited and the original post is linked. Covers and videos are shown from the platform's own addresses; no one's video or picture is copied into this repo.
4. Numbers carry the date they were read. Creator-reported build times, costs and one-prompt claims are labeled as the creator's, and affiliations (OpenAI staff, platform investors) are disclosed where known.
5. Grades: **open it** means a live demo or public code exists; **watch it** means a public video or post but no artifact found; **claim only** means no artifact, code or method published yet.

## 🙌 Add one, or ask us to take one down

Suggest a project with the **Submit a project** issue form, or edit `data/index.json` and open a pull request; `python3 scripts/build.py` rebuilds every page. Are you an author who wants your post out of this list? Open an issue and it comes down. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Other lists

Discovery for this list came from [Flowith's index](https://github.com/flowith-ai/awesome-gpt-6.3-astra) (CC0; covers, MP4 links and Dec 14 view numbers), [fengyiqicoder's list](https://github.com/fengyiqicoder/awesome-gpt-6.3-astra), [yamz8/awesome-astra](https://github.com/yamz8/awesome-astra), [cnych/awesome-gpt-6.3-astra](https://github.com/cnych/awesome-gpt-6.3-astra) and [JackChen-me's games list](https://github.com/JackChen-me/awesome-gpt-6.3-astra-games). Grades, affiliations and the hand-checked picks are this list's own.

## License

CC0 for the list itself. Linked projects, posts and videos belong to their creators. Not affiliated with OpenAI.
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")

    with open(ROOT / "data/cases.jsonl", "w", encoding="utf-8") as f:
        for e in index:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")

    (ROOT / "llms.txt").write_text(
        "# Awesome GPT-6.3 Astra Projects\n\n"
        f"> {total:,} indexed X works made with GPT-6.3 Astra, graded by "
        "evidence (open it / watch it / claim only), plus 49 hand-checked "
        "cross-platform picks.\n\n"
        "- [README](README.md): featured cards, 60 hottest, ready to rebuild, "
        "by stack, insights, hand-checked picks\n"
        + "".join(f"- [{name}](cases/{slug}.md): {cat_counts[slug]} works\n"
                  for slug, _, name in CATS)
        + "- [data/cases.jsonl](data/cases.jsonl): one work per line, most "
          "viewed first\n"
        "- [data/index.json](data/index.json): full index as JSON\n",
        encoding="utf-8")

    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "cases.json").write_text(
        json.dumps(index, ensure_ascii=False), encoding="utf-8")
    (docs / "index.html").write_text(EXPLORER, encoding="utf-8")
    print(f"{total} entries, {len(open_it)} open it, {len(rebuild)} rebuild, "
          f"README {len(readme)} bytes")


EXPLORER = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome GPT-6.3 Astra Projects -- explorer</title>
<style>
body{font-family:-apple-system,Segoe UI,sans-serif;background:#0d1117;color:#e6edf3;margin:0;padding:24px}
h1{font-size:26px} .sub{color:#9198a1}
.controls{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}
input,select{background:#161b22;color:#e6edf3;border:1px solid #30363d;border-radius:8px;padding:9px 12px;font-size:15px}
#q{flex:1;min-width:220px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
.card{background:#161b22;border:1px solid #30363d;border-radius:12px;overflow:hidden}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;background:#21262d}
.card .body{padding:12px 14px}
.card b a{color:#e6edf3;text-decoration:none}
.tag{display:inline-block;background:#21262d;border-radius:20px;padding:2px 9px;font-size:12px;margin:6px 4px 0 0}
.how,.meta{color:#9198a1;font-size:13px;margin-top:8px}
.links{margin-top:10px;font-size:14px}.links a{color:#4493f8;text-decoration:none;margin-right:12px}
</style></head><body>
<h1>Awesome GPT-6.3 Astra Projects</h1>
<div class="sub" id="count">Loading...</div>
<div class="controls">
<input id="q" type="search" placeholder="Search title, author, stack, how it was made...">
<select id="cat"><option value="">All categories</option></select>
<select id="grade"><option value="">All grades</option><option>open it</option><option>watch it</option></select>
<select id="sort"><option value="views">Most viewed</option><option value="likes">Most liked</option><option value="new">Newest post</option></select>
</div>
<div class="grid" id="grid"></div>
<script>
let data=[];
const fmt=n=>n>=1e6?(n/1e6).toFixed(2).replace(/0+$/,'').replace(/\\.$/,'')+'M':n>=1e3?(n/1e3).toFixed(1).replace(/\\.0$/,'')+'K':n;
fetch('cases.json').then(r=>r.json()).then(d=>{
  data=d;
  const cats=[...new Set(d.map(e=>e.category))];
  document.getElementById('cat').innerHTML='<option value="">All categories</option>'+cats.map(c=>`<option>${c}</option>`).join('');
  render();
});
function render(){
  const q=document.getElementById('q').value.toLowerCase();
  const cat=document.getElementById('cat').value;
  const grade=document.getElementById('grade').value;
  const sort=document.getElementById('sort').value;
  let rows=data.filter(e=>(!cat||e.category===cat)&&(!grade||e.grade===grade)&&
    (!q||(e.title+' '+e.author+' '+e.how+' '+e.category).toLowerCase().includes(q)));
  rows.sort((a,b)=>sort==='new'?b.id-a.id:b[sort]-a[sort]);
  document.getElementById('count').textContent=rows.length.toLocaleString()+' works · graded by evidence: open it, watch it, claim only';
  document.getElementById('grid').innerHTML=rows.slice(0,300).map(e=>`
   <div class="card"><a href="${e.post}"><img loading="lazy" src="${e.cover}" alt=""></a>
   <div class="body"><b><a href="${e.post}">${e.title}</a></b><br>
   ${e.tags.map(t=>`<span class="tag">${t}</span>`).join('')}<span class="tag">${e.grade==='open it'?'● Open it':'◐ Watch it'}</span>
   ${e.how?`<div class="how"><b>How it was made</b>: ${e.how}</div>`:''}
   <div class="meta">@${e.author} · ${fmt(e.views)} views · ${fmt(e.likes)} likes · ${e.date}</div>
   <div class="links"><a href="${e.post}">Post</a>${e.mp4?`<a href="${e.mp4}">▶ Watch (MP4)</a>`:''}${e.demo?`<a href="${e.demo}"><b>▶ Demo</b></a>`:''}${e.code?`<a href="${e.code}"><b>↻ Code</b></a>`:''}${e.recipe?`<a href="${e.recipe}">📖 Recipe</a>`:''}</div>
   </div></div>`).join('');
}
for(const id of ['q','cat','grade','sort'])document.getElementById(id).addEventListener('input',render);
</script></body></html>
"""

if __name__ == "__main__":
    main()
