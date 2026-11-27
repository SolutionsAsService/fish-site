"""Build the Fish Ice Cream site into site/ from _src/data/flavours.json. Python 3, standard library only.

    python3 _src/build.py

Fails (exit 1) on: a broken internal link or #anchor, a duplicate id, invalid JSON-LD, a palette pair under
30 CIE76 apart, a hue under 3:1 on the ground, text under 4.5:1, a missing or disagreeing Shadw/Vercel file,
a relative og:image. Every figure a page prints is computed here from the data file (check_figures.py
recomputes them independently).
"""
import colorsys
import html
import json
import math
import pathlib
import re
import sys
from itertools import combinations

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"
OUT = ROOT / "site"
D = json.loads((SRC / "data" / "flavours.json").read_text(encoding="utf-8"))
FL = D["flavours"]
BY = {f["id"]: f for f in FL}
GROUND, INK, MUTED, SIGNAL = D["ground"], D["ink"], D["muted"], D["signal"]
NAME = "Fish Ice Cream"
REPO = "fish-site"
DOMAIN = f"https://{REPO}.shadw.app/"
e = html.escape


# ---------- colour maths (checked on every build)

def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def lum(h):
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    r, g, b = rgb(h)
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


def lab(h):
    r, g, b = [(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in rgb(h)]
    x, y, z = (.4124 * r + .3576 * g + .1805 * b) / .95047, .2126 * r + .7152 * g + .0722 * b, (.0193 * r + .1192 * g + .9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def delta_e(a, b):
    return math.dist(lab(a), lab(b))


def mix(a, b, t):
    ra, rb = rgb(a), rgb(b)
    return "#" + "".join(f"{round((x * (1 - t) + y * t) * 255):02X}" for x, y in zip(ra, rb))


def wash_of(hx):
    """A dark ground tinted with the flavour's own hue (same hue, low lightness), so each flavour page has its own colour."""
    h, l, sat = colorsys.rgb_to_hls(*rgb(hx))
    r, g, b = colorsys.hls_to_rgb(h, .17, min(.55, max(.25, sat * .6)))
    return "#" + "".join(f"{round(x * 255):02X}" for x in (r, g, b))


def palette_report():
    hues = {f["name"]: f["hex"] for f in FL}
    hues["Signal (wasabi)"] = SIGNAL
    rows, bad = [], []
    for (an, ah), (bn, bh) in combinations(hues.items(), 2):
        d = delta_e(ah, bh)
        rows.append((an, bn, d))
        if d < 30:
            bad.append(f"ΔE {an} / {bn} = {d:.1f} < 30")
    for n, h in hues.items():
        if contrast(h, GROUND) < 3:
            bad.append(f"{n} {h} on ground = {contrast(h, GROUND):.2f} < 3")
    for n, h in (("ink", INK), ("muted", MUTED)):
        if contrast(h, GROUND) < 4.5:
            bad.append(f"{n} on ground = {contrast(h, GROUND):.2f} < 4.5")
    for f in FL:  # the hue as a mark on every surface it sits on: the ground, the hero, the tile, and its own wash
        for sn, sv in (("ground", GROUND), ("hero", "#061821"), ("tile", "#0E3045"), ("page wash", wash_of(f["hex"]))):
            if contrast(f["hex"], sv) < 3:
                bad.append(f"{f['name']} hue on {sn} {sv} = {contrast(f['hex'], sv):.2f} < 3")
    for f in FL:  # text on each flavour's own wash
        wash = wash_of(f["hex"])
        for n, h in (("ink", INK), ("muted", MUTED), ("signal", SIGNAL)):
            if contrast(h, wash) < 4.5:
                bad.append(f"{n} on {f['name']} wash {wash} = {contrast(h, wash):.2f} < 4.5")
        if contrast(f["hex"], wash) < 3:
            bad.append(f"{f['name']} hue on its own wash = {contrast(f['hex'], wash):.2f} < 3")
    return rows, bad


# ---------- glyphs: one tub per flavour, a different thing stuck in the scoop

def thing(shape, hx, ink):
    """The object stuck in the scoop, drawn in the flavour colour on a cream scoop. Origin: scoop centre (60, 42)."""
    c = hx
    return f'<g stroke="{GROUND}" stroke-width="2.2" stroke-linejoin="round">{_thing(shape, c, ink)}</g>'


def _thing(shape, c, ink):
    if shape == "salmon":
        return (f'<path d="M34 50 C44 30 70 24 90 32 L100 22 L98 40 L102 56 L90 48 C70 58 48 60 34 50Z" fill="{c}"/>'
                f'<circle cx="46" cy="42" r="2.6" fill="{ink}"/><path d="M62 33 C64 41 64 48 62 55" stroke="{ink}" stroke-width="2" fill="none" opacity=".55"/>')
    if shape == "tuna":
        return (f'<path d="M28 44 C40 20 76 18 92 38 L106 24 L102 44 L108 62 L92 52 C76 68 40 66 28 44Z" fill="{c}"/>'
                f'<path d="M58 22 L66 8 L72 24Z" fill="{c}"/><circle cx="42" cy="42" r="3" fill="{ink}"/>')
    if shape == "uni":
        spikes = "".join(f'<line x1="60" y1="42" x2="{60 + 30 * math.cos(a):.1f}" y2="{42 + 30 * math.sin(a):.1f}" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/>'
                         for a in [i * math.pi / 8 for i in range(16)])
        return spikes + f'<circle cx="60" cy="42" r="15" fill="{c}"/><circle cx="60" cy="42" r="5" fill="{ink}" opacity=".55"/>'
    if shape == "roe":
        pts = [(44, 48), (58, 52), (72, 48), (51, 36), (66, 36), (79, 40), (58, 24), (72, 26), (40, 36)]
        return "".join(f'<circle cx="{x}" cy="{y}" r="7.5" fill="{c}"/><circle cx="{x - 2}" cy="{y - 2}" r="2" fill="{ink}" opacity=".55"/>' for x, y in pts)
    if shape == "nori":
        sheet = f'<path d="M36 58 L48 22 L92 30 L82 64Z" fill="{c}"/>'
        lines = "".join(f'<line x1="{44 + i * 2.5}" y1="{54 - i * 8}" x2="{86 + i * 1.5}" y2="{58 - i * 8 + 0}" stroke="{ink}" stroke-width="1.6" opacity=".45"/>' for i in range(4))
        return sheet + lines
    if shape == "cod":
        return (f'<g transform="translate(60 44) rotate(-14) scale(1.32) translate(-60 -44)"><path d="M32 44 C44 26 72 22 90 36 L102 26 L100 44 L104 58 L90 50 C72 64 46 62 32 44Z" fill="{c}"/>'
                f'<circle cx="44" cy="40" r="2.8" fill="{GROUND}"/><path d="M36 50 L28 62" stroke="{c}" stroke-width="3" stroke-linecap="round"/></g>')
    raise ValueError(shape)


def glyph(f, size=120, label=None):
    """Complete tub, 120 x 120 viewBox. Decorative unless `label` is given."""
    hx = f["hex"]
    scoop = "#F3EEE2"
    fish_ink = GROUND
    aria = f'role="img" aria-label="{e(label)}"' if label else 'aria-hidden="true" focusable="false"'
    body = (f'<ellipse cx="60" cy="116" rx="42" ry="3.4" fill="#000" opacity=".25"/>'
            f'<circle cx="60" cy="42" r="30" fill="{scoop}"/>'
            f'{thing(f["shape"], hx, fish_ink)}'
            f'<rect x="14" y="62" width="92" height="12" rx="5" fill="{mix(hx, "#000000", .35)}"/>'
            f'<path d="M18 72 L102 72 L94 114 L26 114Z" fill="{hx}"/>'
            f'<rect x="30" y="84" width="60" height="18" rx="3" fill="{GROUND}" opacity=".88"/>'
            f'<rect x="34" y="89" width="26" height="3.4" rx="1.7" fill="{hx}"/><rect x="34" y="95" width="42" height="3.4" rx="1.7" fill="{hx}" opacity=".6"/>')
    return f'<svg class="glyph" viewBox="0 0 120 120" width="{size}" height="{size}" {aria}>{body}</svg>'


def meter(n, hx):
    cells = "".join(f'<span class="cell{" on" if i < n else ""}" style="--c:{hx}"></span>' for i in range(10))
    return f'<span class="meter" role="img" aria-label="Cursedness {n} out of 10 (rated by the site\'s author)">{cells}</span>'


# ---------- layout

CSS_HREF = "css/site.css"
NAV = [("index", "Flavours"), ("about", "About")]


def layout(name, title, description, body, crumb=None, wash=None, extra_ld=None, ogimage="og.png"):
    url = DOMAIN if name == "index" else DOMAIN + name + ("" if name == "404" else "")
    nav = "".join(f'<li><a href="{s}.html"{" aria-current=\"page\"" if s == name else ""}>{l}</a></li>' for s, l in NAV).replace('href="index.html"', 'href="index.html"')
    foot = "".join(f'<li><a href="{f["id"]}.html">{e(f["name"])}</a></li>' for f in FL)
    graph = [{"@type": "WebSite", "@id": DOMAIN + "#site", "url": DOMAIN, "name": NAME, "description": "A fictional ice cream with fish in it. Six invented flavours, none for sale.", "inLanguage": "en"},
             {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": description, "isPartOf": {"@id": DOMAIN + "#site"}}]
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Flavours", "item": DOMAIN},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    graph += extra_ld or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    meta = "" if name == "404" else f"""<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{ogimage}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Six ice cream tubs in a row, each with something from the sea stuck in the scoop: salmon, tuna, sea urchin, salmon roe, nori and cod. Text: Fish Ice Cream, not for sale.">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>"""
    robots = "noindex" if name == "404" else "index, follow, max-image-preview:large"
    style = f' style="--wash:{wash[0]};--hue:{wash[1]}"' if wash else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="{GROUND}">
<meta name="color-scheme" content="dark">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{meta}
<link rel="stylesheet" href="{CSS_HREF}">
</head>
<body{style}>
<a class="skip" href="#main">Skip to the content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="index.html" aria-label="Fish Ice Cream, home">{glyph(FL[0], 34)}<span>Fish Ice Cream</span></a>
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <p class="stamp"><strong>Fictional. Not for sale. Do not eat.</strong> No fish were used in the making of this website.</p>
    <nav aria-label="Flavours"><ul class="foot-nav">{foot}</ul></nav>
    <p class="fine">Code MIT. <a href="https://github.com/SolutionsAsService/fish-site">Source on GitHub</a>. <a href="about.html">About this site</a>.</p>
  </div>
</footer>
</body>
</html>
"""


WORDS = "no one two three four five six seven eight nine ten".split()


def max_fish():
    return max(f["fish"] for f in FL)


# ---------- pages

def page_index():
    total_fish = sum(f["fish"] for f in FL)
    zero = [f for f in FL if f["fish"] == 0]
    tiles = ""
    for f in FL:
        fish = f["fish"]
        label = "fish in the tub" if fish != 1 else "fish in the tub"
        tiles += f"""<li><a class="tile" href="{f["id"]}.html" style="--hue:{f["hex"]}">
  {glyph(f, 128)}
  <span class="t-name">{e(f["name"])}</span>
  <span class="t-fig"><span class="n">{fish}</span> <span class="u">fish</span></span>
  <span class="t-score">{meter(f["cursed"], f["hex"])}<span class="sc">{f["cursed"]}/10 cursed</span></span>
</a></li>"""
    ranked = sorted(FL, key=lambda f: -f["cursed"])
    chart = ""
    for f in ranked:
        chart += (f'<li><a href="{f["id"]}.html" aria-label="{e(f["name"])}, {f["cursed"]} out of 10 cursed"><span class="r-name">{e(f["name"])}</span>'
                  f'<span class="r-bar"><span style="width:{f["cursed"] * 10}%;--hue:{f["hex"]}"></span></span><span class="r-val">{f["cursed"]}</span></a></li>')
    body = f"""<section class="hero">
  <div class="wrap">
    <p class="kicker">A fictional ice cream</p>
    <h1>Fish Ice Cream</h1>
    <p class="lede">Six flavours, each with something from the sea in it. None of them exist. Open a tub.</p>
    <ul class="poster" aria-label="The six flavours">{tiles}</ul>
    <p class="poster-note">Every number here is invented: the fish in each tub, and the score out of 10 for how cursed the site's author finds the flavour. {WORDS[len(FL)].capitalize()} flavours, {WORDS[total_fish]} fish between them, {WORDS[len(zero)]} flavours with none.</p>
  </div>
</section>
<section class="wrap block" aria-labelledby="rank-h">
  <h2 id="rank-h">The menu, from most to least cursed</h2>
  <p class="take">{ranked[0]["name"]} scores {ranked[0]["cursed"]} out of 10; {ranked[-1]["name"]} scores {ranked[-1]["cursed"]}. The scores are the site author's opinion, not a survey, and nobody has tasted any of them.</p>
  <ol class="rank">{chart}</ol>
</section>
<section class="wrap block" aria-labelledby="real-h">
  <h2 id="real-h">What is real and what is not</h2>
  <p>The flavours, the tubs and the scores are invented, and the pictures are drawings made for this site. A few things on it are true: a sea urchin is not a fish; uni is the Japanese name for sea urchin; nori is usually made from red algae; ikura is salmon roe. <a href="about.html">The about page</a> lists each one and where it comes from.</p>
</section>"""
    return layout("index", "Fish Ice Cream: six fictional flavours, none for sale",
                  f"A fictional ice cream with fish in it: six invented flavours, {WORDS[total_fish]} fish between them, none for sale. Do not eat.", body)


def page_flavour(i):
    f = FL[i]
    prev, nxt = FL[i - 1], FL[(i + 1) % len(FL)]
    pair = BY[f["pair"]]
    wash = wash_of(f["hex"])
    ingr = "".join(f"<li>{e(x)}</li>" for x in f["ingredients"])
    paras = "".join(f"<p>{e(t)}</p>" for t in f["text"])
    fishline = "none whole" if f["fish"] == 0 else "whole"
    body = f"""<article class="wrap flavour">
  <p class="crumb"><a href="index.html">Flavours</a> <span aria-hidden="true">/</span> {e(f["name"])}</p>
  <div class="f-grid">
    <div class="f-art">{glyph(f, 320, label=f"A tub of {f['name']} ice cream: a cream scoop on top with {f['shape'] if f['shape'] not in ('roe', 'nori', 'uni') else {'roe': 'a heap of orange salmon roe', 'nori': 'a torn sheet of nori', 'uni': 'a spiky sea urchin'}[f['shape']]} stuck in it, drawn in {f['name'].split()[0].lower()} colours. Drawing, not a photograph.")}</div>
    <div class="f-text">
      <p class="kicker">Flavour {i + 1} of {len(FL)} · fictional</p>
      <h1>{e(f["name"])}</h1>
      <p class="tag">{e(f["tag"])}</p>
      {paras}
      <dl class="facts">
        <div><dt>Fish in the tub</dt><dd><span class="n">{f["fish"]}</span> <span class="small">{fishline}</span></dd></div>
        <div><dt>Cursedness</dt><dd>{meter(f["cursed"], f["hex"])} <span class="n">{f["cursed"]}</span><span class="small"> out of 10, rated by the site's author</span></dd></div>
      </dl>
      <h2>Ingredients</h2>
      <ul class="ingr">{ingr}</ul>
      <p class="contains"><strong>Contains:</strong> {e(f["contains"])}.</p>
      <p class="stamp-in"><strong>Not for sale. Do not eat.</strong> It is not a real product.</p>
      <p class="pair">{e(f["pairtext"])}: <a href="{pair["id"]}.html">{e(pair["name"])}</a></p>
    </div>
  </div>
  <nav class="pn" aria-label="Other flavours">
    <a href="{prev["id"]}.html" rel="prev"><span class="s">Previous</span>{e(prev["name"])}</a>
    <a href="index.html"><span class="s">All</span>Flavours</a>
    <a href="{nxt["id"]}.html" rel="next"><span class="s">Next</span>{e(nxt["name"])}</a>
  </nav>
</article>"""
    return layout(f["id"], f"{f['name']}: a fictional fish ice cream flavour · Fish Ice Cream",
                  f"{f['name']}: {f['tag']} Fictional flavour {i + 1} of {len(FL)}: {f['fish']} fish in the tub, cursedness {f['cursed']} out of 10. Not for sale, do not eat.", body,
                  crumb=f["name"], wash=(wash, f["hex"]))


FACTS = [
    ("Sea urchins are not fish.", "They belong to a group of animals (the phylum Echinodermata) that also includes starfish, sea cucumbers and sand dollars.", "Sea urchin, Wikipedia", "https://en.wikipedia.org/wiki/Sea_urchin"),
    ("Uni is the Japanese name for sea urchin.", "The Sea urchin article says: \u201cIn Japan, sea urchin is known as uni.\u201d", "Sea urchin, Wikipedia", "https://en.wikipedia.org/wiki/Sea_urchin"),
    ("Ikura is salmon roe.", "In Japan, salmon caviar is known as ikura; red caviar is the roe of salmonid fishes.", "Red caviar (Ikura), Wikipedia", "https://en.wikipedia.org/wiki/Ikura"),
    ("Nori is usually made from red algae.", "The Nori article says it is \u201cusually made from species of the red algae genus Pyropia.\u201d", "Nori, Wikipedia", "https://en.wikipedia.org/wiki/Nori"),
]


def page_about():
    rows, bad = palette_report()
    de_min = min(r[2] for r in rows)
    facts = "".join(f'<li><strong>{e(a)}</strong> {e(b)}<br><a class="src" href="{u}">Source: {e(s)}</a></li>' for a, b, s, u in FACTS)
    sw = "".join(f'<li><span class="sw" style="--hue:{f["hex"]}"></span>{e(f["name"])} <code>{f["hex"]}</code></li>' for f in FL)
    body = f"""<article class="wrap prose">
  <p class="kicker">About</p>
  <h1>Is it real? No.</h1>
  <p>Fish Ice Cream is a joke. The flavours, the tubs, the fish counts and the cursedness scores are invented; the pictures are drawings made for this site, not photographs of food. No product exists, nothing is for sale, and nobody is asking you to eat anything.</p>
  <p><strong>Do not eat it.</strong> If you do make something like it, check for fish and dairy allergies first: each flavour page lists what it says is in the tub.</p>
  <h2 id="true">What is true on this site</h2>
  <p>Four plain facts, each with where it comes from:</p>
  <ul class="plain">{facts}</ul>
  <h2 id="colour">Where the colours come from</h2>
  <p>{e(D["palette_source"])}</p>
  <ul class="swatches">{sw}</ul>
  <p>The closest pair of hues on the site is {de_min:.0f} apart (CIE76), and the wasabi-green signal colour used for warnings is held back for that one job. Every colour sits on the same deep-water ground, and a flavour page tints that ground with its own colour. The site has one dark colour scheme.</p>
  <h2 id="made">How it is made</h2>
  <p>It is a static site: no framework and nothing to install. <code>_src/build.py</code> draws every tub as inline SVG from <code>_src/data/flavours.json</code> and checks its own links, contrast and figures; <code>_src/check_figures.py</code> recomputes the numbers a second way. Code is MIT. Made by SolutionsAsService.</p>
  <p>In the text, numbers below ten are spelled out when they count things; scores and fish counts in the stats are digits.</p>
  <p><a class="src" href="https://github.com/SolutionsAsService/fish-site">Source code on GitHub</a></p>
</article>"""
    return layout("about", "About Fish Ice Cream: it is not real · Fish Ice Cream",
                  "Fish Ice Cream is a joke: the flavours, drawings and scores are invented. The four true facts on the site, where the colours come from, and how it is built.", body, crumb="About")


def page_404():
    body = """<section class="wrap prose"><p class="kicker">404</p><h1>No such flavour</h1>
<p>That page does not exist, which is the right amount of fish for it. <a href="index.html">Back to the flavours.</a></p></section>"""
    return layout("404", "Not found · Fish Ice Cream", "That page does not exist.", body)


FAVICON = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="24" fill="{GROUND}"/>{glyph(FL[0], 120).split('>', 1)[1].rsplit('</svg>', 1)[0]}</svg>"""


# ---------- checks

def check_pages(pages):
    bad = []
    names = set(pages) | {"index"}
    for n, s in pages.items():
        for href in re.findall(r'href="([^"#]+?)(?:#([^"]*))?"', s):
            target = href[0]
            if target.startswith(("http", "mailto:")) or target.endswith((".css", ".svg", ".txt", ".xml", ".png")):
                continue
            t = target.replace(".html", "")
            if t not in names:
                bad.append(f"{n}: link to missing page {target}")
        for frag in re.findall(r'href="#([^"]+)"', s):
            if f'id="{frag}"' not in s:
                bad.append(f"{n}: missing #{frag}")
        for frag_page in re.findall(r'href="([a-z-]+)\.html#([^"]+)"', s):
            tp, fr = frag_page
            if f'id="{fr}"' not in pages.get(tp, ""):
                bad.append(f"{n}: {tp}.html#{fr} missing")
        ids = re.findall(r' id="([^"]+)"', s)
        bad += [f"{n}: duplicate id {i}" for i in sorted(set(ids)) if ids.count(i) > 1]
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            json.loads(block)
        m = re.search(r'property="og:image" content="([^"]+)"', s)
        if m and not m.group(1).startswith(DOMAIN):
            bad.append(f"{n}: og:image not absolute on {DOMAIN}")
        if n != "404" and (len(re.findall(r"<h1[ >]", s)) != 1):
            bad.append(f"{n}: needs exactly one h1")
        for img in re.findall(r"<img[^>]*>", s):
            if " alt=" not in img:
                bad.append(f"{n}: img without alt")
    return bad


def check_shadw():
    bad = []
    rv, iv = ROOT / "vercel.json", OUT / "vercel.json"
    want = {"framework": None, "installCommand": "", "buildCommand": "", "outputDirectory": "site", "cleanUrls": True, "fluid": True}
    try:
        j = json.loads(rv.read_text())
        for k, v in want.items():
            if j.get(k) != v:
                bad.append(f"root vercel.json: {k} = {j.get(k)!r}, want {v!r}")
    except Exception as ex:
        bad.append(f"root vercel.json: {ex}")
    try:
        j = json.loads(iv.read_text())
        if j.get("outputDirectory") != ".":
            bad.append("site/vercel.json outputDirectory must be '.'")
        for k in ("framework", "installCommand", "buildCommand", "cleanUrls", "fluid"):
            if j.get(k) != want[k]:
                bad.append(f"site/vercel.json: {k} = {j.get(k)!r}, want {want[k]!r}")
    except Exception as ex:
        bad.append(f"site/vercel.json: {ex}")
    try:
        fj = json.loads((ROOT / "fluid.json").read_text())
        if fj.get("project") != REPO or fj.get("static_dir") != "site" or fj.get("routes") != [{"pattern": "/", "target": "static"}]:
            bad.append(f"fluid.json disagrees: {fj}")
    except Exception as ex:
        bad.append(f"fluid.json: {ex}")
    ri = (ROOT / "index.html").read_text() if (ROOT / "index.html").exists() else ""
    if "site/" not in ri or "refresh" not in ri.lower():
        bad.append("root index.html must redirect to site/")
    vi = (ROOT / ".vercelignore").read_text() if (ROOT / ".vercelignore").exists() else ""
    if "/_src/" not in vi.split() or "_src/" in [l.strip() for l in vi.splitlines() if not l.startswith("/")]:
        bad.append(".vercelignore must anchor /_src/ at the root")
    return bad


def main():
    rows, pbad = palette_report()
    pages = {"index": page_index(), "about": page_about(), "404": page_404()}
    for i, f in enumerate(FL):
        pages[f["id"]] = page_flavour(i)
    OUT.mkdir(exist_ok=True)
    for n, s in pages.items():
        s = re.sub(r"(?<=[A-Za-z])'(?=[a-z])", "\u2019", s)  # typographic apostrophes (Bringhurst R3 F1)
        pages[n] = s
        (OUT / f"{n}.html").write_text(s, encoding="utf-8")
    (OUT / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    listed = [n for n in pages if n != "404"]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "\n".join(f"  <url><loc>{DOMAIN if n == 'index' else DOMAIN + n}</loc></url>" for n in listed) + "\n</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n", encoding="utf-8")
    llms = [f"# {NAME}", "", "> A fictional ice cream with fish in it: six invented flavours, none for sale. Everything on the site is a joke except four plain facts listed on the about page, each with its source.", ""]
    for n in listed:
        t = html.unescape(re.search(r"<title>(.*?)</title>", pages[n]).group(1))
        d = html.unescape(re.search(r'<meta name="description" content="(.*?)">', pages[n]).group(1))
        llms.append(f"- [{t}]({DOMAIN if n == 'index' else DOMAIN + n}): {d}")
    (OUT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    bad = pbad + check_pages(pages) + check_shadw()
    if not (OUT / "og.png").exists():
        bad.append("site/og.png missing (run _src/og_card.cjs)")
    if bad:
        sys.exit("problems:\n  " + "\n  ".join(bad))
    print(f"built {len(pages)} pages into site/; palette min ΔE {min(r[2] for r in rows):.1f}; links, ids, JSON-LD, contrast and Shadw files checked")


if __name__ == "__main__":
    main()
