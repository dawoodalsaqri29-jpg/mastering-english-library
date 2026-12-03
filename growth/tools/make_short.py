#!/usr/bin/env python3
"""Vertical 4K Short from 16:9 sources: blurred backdrop, video band, title band, subtitles under the video.
Usage: python3 make_short.py spec.json   (spec: parts, title lines, end CTA, output)
"""
import json, os, re, subprocess, sys

import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = str(ROOT / 'growth/fonts')
CAIRO = "file://" + FONTS.replace("[","%5B").replace("]","%5D") + "/Cairo%255Bslnt,wght%255D.ttf"
INTER = "file://" + FONTS + "/Inter%255Bopsz,wght%255D.ttf"
RLE = '‫'
W, H = 2160, 3840
VY = 1180            # top of the video band
VH = 1215            # 16:9 at full width


def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)
    return r.stdout


def ts2s(t):
    h, m, s = t.split(':'); return int(h) * 3600 + int(m) * 60 + float(s)


def s2ts(t):
    t = max(0, t); return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'


GSAP = str(ROOT / 'growth/tools/vendor/gsap.min.js')
ANIM_SECS = 0.9   # title/CTA entrance length; the last frame then holds
FPS = 30
# Entrance: band drops in, each word of the first line pops up in turn, the highlight line springs in.
ANIM_JS = """
document.querySelectorAll('.t1').forEach(el=>{el.innerHTML=el.textContent.trim().split(/\\s+/).map(w=>'<span class="w">'+w+' </span>').join('')});
const tl=gsap.timeline({paused:true});
tl.from('.band',{y:-60,opacity:0,duration:.2,ease:'power3.out'})
  .from('.t1 .w',{y:80,opacity:0,scale:.7,duration:.32,ease:'back.out(2.2)',stagger:.05},'-=.1')
  .from('.t2,.en',{scale:.35,opacity:0,duration:.5,ease:'elastic.out(1,.55)',transformOrigin:'50% 50%'},'-=.3')
  .from('.pill',{scale:0,opacity:0,duration:.35,ease:'back.out(2.5)'},'-=.4');
tl.progress(1).progress(0);
window.TL=tl;
"""


def overlay_png(path, html_body):
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cairo;src:url("{CAIRO}")}}@font-face{{font-family:Inter;src:url("{INTER}")}}
body{{margin:0;width:{W}px;height:{H}px;background:transparent;position:relative;overflow:hidden}}
.band{{position:absolute;left:120px;right:120px;text-align:center;direction:rtl}}
.t1{{font:900 150px Cairo;color:#fff;line-height:1.2;text-shadow:0 10px 0 #0b1530,0 16px 40px #000a}}
.t2{{font:900 130px Cairo;color:#ffc21a;line-height:1.2;text-shadow:0 10px 0 #0b1530,0 16px 40px #000a}}
.en{{font:900 128px Inter;color:#fff;direction:ltr;text-shadow:0 10px 0 #0b1530,0 16px 40px #000a}}
.pill{{display:inline-block;background:#ffc21a;color:#0b1530;font:900 76px Cairo;padding:6px 48px;border-radius:30px}}
.w{{display:inline-block;white-space:pre}}
</style><script src="file://{GSAP}"></script></head><body>{html_body}<script>{ANIM_JS}</script></body></html>'''
    open(path + '.html', 'w').write(html)
    return path


def main(spec_path):
    S = json.load(open(spec_path))
    os.makedirs(S['work'], exist_ok=True)
    wd = S['work']
    # 1) cut + normalise each part to 1920x1080 30fps stereo 48k
    parts = []
    for i, p in enumerate(S['parts']):
        out = f'{wd}/p{i}.mp4'
        sh(f'ffmpeg -y -loglevel error -ss {p["start"]} -to {p["end"]} -i "{p["src"]}" -vf "scale=1920:1080:flags=lanczos,fps=30,format=yuv420p" '
           f'-af "aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05" -c:v libx264 -preset veryfast -crf 16 -c:a aac -b:a 192k {out}')
        parts.append(out)
    open(f'{wd}/list.txt', 'w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in parts))
    sh(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {wd}/list.txt -c copy {wd}/main.mp4')
    total = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {wd}/main.mp4'))

    # 2) subtitles: shift events from each part's ASS window
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: EN,Inter,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,3,8,140,140,{VY + VH + 90},1
Style: AR,Cairo,100,&H004DD8FF,&H004DD8FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,3,8,140,140,{VY + VH + 260},-1
Style: ARH,Cairo,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,3,8,140,140,{VY + VH + 120},-1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    L = []; off = 0.0
    for i, p in enumerate(S['parts']):
        d = p['end'] - p['start']
        for c in p.get('cues', []):        # manual cues: [t0, t1, style, text]
            tx = (RLE + c[3]) if c[2].startswith('AR') else c[3]
            L.append(f'Dialogue: 0,{s2ts(off + c[0])},{s2ts(off + c[1])},{c[2]},,0,0,0,,{tx}')
        if p.get('ass'):
            for line in open(p['ass']):
                if not line.startswith('Dialogue:'):
                    continue
                f = line.rstrip('\n').split(',', 9)
                a, b, st = ts2s(f[1]), ts2s(f[2]), f[3]
                if b <= p['start'] or a >= p['end']:
                    continue
                st = p.get('stylemap', {}).get(st, st)
                if st == 'SKIP':
                    continue
                a2 = max(a, p['start']) - p['start'] + off; b2 = min(b, p['end']) - p['start'] + off
                L.append(f'Dialogue: 0,{s2ts(a2)},{s2ts(b2)},{st},,0,0,0,,{f[9]}')
        off += d
    open(f'{wd}/subs.ass', 'w').write(head + '\n'.join(L) + '\n')

    # 3) title band overlays (main + end CTA)
    overlay_png(f'{wd}/title', S['title_html'])
    overlay_png(f'{wd}/cta', S['cta_html'])
    open(f'{wd}/list.json', 'w').write(json.dumps([[f'{wd}/title', ANIM_SECS, FPS], [f'{wd}/cta', ANIM_SECS, FPS]]))
    sh(f'node {ROOT}/growth/tools/shot_tr.mjs {wd}/list.json')

    # 4) compose 2160x3840
    cta_t = total - S.get('cta_secs', 3.0)
    fc = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.28[bg];"
          f"[b]scale={W}:{VH}:flags=lanczos[fg];[bg][fg]overlay=0:{VY}[v1];"
          f"[1:v]format=rgba[t];[2:v]format=rgba,setpts=PTS+{cta_t:.3f}/TB[c];"
          f"[v1][t]overlay=0:0:enable='lt(t,{cta_t:.2f})'[v2];[v2][c]overlay=0:0:enable='gte(t,{cta_t:.2f})'[v3];"
          f"[v3]ass={wd}/subs.ass:fontsdir={FONTS},format=yuv420p[v]")
    sh(f'ffmpeg -y -loglevel error -i {wd}/main.mp4 -framerate {FPS} -i {wd}/title_%03d.png -framerate {FPS} -i {wd}/cta_%03d.png -filter_complex "{fc}" '
       f'-map "[v]" -map 0:a -t {total:.3f} -af loudnorm=I=-14:TP=-1.5 -c:v libx264 -preset veryfast -crf 20 -r 30 -c:a aac -b:a 192k -movflags +faststart {S["out"]}')
    print('done', S['out'], round(total, 1))


if __name__ == '__main__':
    main(sys.argv[1])
