"""Recompute every figure the pages print, from the data file and the built HTML (a second path from build.py's templates).

    python3 _src/check_figures.py        exit 1 on any mismatch
"""
import html
import json
import pathlib
import re
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
FL = json.loads((ROOT / "_src" / "data" / "flavours.json").read_text(encoding="utf-8"))["flavours"]
text = lambda p: html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", (SITE / p).read_text(encoding="utf-8"))))
raw = lambda p: (SITE / p).read_text(encoding="utf-8")
rows = []


def chk(name, printed, actual):
    rows.append((name, str(printed), str(actual), "match" if str(printed) == str(actual) else "MISMATCH"))


home = raw("index.html")
tiles = re.findall(r'<a class="tile" href="([^"]+)\.html".*?<span class="t-name">(.*?)</span>\s*<span class="t-fig"><span class="n">(\d+)</span>.*?aria-label="Cursedness (\d+) out of 10', home, re.S)
chk("home: tiles", len(tiles), len(FL))
for (slug, name, fish, cur), f in zip(tiles, FL):
    chk(f"home tile {f['name']}: fish", fish, f["fish"])
    chk(f"home tile {f['name']}: cursed", cur, f["cursed"])
t = text("index.html")
NUM = {w: str(i) for i, w in enumerate("no one two three four five six seven eight nine ten".split())}
m = re.search(r"(\w+) flavours, (\w+) fish between them, (\w+) flavours with none", t)
m = type("M", (), {"group": lambda self, i, _m=m: NUM[_m.group(i).lower()]})()
chk("home: flavours", m.group(1), len(FL))
chk("home: fish total", m.group(2), sum(f["fish"] for f in FL))
chk("home: flavours with no fish", m.group(3), sum(1 for f in FL if f["fish"] == 0))
top, bot = max(FL, key=lambda f: f["cursed"]), min(FL, key=lambda f: f["cursed"])
m = re.search(r"(.+?) scores (\d+) out of 10; (.+?) scores (\d+)\. The scores", t.split("from most to least cursed")[1])
chk("home ranking: top", (m.group(1).strip(), m.group(2)), (top["name"], str(top["cursed"])))
chk("home ranking: bottom", (m.group(3), m.group(4)), (bot["name"], str(bot["cursed"])))
order = re.findall(r'<li><a href="[^"]+\.html"[^>]*><span class="r-name">(.*?)</span>', home)
chk("home ranking: order", ",".join(order), ",".join(f["name"] for f in sorted(FL, key=lambda f: -f["cursed"])))
for i, f in enumerate(FL):
    p = raw(f"{f['id']}.html")
    chk(f"{f['name']}: fish", re.search(r'<dt>Fish in the tub</dt><dd><span class="n">(\d+)</span>', p).group(1), f["fish"])
    chk(f"{f['name']}: cursed number", re.search(r'<span class="n">(\d+)</span><span class="small"> out of 10', p).group(1), f["cursed"])
    chk(f"{f['name']}: lit meter cells", len(re.findall(r'class="cell on"', p)), f["cursed"])
    chk(f"{f['name']}: position", re.search(r"Flavour (\d+) of (\d+)", p).groups(), (str(i + 1), str(len(FL))))
    chk(f"{f['name']}: pair link exists", (SITE / (f["pair"] + ".html")).exists(), True)
sm = raw("sitemap.xml")
chk("sitemap: pages", len(re.findall("<loc>", sm)), 2 + len(FL))
png = (SITE / "og.png").read_bytes()
chk("og.png: size", struct.unpack(">II", png[16:24]), (1200, 630))
for r in rows:
    print(" | ".join(r))
bad = sum(r[3] != "match" for r in rows)
print(f"{len(rows)} checks, {bad} mismatches")
sys.exit(1 if bad else 0)
