#!/usr/bin/env python3
"""src/*.jpg -> img/P_<k>.jpg (half-screen panel 1920x2160) and img/F_<k>.jpg (full 3840x2160).
Low-res images: full version = sharp image contained on a blurred copy (no ugly 3x upscale)."""
import os
from PIL import Image, ImageFilter, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CROP = {'M1': (2700, 150, 5600, 2400)}          # the dark Namib Dune face, rover kept out of frame
FOCUS = {'M2': (0.5, 0.6), 'M3': (0.5, 0.6), 'M4': (0.45, 0.6), 'O2': (0.5, 0.5), 'O3': (0.5, 0.55), 'O4': (0.3, 0.55), 'O1': (0.5, 0.5)}
def load(k):
    im = Image.open(f'src/{k}.jpg').convert('RGB')
    return im.crop(CROP[k]) if k in CROP else im
def cover(im, W, H, k):
    out = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=FOCUS.get(k, (0.5, 0.5)))
    src_w = im.width * min(1, (H / im.height) if im.width / im.height > W / H else (W / im.width))
    if im.width < W or im.height < H: out = out.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    return out
for k in ['M1', 'M2', 'M3', 'M4', 'O1', 'O2', 'O3', 'O4']:
    if not os.path.exists(f'src/{k}.jpg'): print('missing', k); continue
    try: im = load(k)
    except Exception: print('bad', k); continue
    cover(im, 1920, 2160, k).save(f'img/P_{k}.jpg', quality=92)
    if im.width >= 3000:
        cover(im, 3840, 2160, k).save(f'img/F_{k}.jpg', quality=92)
    else:   # contain on blurred background
        bg = ImageOps.fit(im, (384, 216), Image.LANCZOS).filter(ImageFilter.GaussianBlur(12)).resize((3840, 2160), Image.LANCZOS)
        bg = Image.blend(bg, Image.new('RGB', bg.size), 0.35)
        s = min(3840 / im.width, 2160 / im.height, 1.6)
        fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
        bg.paste(fg, ((3840 - fg.width) // 2, (2160 - fg.height) // 2)); bg.save(f'img/F_{k}.jpg', quality=92)
    print('ok', k, im.size)
