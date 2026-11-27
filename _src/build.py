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

def sparkle(x, y, s=1.0, c="#F3EEE2"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -7 L1.8 -1.8 L7 0 L1.8 1.8 L0 7 L-1.8 1.8 L-7 0 L-1.8 -1.8Z" fill="{c}" opacity=".92"/>'


def _fish(c, ink, tail_up=True):
    return (f'<path d="M30 46 C42 24 74 20 92 34 L104 24 L102 44 L106 60 L92 52 C74 66 46 64 30 46Z" fill="{c}"/>'
            f'<path d="M56 24 L64 10 L72 26Z" fill="{c}"/><circle cx="44" cy="42" r="3" fill="{ink}"/>'
            f'<path d="M60 31 C62 40 62 48 60 57" stroke="{ink}" stroke-width="2" fill="none" opacity=".5"/>')


def _thing(shape, c, ink):
    """The object in the scoop, each drawn differently: a leaping salmon, a diving tuna, a spiky urchin on top,
    roe rolling down the side, a nori sail on a stick, and one cod far too big."""
    if shape == "salmon":
        return (f'<g transform="translate(58 30) rotate(-38) translate(-60 -42)">{_fish(c, ink)}</g>'
                f'<circle cx="22" cy="28" r="3.4" fill="{c}"/><circle cx="30" cy="14" r="2.4" fill="{c}"/><circle cx="100" cy="46" r="2.8" fill="{c}"/>')
    if shape == "tuna":
        return f'<g transform="translate(62 34) rotate(72) scale(1.08) translate(-60 -42)">{_fish(c, ink)}</g>'
    if shape == "uni":
        spikes = "".join(f'<line x1="60" y1="24" x2="{60 + 27 * math.cos(a):.1f}" y2="{24 + 27 * math.sin(a):.1f}" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/>'
                         for a in [i * math.pi / 9 for i in range(18)])
        return spikes + f'<circle cx="60" cy="24" r="14" fill="{c}"/><circle cx="60" cy="24" r="5" fill="{ink}" opacity=".55"/>'
    if shape == "roe":
        pts = [(48, 28), (60, 20), (72, 28), (54, 38), (68, 38), (36, 46), (30, 58), (88, 48), (94, 60), (60, 50)]
        return "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/><circle cx="{x - 2.4}" cy="{y - 2.4}" r="2.2" fill="#F3EEE2" opacity=".8"/>' for x, y in pts)
    if shape == "nori":
        flag = f'<path d="M64 4 L102 14 L96 40 L62 32Z" fill="{c}"/>'
        lines = "".join(f'<line x1="{66 + i}" y1="{9 + i * 7}" x2="{100 - i}" y2="{18 + i * 7}" stroke="{ink}" stroke-width="1.6" opacity=".45"/>' for i in range(3))
        return f'<line x1="60" y1="60" x2="63" y2="2" stroke="#F3EEE2" stroke-width="3.4" stroke-linecap="round"/>' + flag + lines
    if shape == "cod":
        return (f'<g transform="translate(60 34) rotate(-14) scale(1.42) translate(-60 -44)"><path d="M32 44 C44 26 72 22 90 36 L102 26 L100 44 L104 58 L90 50 C72 64 46 62 32 44Z" fill="{c}"/>'
                f'<circle cx="44" cy="40" r="2.8" fill="{GROUND}"/><path d="M36 50 L28 62" stroke="{c}" stroke-width="3" stroke-linecap="round"/></g>')
    raise ValueError(shape)


def _vessel(kind, hx, ink, scoop):
    """What the ice cream is served in: a different object for each flavour, drawn under the scoop (y 60 to 116)."""
    hi, lo, dk = mix(hx, "#FFFFFF", .3), mix(hx, "#000000", .22), mix(hx, "#000000", .38)
    scales = "".join(f'<path d="M{36 + i * 10} 101 a5 5 0 0 1 10 0" stroke="{hx}" stroke-width="1.8" fill="none"/>' for i in range(5))
    if kind == "tub":
        return (f'<rect x="14" y="62" width="92" height="12" rx="5" fill="{dk}"/><path d="M18 72 L102 72 L94 114 L26 114Z" fill="{hx}"/>'
                f'<path d="M24 72 L38 72 L34 114 L28 114Z" fill="{hi}" opacity=".5"/><path d="M88 72 L102 72 L94 114 L82 114Z" fill="{lo}" opacity=".55"/>'
                f'<rect x="30" y="82" width="60" height="22" rx="4" fill="{ink}" opacity=".9"/><rect x="35" y="86" width="34" height="3.6" rx="1.8" fill="{hx}"/>{scales}')
    if kind == "cone":
        grid = "".join(f'<path d="M{34 + i * 12} 62 L60 116" stroke="{dk}" stroke-width="1.6" opacity=".7"/>' for i in range(5)) + "".join(f'<path d="M{34 + i * 5} {70 + i * 11} L{86 - i * 5} {70 + i * 11}" stroke="{dk}" stroke-width="1.6" opacity=".7"/>' for i in range(4))
        return f'<path d="M30 62 L90 62 L60 120Z" fill="{hx}"/>' + grid + f'<path d="M30 62 L40 62 L60 120Z" fill="{hi}" opacity=".35"/>'
    if kind == "bowl":
        return (f'<path d="M12 66 Q60 136 108 66Z" fill="{hx}"/><path d="M20 70 Q30 94 46 106" stroke="{hi}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".55"/>'
                f'<ellipse cx="60" cy="66" rx="48" ry="6" fill="{dk}"/><path d="M30 86 Q60 110 90 86" stroke="{ink}" stroke-width="3" fill="none" opacity=".7"/>'
                + "".join(f'<circle cx="{40 + i * 10}" cy="{94 + (4 if i in (1, 2) else 0) - (2 if i in (0, 4) else 0)}" r="2" fill="{ink}" opacity=".6"/>' for i in range(5)))
    if kind == "jar":
        return (f'<rect x="24" y="64" width="72" height="50" rx="9" fill="{hx}" opacity=".9"/><rect x="24" y="64" width="72" height="50" rx="9" fill="none" stroke="{hx}" stroke-width="3"/>'
                f'<rect x="20" y="60" width="80" height="12" rx="4" fill="{dk}"/><rect x="30" y="76" width="9" height="34" rx="4.5" fill="#F3EEE2" opacity=".5"/>'
                f'<rect x="44" y="84" width="46" height="18" rx="3" fill="{ink}" opacity=".9"/><rect x="48" y="88" width="26" height="3.4" rx="1.7" fill="{hx}"/>'
                + "".join(f'<circle cx="{52 + i * 8}" cy="97" r="2.6" fill="{hx}"/>' for i in range(5)))
    if kind == "maki":
        return (f'<rect x="26" y="62" width="68" height="52" rx="12" fill="{dk}"/><rect x="26" y="62" width="68" height="52" rx="12" fill="{hx}" opacity=".35"/>'
                f'<ellipse cx="60" cy="63" rx="34" ry="7" fill="#F3EEE2"/>' + "".join(f'<circle cx="{44 + i * 8}" cy="{62 + (i % 2) * 3}" r="1.6" fill="{ink}" opacity=".35"/>' for i in range(5))
                + f'<path d="M26 82 Q60 90 94 82" stroke="{hi}" stroke-width="2" fill="none" opacity=".6"/><path d="M26 96 Q60 104 94 96" stroke="{hi}" stroke-width="2" fill="none" opacity=".6"/>')
    if kind == "tin":
        return (f'<rect x="10" y="74" width="100" height="38" rx="10" fill="{hx}"/><rect x="10" y="70" width="100" height="10" rx="5" fill="{dk}"/>'
                f'<rect x="16" y="82" width="12" height="26" rx="5" fill="{hi}" opacity=".5"/><rect x="92" y="82" width="12" height="26" rx="5" fill="{lo}" opacity=".5"/>'
                f'<rect x="32" y="88" width="56" height="18" rx="3" fill="{ink}" opacity=".9"/><rect x="37" y="92" width="30" height="3.4" rx="1.7" fill="{hx}"/>'
                f'<circle cx="100" cy="68" r="7" fill="none" stroke="{dk}" stroke-width="3"/>' + "".join(f'<path d="M{38 + i * 10} 102 a5 5 0 0 1 10 0" stroke="{hx}" stroke-width="1.6" fill="none"/>' for i in range(4)))
    raise ValueError(kind)


SPARKLES = {"salmon": ((12, 22, .9), (112, 34, .7)), "tuna": ((10, 26, .9), (112, 60, .7)), "uni": ((14, 18, .9), (112, 24, .8)), "roe": ((12, 24, .9), (112, 32, .7)),
            "nori": ((14, 26, .9), (114, 52, .7)), "cod": ((12, 20, .8),)}


def glyph(f, size=120, label=None):
    """One serving with its scoop, 128 x 136 viewBox (headroom for what sticks out). Decorative unless `label` is given."""
    hx = f["hex"]
    scoop = "#F3EEE2"
    ink = GROUND
    rip = "#BDB39C" if f["shape"] == "cod" else hx
    aria = f'role="img" aria-label="{e(label)}"' if label else 'aria-hidden="true" focusable="false"'
    body = (f'<ellipse cx="60" cy="116" rx="44" ry="3.6" fill="#000" opacity=".28"/>'
            f'<circle cx="60" cy="42" r="28" fill="{scoop}"/>'
            f'<path d="M36 40 Q48 30 60 40 T86 38" stroke="{rip}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".9"/>'
            f'<path d="M34 51 Q47 43 60 51 T88 49" stroke="{rip}" stroke-width="4.4" stroke-linecap="round" fill="none" opacity=".75"/>'
            f'<g stroke="{GROUND}" stroke-width="2.2" stroke-linejoin="round">{_thing(f["shape"], hx, ink)}</g>'
            f'{_vessel(f["vessel"], hx, ink, scoop)}'
            f'<g fill="{scoop}"><rect x="29" y="53" width="62" height="9"/><circle cx="31" cy="59" r="8"/><circle cx="45" cy="63" r="8"/><circle cx="60" cy="65" r="8"/><circle cx="75" cy="63" r="8"/><circle cx="89" cy="59" r="8"/>'
            f'<rect x="38" y="62" width="7" height="14" rx="3.5"/><rect x="73" y="64" width="7" height="10" rx="3.5"/></g>'
            + "".join(sparkle(x, y, s) for x, y, s in SPARKLES[f["shape"]]))
    h = round(size * 136 / 128)
    return f'<svg class="glyph" viewBox="-4 -16 128 136" width="{size}" height="{h}" {aria}>{body}</svg>'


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
<meta property="og:image:alt" content="Six servings of ice cream in a row (a tub, a cone, a bowl, a jar, a sushi roll and a tin), each with something from the sea stuck in the scoop: salmon, tuna, sea urchin, salmon roe, nori and cod. Text: Fish Ice Cream, not for sale.">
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
  <p class="hero-stamp" aria-hidden="true">Do not eat</p>
  <div class="wrap">
    <p class="kicker">A fictional ice cream</p>
    <h1>Fish Ice Cream</h1>
    <p class="lede">Six flavours, each with something from the sea in it. None of them exist. Pick a flavour.</p>
    <ul class="poster" aria-label="The six flavours">{tiles}</ul>
    <p class="poster-note">Every number here is invented: the fish in each one, and the score out of 10 for how cursed the site's author finds the flavour. {WORDS[len(FL)].capitalize()} flavours, {WORDS[total_fish]} fish between them, {WORDS[len(zero)]} flavours with none.</p>
  </div>
</section>
<section class="wrap block" aria-labelledby="rank-h">
  <h2 id="rank-h">The menu, from most to least cursed</h2>
  <p class="take">{ranked[0]["name"]} scores {ranked[0]["cursed"]} out of 10; {ranked[-1]["name"]} scores {ranked[-1]["cursed"]}. The scores are the site author's opinion, not a survey, and nobody has tasted any of them.</p>
  <ol class="rank">{chart}</ol>
</section>
<section class="wrap block" aria-labelledby="real-h">
  <h2 id="real-h">What is real and what is not</h2>
  <p>The flavours, the servings and the scores are invented, and the pictures are drawings made for this site. A few things on it are true: a sea urchin is not a fish; uni is the Japanese name for sea urchin; nori is usually made from red algae; ikura is salmon roe. <a href="about.html">The about page</a> lists each one and where it comes from.</p>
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
    <div class="f-art">{glyph(f, 320, label=f"A {f['vessel']} of {f['name']} ice cream: a cream scoop on top with {f['shape'] if f['shape'] not in ('roe', 'nori', 'uni') else {'roe': 'a heap of orange salmon roe', 'nori': 'a torn sheet of nori', 'uni': 'a spiky sea urchin'}[f['shape']]} stuck in it, drawn in {f['name'].split()[0].lower()} colours. Drawing, not a photograph.")}</div>
    <div class="f-text">
      <p class="kicker">Flavour {i + 1} of {len(FL)} · fictional</p>
      <h1>{e(f["name"])}</h1>
      <p class="tag">{e(f["tag"])}</p>
      {paras}
      <dl class="facts">
        <div><dt>Fish inside</dt><dd><span class="n">{f["fish"]}</span> <span class="small">{fishline}</span></dd></div>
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
                  f"{f['name']}: {f['tag']} Fictional flavour {i + 1} of {len(FL)}: {f['fish']} fish inside, cursedness {f['cursed']} out of 10. Not for sale, do not eat.", body,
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
  <p>Fish Ice Cream is a joke. The flavours, the servings, the fish counts and the cursedness scores are invented; the pictures are drawings made for this site, not photographs of food. No product exists, nothing is for sale, and nobody is asking you to eat anything.</p>
  <p><strong>Do not eat it.</strong> If you do make something like it, check for fish and dairy allergies first: each flavour page lists what it says is in the tub.</p>
  <h2 id="true">What is true on this site</h2>
  <p>Four plain facts, each with where it comes from:</p>
  <ul class="plain">{facts}</ul>
  <h2 id="colour">Where the colours come from</h2>
  <p>{e(D["palette_source"])}</p>
  <ul class="swatches">{sw}</ul>
  <p>The closest pair of hues on the site is {de_min:.0f} apart (CIE76), and the wasabi-green signal colour used for warnings is held back for that one job. Every colour sits on the same deep-water ground, and a flavour page tints that ground with its own colour. The site has one dark colour scheme.</p>
  <h2 id="made">How it is made</h2>
  <p>It is a static site: no framework and nothing to install. <code>_src/build.py</code> draws every serving as inline SVG from <code>_src/data/flavours.json</code> and checks its own links, contrast and figures; <code>_src/check_figures.py</code> recomputes the numbers a second way. Code is MIT. Made by SolutionsAsService.</p>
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
