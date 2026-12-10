#!/usr/bin/env python3
"""Long #2 'Mars or Oman?': split voice/en.mp3 (49 lines) and voice/ar.mp3 (16 lines),
lay them on one timeline with countdowns and cards, mix SFX + desert wind (no music),
write timeline.json for page.html and mix.wav."""
import json, re, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout + r.stderr
def dur(f): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))
def segments(f, n, d=0.6):
    out = sh(f'ffmpeg -hide_banner -i {f} -af silencedetect=noise=-40dB:d={d} -f null -')
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    T = dur(f); segs, cur = [], 0.0
    for a, b in zip(st, en + [T] * (len(st) - len(en))):
        if a - cur > 0.15: segs.append([cur, a])
        cur = b
    if T - cur > 0.15: segs.append([cur, T])
    if len(segs) != n: sys.exit(f'{f}: {len(segs)} segments, expected {n}')
    return [(max(0, a - 0.04), min(T, b + 0.1)) for a, b in segs]

L = json.load(open('lines.json'))
E = segments('voice/en.mp3', len(L['en'])); A = segments('voice/ar.mp3', len(L['ar']))

# (kind, arg, scene, gap_after)   kind: E/A voice line, T countdown, H hold (seconds)
SEQ = [('H', .6, 'cold', 0), ('E', 0, 'cold', .25), ('E', 1, 'cold', .3), ('A', 0, 'cold', .3), ('E', 2, 'cold', .2),
       ('H', 3.2, 'title', 0),
       ('A', 1, 'r1', .1), ('T', 3, 'r1', .2), ('E', 3, 'r1', .3), ('E', 4, 'r1', .4), ('E', 5, 'r1', .3), ('E', 6, 'r1', .3),
       ('A', 2, 'r1', .3), ('E', 7, 'r1', .3), ('E', 8, 'r1', .8),
       ('A', 3, 'r2', .1), ('T', 3, 'r2', .2), ('E', 9, 'r2', .3), ('E', 10, 'r2', .3), ('E', 11, 'r2', .4), ('E', 12, 'r2', .3),
       ('A', 4, 'r2', .3), ('E', 13, 'r2', .3), ('E', 14, 'r2', .8),
       ('A', 5, 'r3', .1), ('T', 3, 'r3', .2), ('E', 15, 'r3', .3), ('E', 16, 'r3', .4), ('E', 17, 'r3', .3),
       ('A', 6, 'r3', .3), ('E', 18, 'r3', .3), ('E', 19, 'r3', .8),
       ('A', 7, 'check', .1), ('T', 3, 'check', .2), ('E', 20, 'check', .5), ('A', 8, 'check', .1), ('T', 3, 'check', .2), ('E', 21, 'check', .8),
       ('A', 9, 'r4', .1), ('T', 3, 'r4', .2), ('E', 22, 'r4', .3), ('E', 23, 'r4', .3), ('E', 24, 'r4', .3),
       ('A', 10, 'r4', .3), ('E', 25, 'r4', .9),
       ('E', 26, 'r5', .4), ('E', 27, 'r5', .3), ('A', 11, 'r5', .3), ('E', 28, 'r5', .4), ('E', 29, 'r5', .3), ('E', 30, 'r5', .3),
       ('E', 31, 'r5', .4), ('E', 32, 'r5', .3), ('A', 12, 'r5', .3), ('E', 33, 'r5', .9),
       ('E', 34, 'review', .3)] + \
      [('E', i, 'review', .9) for i in range(35, 41)] + \
      [('E', 41, 'quiz', .3), ('E', 42, 'quiz', .1), ('T', 3, 'quiz', .2), ('E', 43, 'quiz', .6),
       ('A', 13, 'quiz', .1), ('T', 3, 'quiz', .2), ('E', 44, 'quiz', .6),
       ('A', 14, 'quiz', .1), ('T', 3, 'quiz', .2), ('E', 45, 'quiz', .6),
       ('E', 46, 'quiz', .1), ('T', 3, 'quiz', .2), ('E', 47, 'quiz', .8),
       ('A', 15, 'end', .3), ('E', 48, 'end', .3), ('H', 6, 'end', 0)]

t, ev, audio, sfx = 0.0, [], [], []
scenes, last = [], None
for kind, arg, scene, gap in SEQ:
    if scene != last:
        scenes.append({'id': scene, 's': round(t, 3)})
        if last: sfx.append(('whoosh', t - .2, .5))
        last = scene
    if kind in 'EA':
        f, seg = ('voice/en.mp3', E[arg]) if kind == 'E' else ('voice/ar.mp3', A[arg])
        d = seg[1] - seg[0]; audio.append((f, seg[0], seg[1], t))
        ev.append({'k': kind, 'i': arg, 'scene': scene, 's': round(t, 3), 'e': round(t + d, 3),
                   'text': (L['en'] if kind == 'E' else L['ar'])[arg]})
        t += d + gap
    elif kind == 'T':
        ev.append({'k': 'T', 'scene': scene, 's': round(t, 3), 'e': round(t + arg, 3)})
        for k in range(arg): sfx.append(('tick', t + k, .9))
        sfx.append(('correct', t + arg, .45)); t += arg + gap
    else:
        ev.append({'k': 'H', 'scene': scene, 's': round(t, 3), 'e': round(t + arg, 3)}); t += arg + gap
TOTAL = round(t, 2)
for i, s in enumerate(scenes): s['e'] = scenes[i + 1]['s'] if i + 1 < len(scenes) else TOTAL
title = next(s for s in scenes if s['id'] == 'title')['s']; sfx += [('title', title + .1, .8), ('riser', title - 3.2, .35)]
r5 = next(s for s in scenes if s['id'] == 'r5')['s']; sfx += [('riser', r5 - 0.2, .4), ('impact', r5 + 4.3, .7)]

ins, flt = [], []
for k, (f, a, b, at) in enumerate(audio):
    ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}')
    flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(at*1000)}:all=1[a{k}]')
n = len(audio)
for j, (name, at, v) in enumerate(sfx):
    ins.append(f'-i sfx/{name}.wav')
    flt.append(f'[{n+j}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={int(max(0, at)*1000)}:all=1[s{j}]')
m = n + len(sfx)
ins.append('-stream_loop -1 -i sfx/wind.wav')   # desert ambience bed, very low, ducked by nothing (it sits at -32 dB)
flt.append(f'[{m}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.05,atrim=duration={TOTAL},afade=t=in:d=2,afade=t=out:st={TOTAL-3}:d=3[w]')
mix = ''.join(f'[a{k}]' for k in range(n)) + ''.join(f'[s{j}]' for j in range(len(sfx))) + '[w]'
flt.append(f'{mix}amix=inputs={m+1}:normalize=0,apad,atrim=duration={TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[out]')
open('mix_filter.txt', 'w').write(';'.join(flt))
sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex_script mix_filter.txt -map "[out]" -ar 48000 mix.wav')
json.dump({'total': TOTAL, 'scenes': scenes, 'events': ev}, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print('total', TOTAL, 's =', f'{int(TOTAL//60)}:{TOTAL%60:04.1f}', '| scenes', [(s['id'], s['s']) for s in scenes])
