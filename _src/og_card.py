"""Draw site/og.png (1200 x 630) from the same tubs the site uses: python3 _src/og_card.py (needs Playwright for Python or Node)."""
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build

W, H = 1200, 630
tubs = "".join(f'<div class="t" style="--hue:{f["hex"]}">{build.glyph(f, 150)}<b>{build.e(f["name"])}</b></div>' for f in build.FL)
html = f"""<!doctype html><meta charset="utf-8"><style>
*{{box-sizing:border-box}}body{{margin:0;width:{W}px;height:{H}px;background:{build.GROUND};color:{build.INK};font:400 28px/1.2 system-ui,Arial,sans-serif;position:relative;overflow:hidden}}
.top{{position:absolute;left:64px;top:52px}}h1{{margin:0;font:900 108px/.95 system-ui,Arial,sans-serif;text-transform:uppercase;letter-spacing:-2px}}
p{{margin:14px 0 0;font-size:30px;color:{build.MUTED}}}.row{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between}}
.t{{width:168px;display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 4px 14px;background:#0E3045;border:4px solid var(--hue);border-radius:18px}}
.t b{{font-size:21px;text-align:center;line-height:1.1}}.stamp{{position:absolute;right:64px;top:62px;border:5px solid {build.SIGNAL};color:{build.SIGNAL};padding:10px 20px;border-radius:12px;font:900 30px/1 system-ui,Arial,sans-serif;text-transform:uppercase;letter-spacing:2px;transform:rotate(4deg)}}
</style><div class="top"><h1>Fish Ice<br>Cream</h1><p>Six fictional flavours. Not for sale.</p></div><div class="stamp">Do not eat</div><div class="row">{tubs}</div>"""
tmp = pathlib.Path(__file__).resolve().parent / "og.html"
tmp.write_text(html, encoding="utf-8")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://{tmp}');await p.screenshot({{path:'{build.OUT}/og.png'}});await b.close()}})();"""
js_path = pathlib.Path("/tmp/fish_og.cjs")
js_path.write_text(js)
import os
env = dict(os.environ)
root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
env["NODE_PATH"] = root
subprocess.run(["node", str(js_path)], check=True, env=env)
print("wrote site/og.png")
