#!/usr/bin/env python3
"""Pre-publish gate for every Short/Reel/TikTok (rules from reports/ليش الشورتس الأخيرة ما جابت مشاهدات.md).
usage: python3 qa_short.py video.mp4 [--platform ig|tt|yt]
Exit code 1 if any hard rule fails. Prints one line per rule."""
import subprocess, sys, re, json, os
import numpy as np
from PIL import Image

def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)
def frame(path, t, w=270):
    out = '/tmp/qa_f.png'; sh(f'ffmpeg -y -loglevel error -ss {t} -i "{path}" -frames:v 1 -vf scale={w}:-2 {out}')
    return np.asarray(Image.open(out).convert('L'), dtype=np.float32)

def main():
    path = sys.argv[1]; plat = sys.argv[sys.argv.index('--platform') + 1] if '--platform' in sys.argv else 'ig'
    res, fail = [], False
    def rule(ok, hard, name, detail):
        nonlocal fail
        res.append(('PASS' if ok else ('FAIL' if hard else 'WARN'), name, detail)); fail |= (not ok and hard)
    pr = json.loads(sh(f'ffprobe -v error -show_entries stream=width,height,codec_type:format=duration -of json "{path}"').stdout)
    v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; dur = float(pr['format']['duration'])
    rule(v['height'] > v['width'], True, 'vertical 9:16', f"{v['width']}x{v['height']}")
    lim = {'ig': (15, 40, 60), 'tt': (12, 26, 30), 'yt': (15, 45, 60)}[plat]
    rule(lim[0] <= dur <= lim[2], True, f'length for {plat} max {lim[2]} s', f'{dur:.1f} s')
    rule(dur <= lim[1], False, f'ideal length for {plat} {lim[0]}-{lim[1]} s', f'{dur:.1f} s')
    # 1. frame 0 must already carry the promise: not an empty/plain frame (edge density) and not fading in
    f0 = frame(path, 0); gy, gx = np.gradient(f0); edges = float((np.hypot(gx, gy) > 40).mean())
    rule(edges > 0.015, True, 'frame 0 has visible text/picture (no empty or fade-in start)', f'edge density {edges:.3f}')
    f1 = frame(path, 1.0); diff = float(np.abs(f0 - f1).mean())
    rule(f0.mean() > 25, True, 'frame 0 not black', f'mean luma {f0.mean():.0f}')
    # 2. sound must start at once
    sil = sh(f'ffmpeg -hide_banner -i "{path}" -af silencedetect=noise=-40dB:d=0.25 -t 3 -f null -').stderr
    m = re.search(r'silence_start: ([\d.]+)\D+silence_end: ([\d.]+)', sil)
    onset = float(m.group(2)) if m and float(m.group(1)) < 0.05 else 0.0
    rule(onset <= 0.4, True, 'sound starts within 0.4 s', f'first sound at {onset:.2f} s')
    # 3. loudness
    lo = sh(f'ffmpeg -hide_banner -i "{path}" -af ebur128 -f null -').stderr; I = re.findall(r'I:\s+(-?[\d.]+) LUFS', lo)
    I = float(I[-1]) if I else -99
    rule(-16.5 <= I <= -11.5, True, 'loudness about -14 LUFS', f'{I:.1f} LUFS')
    # 4. something changes in the first 3 s (no static opening)
    f3 = frame(path, 2.5); ch = float(np.abs(f0 - f3).mean())
    rule(ch > 4, False, 'picture changes in first 3 s', f'mean change {ch:.1f}')
    # 5. true peak (ffmpeg-skill showed -0.8 dBTP slips past the LUFS check)
    tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', sh(f'ffmpeg -hide_banner -i "{path}" -af ebur128=peak=true -f null -').stderr)
    tp = float(tp[-1]) if tp else 0.0
    rule(tp <= -1.0, True, 'true peak <= -1 dBTP', f'{tp:.1f} dBTP (fix: ffmpeg-skill loudness.py --target -14 --tp -1)')
    for s, n, d in res: print(f'{s:4}  {n}: {d}')
    print('MANUAL: payoff word by 5 s · text out of top 14% / bottom 25% / right 12% · ending asks to save/send (never "watch on YouTube") · no part-1/part-2 split · no carousel/long video in Reels')
    sys.exit(1 if fail else 0)

if __name__ == '__main__': main()
