#!/usr/bin/env python3
"""Choice Short: H.mp3 (Hamad: hook, explanation, CTA), S.mp3 (Simone: A, B, ex1, ex2, summary)."""
import json, re, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout + r.stderr
def dur(f): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))
def segments(f, n, d=0.3):
    out = sh(f'ffmpeg -hide_banner -i {f} -af silencedetect=noise=-38dB:d={d} -f null -')
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    T = dur(f); sil = list(zip(st, en + [T] * (len(st) - len(en)))); segs, cur = [], 0.0
    for a, b in sil:
        if a - cur > 0.15: segs.append([cur, a])
        cur = b
    if T - cur > 0.15: segs.append([cur, T])
    while len(segs) > n:
        g = [segs[i+1][0] - segs[i][1] for i in range(len(segs) - 1)]; i = g.index(min(g)); segs[i] = [segs[i][0], segs[i+1][1]]; del segs[i+1]
    if len(segs) != n: sys.exit(f'{f}: {len(segs)} segments {segs}, expected {n}')
    return [(max(0, a - 0.05), b + 0.1) for a, b in segs]
sh('ffmpeg -y -loglevel error -i H.mp3 -af atempo=1.08 Hf.mp3')
H = segments('Hf.mp3', 3, 0.5); S = segments('S.mp3', 5, 0.35); A = segments('A.mp3', 2, 0.5)
ev, T = [], {}
def put(f, seg, at, key):
    ev.append((f, seg[0], seg[1], at)); T[key] = [round(at, 3), round(at + seg[1] - seg[0], 3)]; return at + seg[1] - seg[0]
t = put('A.mp3', A[0], 0.1, 'ahmed') + 0.1
t = put('Hf.mp3', H[0], t, 'hook') + 0.15
t = put('S.mp3', S[0], t, 'A') + 0.2
t = put('S.mp3', S[1], t, 'B') + 0.9
T['reveal'] = round(t, 3); t += 1.8
t = put('Hf.mp3', H[1], t, 'explain') + 0.35
t = put('S.mp3', S[2], t, 'ex1') + 0.35
t = put('S.mp3', S[3], t, 'ex2') + 0.45
t = put('S.mp3', S[4], t, 'sum') + 0.3
t = put('A.mp3', A[1], t, 'react') + 0.4
T['cta'] = round(t, 3)
t = put('Hf.mp3', H[2], t + 0.15, 'ctaV') + 1.4
TOTAL = round(t, 2); T['total'] = TOTAL
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.32*sin(2*PI*1318*t)*exp(-5*t)+0.22*sin(2*PI*1976*t)*exp(-6*t)':s=48000:d=0.9\" ding.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.45*sin(2*PI*140*t)*exp(-9*t)+0.2*sin(2*PI*90*t)*exp(-7*t)':s=48000:d=0.5\" buzz.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.3:c=pink:a=0.5\" -af \"highpass=f=900,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.12:d=0.18,aresample=48000\" whoosh.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.5*sin(2*PI*880*t)*exp(-30*t)':s=48000:d=0.15\" tick.wav")
cd = T['reveal']
sfx = [('tick.wav', cd - 3 + i) for i in range(3)] + [('buzz.wav', cd), ('ding.wav', cd + 0.35), ('whoosh.wav', T['explain'][0] - 0.1), ('whoosh.wav', T['ex1'][0] - 0.1), ('ding.wav', T['sum'][0] + 0.1), ('whoosh.wav', T['cta'] - 0.05)]
ins, flt = [], []
for k, (f, a, b, at) in enumerate(ev):
    ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}')
    flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(at*1000)}|{int(at*1000)}[a{k}]')
n = len(ev)
for j, (f, at) in enumerate(sfx):
    ins.append(f'-i {f}'); v = {'whoosh.wav': .5, 'tick.wav': .35, 'buzz.wav': .55}.get(f, .6)
    flt.append(f'[{n+j}:a]aformat=channel_layouts=stereo,volume={v},adelay={int(max(0,at)*1000)}|{int(max(0,at)*1000)}[s{j}]')
mix = ''.join(f'[a{k}]' for k in range(n)) + ''.join(f'[s{j}]' for j in range(len(sfx)))
flt.append(f'{mix}amix=inputs={n+len(sfx)}:normalize=0,apad,atrim=duration={TOTAL},loudnorm=I=-14:TP=-1:LRA=11[out]')
sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex "{";".join(flt)}" -map "[out]" -ar 48000 mix.wav')
json.dump(T, open('timeline.json', 'w'), indent=1); print(json.dumps(T))
