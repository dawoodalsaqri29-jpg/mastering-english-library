#!/usr/bin/env python3
"""1280x720 thumbnail: S32 (Wren lit by his lantern, right; eyes in the dark, left) + 'THE LAST FLAME'."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
import glob
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
G = "/home/claude/igpush/growth/fonts"
img = f"{ROOT}/img/S32.png"
html = f"""<!doctype html><html><head><meta charset='utf-8'><style>
@font-face{{font-family:Inter;src:url("file://{G}/Inter%5Bopsz,wght%5D.ttf")}}
@font-face{{font-family:Cairo;src:url("file://{G}/Cairo%5Bslnt,wght%5D.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1280px;height:720px;overflow:hidden;background:#000;font-family:Inter}}
.bg{{position:absolute;inset:0;background:url(file://{img}) 75% 100%/110% auto no-repeat;filter:contrast(1.12) saturate(1.15) brightness(1.05)}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.72) 0%,rgba(0,0,0,.45) 38%,rgba(0,0,0,0) 60%),
 linear-gradient(0deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 45%)}}
.glow{{position:absolute;right:330px;bottom:-60px;width:420px;height:360px;background:radial-gradient(closest-side,rgba(255,170,60,.28),transparent);mix-blend-mode:screen}}
.t{{position:absolute;left:52px;bottom:70px;width:700px;color:#fff;font-weight:900;line-height:.9;letter-spacing:-.01em}}
.t .a{{font-size:118px;color:#fff;-webkit-text-stroke:3px #120a02;text-shadow:0 6px 0 #120a02,0 10px 30px rgba(0,0,0,.9)}}
.t .b{{font-size:178px;background:linear-gradient(180deg,#fff2c4 0%,#ffc35a 45%,#ff8a1f 100%);-webkit-background-clip:text;color:transparent;
 -webkit-text-stroke:3px #1a0c02;filter:drop-shadow(0 8px 0 #1a0c02) drop-shadow(0 0 28px rgba(255,140,30,.55))}}
.tag{{position:absolute;left:56px;top:40px;background:#ffc35a;color:#140a00;font-weight:800;font-size:30px;padding:8px 18px;border-radius:10px;letter-spacing:.02em}}
.ar{{position:absolute;left:56px;bottom:26px;font-family:Cairo;font-weight:800;font-size:40px;color:#ffd98a;direction:rtl;text-shadow:0 3px 10px #000}}
</style></head><body><div class="bg"></div><div class="shade"></div><div class="glow"></div>
<div class="tag">ENGLISH STORY · B1–C1</div>
<div class="t"><div class="a">THE LAST</div><div class="b">FLAME</div></div>
<div class="ar">حارس الشعلة الأخيرة</div></body></html>"""
hp = f"{ROOT}/work/thumb.html"; open(hp, "w").write(html)
exe = (sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome")) or [None])[-1]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
    pg.screenshot(path=f"{ROOT}/final/thumbnail.png"); b.close()
from PIL import Image
im = Image.open(f"{ROOT}/final/thumbnail.png")
im.resize((168, 94), Image.LANCZOS).resize((336, 188), Image.NEAREST).save(f"{ROOT}/work/thumb_small.png")
print(im.size)
