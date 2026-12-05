#!/usr/bin/env python3
"""Swap-the-word Short: H.mp3 (Hamad: hook, CTA), S.mp3 (Simone: word, sentence x N). usage: build.py [tiktok]"""
import json, re, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
EP = json.load(open('ep.json')); TT = len(sys.argv) > 1 and sys.argv[1] == 'tiktok'
def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout + r.stderr
def dur(f): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))
def segments(f, n, d=0.22):
    out = sh(f'ffmpeg -hide_banner -i {f} -af silencedetect=noise=-38dB:d={d} -f null -')
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    T = dur(f); sil = list(zip(st, en + [T] * (len(st) - len(en)))); segs, cur = [], 0.0
    for a, b in sil:
        if a - cur > 0.15: segs.append([cur, a])
        cur = b
    if T - cur > 0.15: segs.append([cur, T])
    while len(segs) > n:
        g = [segs[i+1][0] - segs[i][1] for i in range(len(segs) - 1)]; i = g.index(min(g)); segs[i] = [segs[i][0], segs[i+1][1]]; del segs[i+1]
    if len(segs) != n: sys.exit(f'{f}: {len(segs)} segments, expected {n}')
    return [(max(0, a - 0.05), b + 0.1) for a, b in segs]
N = len(EP['items']); H = segments('Hf.mp3', 2, 0.5); S = segments('S.mp3', 2 * N)
pick = [1, 2, 4] if TT else list(range(N))
ev, items = [], []
ev.append(('Hf.mp3', *H[0], 0.12)); hook_end = 0.12 + H[0][1] - H[0][0]
t = max(3.3, hook_end + 0.25)
for k, i in enumerate(pick):
    it = dict(EP['items'][i]); it['idx'] = k; it['strength'] = i
    it['start'] = t; a, b = S[2*i]; ev.append(('S.mp3', a, b, t + 0.1)); it['word_t'] = t + 0.1
    t += 0.1 + (b - a) + 0.15
    a, b = S[2*i+1]; ev.append(('S.mp3', a, b, t)); it['sent_t'] = t; t += (b - a) + 0.45
    it['end'] = t; items.append(it)
cta = t
if TT: t += 2.4
else: ev.append(('Hf.mp3', *H[1], t + 0.25)); t += 0.25 + H[1][1] - H[1][0] + 1.3
TOTAL = round(t, 2)
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.32*sin(2*PI*1318*t)*exp(-5*t)+0.22*sin(2*PI*1976*t)*exp(-6*t)':s=48000:d=0.9\" ding.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.3:c=pink:a=0.5\" -af \"highpass=f=900,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.12:d=0.18,aresample=48000\" whoosh.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.5*sin(2*PI*880*t)*exp(-30*t)':s=48000:d=0.15\" tick.wav")
sfx = [('tick.wav', x) for x in (0.2, 1.2, 2.2)] + [('whoosh.wav', it['start'] - 0.05) for it in items] + [('ding.wav', it['word_t'] + 0.05) for it in items] + [('whoosh.wav', cta - 0.05)]
ins, flt = [], []
for k, (f, a, b, at) in enumerate(ev):
    ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}')
    flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(at*1000)}|{int(at*1000)}[a{k}]')
n = len(ev)
for j, (f, at) in enumerate(sfx):
    ins.append(f'-i {f}'); v = 0.5 if 'whoosh' in f else (0.35 if 'tick' in f else 0.6)
    flt.append(f'[{n+j}:a]aformat=channel_layouts=stereo,volume={v},adelay={int(at*1000)}|{int(at*1000)}[s{j}]')
mix = ''.join(f'[a{k}]' for k in range(n)) + ''.join(f'[s{j}]' for j in range(len(sfx)))
flt.append(f'{mix}amix=inputs={n+len(sfx)}:normalize=0,apad,atrim=duration={TOTAL}[out]')
sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex "{";".join(flt)}" -map "[out]" -ar 48000 mix.wav')
json.dump({'total': TOTAL, 'cta': cta, 'tt': TT, 'n': EP['n'], 'weak': EP['weak'], 'hook_ar': EP['hook_ar'], 'hook_q': EP['hook_q'],
           'count': N, 'items': items}, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print('total', TOTAL, 'hook_end', round(hook_end, 2), 'H', H, 'S', [round(a, 2) for a, b in S])
