#!/usr/bin/env python3
"""Long video builder: spec.json scenes + per-speaker MP3s -> timeline.json + mix.wav.
Each voice file holds several lines separated by long pauses; silence detection cuts them."""
import json, re, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SPEC = json.load(open('spec.json'))


def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout + r.stderr


def dur(f): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))


def segments(f, n, d=0.45):
    out = sh(f'ffmpeg -hide_banner -i {f} -af silencedetect=noise=-38dB:d={d} -f null -')
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    T = dur(f); sil = list(zip(st, en + [T] * (len(st) - len(en)))); segs, cur = [], 0.0
    for a, b in sil:
        if a - cur > 0.15: segs.append([cur, a])
        cur = b
    if T - cur > 0.15: segs.append([cur, T])
    while len(segs) > n:
        g = [segs[i + 1][0] - segs[i][1] for i in range(len(segs) - 1)]
        i = g.index(min(g)); segs[i] = [segs[i][0], segs[i + 1][1]]; del segs[i + 1]
    if len(segs) != n: sys.exit(f'{f}: found {len(segs)} segments, expected {n}: {segs}')
    return [(max(0, a - 0.05), b + 0.1) for a, b in segs]


SEG = {k: segments(f, n) for k, (f, n) in SPEC['files'].items()}
FILE = {k: f for k, (f, n) in SPEC['files'].items()}
ev, out, t = [], [], 0.3


def say(key, i, gap=0.3):
    global t
    a, b = SEG[key][i]; ev.append((FILE[key], a, b, t)); s = [round(t, 3), round(t + b - a, 3)]; t += b - a + gap; return s


for sc in SPEC['scenes']:
    s = dict(sc); s['start'] = round(t, 3); L = sc.get('lines', [])
    if sc['type'] == 'chapter':
        t += 2.2
        if L: s['v'] = [say(*l) for l in L]
    elif sc['type'] == 'quiz':
        s['q_v'] = say(*L[0], gap=0.2); s['count'] = round(t, 3); t += 3.6
        s['reveal'] = round(t, 3); t += 0.5
        s['ex_v'] = say(*L[1]); s['exp_v'] = say(*L[2], gap=0.4)
    elif sc['type'] == 'recap':
        s['v'] = [say(*l) for l in L]; s['grid'] = round(t, 3); t += sc['hold']
        s['v2'] = [say(*l, gap=0.6) for l in sc['after']]
    elif sc['type'] == 'cta':
        s['v'] = [say(*l) for l in L]; t += 2.0
    elif sc['type'] == 'review':
        s['v'] = [say(*l, gap=0.5) for l in L]; s['slots'] = []
        for k in sc['items']: s['slots'].append(round(t, 3)); t += 3.6
        t += 0.4
    else:
        s['v'] = [say(*l) for l in L]
    if sc.get('more'):
        t += 0.3; s['m'] = [say(*l, gap=0.5) for l in sc['more']]
    if sc['type'] == 'item': t += 0.6
    s['end'] = round(t, 3); out.append(s)
TOTAL = round(t + 0.5, 2)

sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.32*sin(2*PI*1318*t)*exp(-5*t)+0.22*sin(2*PI*1976*t)*exp(-6*t)':s=48000:d=0.9\" ding.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.35:c=pink:a=0.5\" -af \"highpass=f=900,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.2,aresample=48000\" whoosh.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.5*sin(2*PI*880*t)*exp(-30*t)':s=48000:d=0.15\" tick.wav")
sfx = []
for s in out:
    sfx.append(('whoosh.wav', max(0, s['start'] - 0.05), .45))
    if s['type'] == 'quiz':
        sfx += [('tick.wav', s['count'] + i, .35) for i in range(3)] + [('ding.wav', s['reveal'], .6)]
    if s['type'] == 'item' and s.get('v'):
        sfx.append(('ding.wav', s['v'][-1][0] - 0.15, .35))
    if s['type'] == 'review':
        sfx += [('ding.wav', x + 2.4, .3) for x in s['slots']]
    if s['type'] == 'recap':
        sfx += [('tick.wav', s['grid'] + 0.8 * i, .25) for i in range(15)]
# mix in chunks to keep the ffmpeg command short
chunks, parts = [ev[i:i + 40] for i in range(0, len(ev), 40)] + [sfx], []
for ci, ch in enumerate(chunks):
    ins, flt = [], []
    for k, item in enumerate(ch):
        if len(item) == 4:
            f, a, b, at = item; ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}'); vol = 1
        else:
            f, at, vol = item; ins.append(f'-i {f}')
        flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},afade=t=in:d=0.02,adelay={int(at*1000)}|{int(at*1000)}[a{k}]')
    flt.append(''.join(f'[a{k}]' for k in range(len(ch))) + f'amix=inputs={len(ch)}:normalize=0,apad,atrim=duration={TOTAL}[out]')
    open(f'f{ci}.txt', 'w').write(';'.join(flt))
    sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex_script f{ci}.txt -map "[out]" -ar 48000 part{ci}.wav'); parts.append(f'part{ci}.wav')
sh(f'ffmpeg -y -loglevel error {" ".join("-i " + p for p in parts)} -filter_complex "amix=inputs={len(parts)}:normalize=0,loudnorm=I=-14:TP=-1:LRA=11" -ar 48000 mix.wav')
json.dump({'total': TOTAL, 'scenes': out}, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print('total', TOTAL, 'scenes', len(out))
