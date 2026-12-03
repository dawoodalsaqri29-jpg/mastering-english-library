#!/usr/bin/env python3
"""C1-upgrade Short builder: episode content in ep.json + H.mp3 (host: hook, 5 explanations, CTA),
W.mp3 (5 plain learner sentences), C.mp3 (5 C1 sentences). Sentence cuts come from silence detection;
word reveal times are spread over each sentence by word length."""
import json, re, subprocess, sys, os
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
EP = json.load(open('ep.json'))


def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); sys.exit(1)
    return r.stdout + r.stderr


def dur(f):
    return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))


def segments(f, n):
    out = sh(f'ffmpeg -hide_banner -i {f} -af silencedetect=noise=-38dB:d=0.22 -f null -')
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    T = dur(f)
    sil = list(zip(st, en + [T] * (len(st) - len(en))))
    segs, cur = [], 0.0
    for a, b in sil:
        if a - cur > 0.15: segs.append([cur, a])
        cur = b
    if T - cur > 0.15: segs.append([cur, T])
    while len(segs) > n:                       # merge across the shortest gap
        gaps = [segs[i + 1][0] - segs[i][1] for i in range(len(segs) - 1)]
        i = gaps.index(min(gaps)); segs[i] = [segs[i][0], segs[i + 1][1]]; del segs[i + 1]
    if len(segs) != n: sys.exit(f'{f}: found {len(segs)} segments, expected {n}')
    return [(max(0, a - 0.06), b + 0.12) for a, b in segs]


def spread(sentence, a, b):
    ws = sentence.split(); L = [len(w) + 2 for w in ws]; tot = sum(L); t = a; out = []
    for w, l in zip(ws, L):
        out.append([w, round(t, 3)]); t += (b - a) * l / tot
    return out


H = segments('H.mp3', 7); W = segments('W.mp3', 5); C = segments('C.mp3', 5)
H_HOOK, H_EXP, H_CTA = H[0], H[1:6], H[6]
ev, items, t = [], [], 0.25
ev.append(('H.mp3', *H_HOOK, t)); t += H_HOOK[1] - H_HOOK[0] + 0.35
for i, it in enumerate(EP['items']):
    x = {'start': t}; t += 0.35
    a, b = W[i]; ev.append(('W.mp3', a, b, t)); x['w'] = spread(it['plain'], t + 0.08, t + (b - a) - 0.15); t += b - a
    x['buzz'] = t + 0.05; t += 0.45
    a, b = H_EXP[i]; ev.append(('H.mp3', a, b, t)); x['exp'] = t; t += b - a + 0.1
    a, b = C[i]; ev.append(('C.mp3', a, b, t)); x['c'] = spread(it['c1'], t + 0.08, t + (b - a) - 0.15); t += b - a
    x['ding'] = t + 0.02; t += 0.75; x['end'] = t
    x.update({'bad': it['weak'], 'good': it['good'], 'exp_ar': it['exp_ar'], 'rule': it['rule'], 'note': it['note'], 'tr': it['tr']})
    items.append(x)
cta = t; ev.append(('H.mp3', *H_CTA, t + 0.3)); t += H_CTA[1] - H_CTA[0] + 0.3 + 1.6
TOTAL = round(t, 2)

sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.45*sin(2*PI*(392-160*t)*t)*exp(-5*t)':s=48000:d=0.45\" buzz.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.32*sin(2*PI*1318*t)*exp(-5*t)+0.22*sin(2*PI*1976*t)*exp(-6*t)':s=48000:d=0.9\" ding.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.3:c=pink:a=0.5\" -af \"highpass=f=900,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.12:d=0.18,aresample=48000\" whoosh.wav")
sfx = [('buzz.wav', x['buzz']) for x in items] + [('ding.wav', x['ding']) for x in items] + \
      [('whoosh.wav', max(0, x['start'] - 0.05)) for x in items] + [('whoosh.wav', cta - 0.05)]
ins, flt = [], []
for k, (f, a, b, at) in enumerate(ev):
    ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}')
    flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(at*1000)}|{int(at*1000)}[a{k}]')
n = len(ev)
for j, (f, at) in enumerate(sfx):
    ins.append(f'-i {f}')
    flt.append(f'[{n+j}:a]aformat=channel_layouts=stereo,volume={0.55 if "whoosh" in f else 0.8},adelay={int(at*1000)}|{int(at*1000)}[s{j}]')
mix = ''.join(f'[a{k}]' for k in range(n)) + ''.join(f'[s{j}]' for j in range(len(sfx)))
flt.append(f'{mix}amix=inputs={n+len(sfx)}:normalize=0,apad,atrim=duration={TOTAL}[out]')
sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex "{";".join(flt)}" -map "[out]" -ar 48000 mix.wav')
json.dump({'total': TOTAL, 'cta': cta, 'mode': 'upgrade', 'items': items}, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print('total', TOTAL, 'H', [round(a, 2) for a, b in H], 'W', [round(a, 2) for a, b in W], 'C', [round(a, 2) for a, b in C])
