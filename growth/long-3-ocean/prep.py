#!/usr/bin/env python3
"""src/<key>.jpg -> img/F_<key>.jpg (3840x2160): cover crop when large enough, otherwise the photo
contained on a blurred, darkened copy of itself. Then records which images exist in timeline.json['has']."""
import os, json
from PIL import Image, ImageFilter, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('img', exist_ok=True)
has = {}
for f in sorted(os.listdir('src')):
    k = f.rsplit('.', 1)[0]
    try: im = Image.open(f'src/{f}').convert('RGB')
    except Exception: print('bad', f); continue
    out = f'img/F_{k}.jpg'
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(f'src/{f}'):
        if im.width >= 1900 and abs(im.width / im.height - 16 / 9) < 0.35:
            o = ImageOps.fit(im, (3840, 2160), Image.LANCZOS)
            o = o.filter(ImageFilter.UnsharpMask(radius=2, percent=40, threshold=2))
        else:
            bg = ImageOps.fit(im, (384, 216), Image.LANCZOS).filter(ImageFilter.GaussianBlur(10)).resize((3840, 2160), Image.LANCZOS)
            o = Image.blend(bg, Image.new('RGB', bg.size), 0.45)
            s = min(3840 / im.width, 2000 / im.height, 2.2)
            fg = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
            o.paste(fg, ((3840 - fg.width) // 2, (2160 - fg.height) // 2))
        o.save(out, quality=90)
    has[k] = 1
tl = json.load(open('timeline.json')); tl['has'] = has; tl['snd'] = {f.rsplit('.',1)[0]: 1 for f in os.listdir('sounds')} if os.path.isdir('sounds') else {}; json.dump(tl, open('timeline.json', 'w'), ensure_ascii=False, indent=0)
print('images', sorted(has))
