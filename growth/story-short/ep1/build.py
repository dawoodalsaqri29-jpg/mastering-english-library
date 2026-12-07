#!/usr/bin/env python3
"""Story Short #1 (spill the beans): S.mp3 Simone (shh / phrase), boy.mp3, H.mp3 Hamad (meaning / CTA)."""
import json, re, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
    return r.stdout + r.stderr
def dur(f): return float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))
def segments(f, n, d=0.4):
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
    return [(max(0, a - 0.04), min(T, b + 0.08)) for a, b in segs]
sh('ffmpeg -y -loglevel error -i aud/H.mp3 -af atempo=1.06 aud/Hf.mp3')
S = segments('aud/S.mp3', 2); H = segments('aud/Hf.mp3', 2, 0.6); K = segments('aud/boy.mp3', 1)
ev, T = [], {}
def put(f, seg, at, key):
    ev.append((f, seg[0], seg[1], at)); T[key] = [round(at, 3), round(at + seg[1] - seg[0], 3)]; return at + seg[1] - seg[0]
t = put('aud/S.mp3', S[0], 0.25, 'shh') + 0.25
T['knock'] = round(t, 3); t += 0.55            # two knocks, door opens
T['dad'] = round(t, 3); t += 0.9                # push in on father in the doorway
t = put('aud/boy.mp3', K[0], t, 'boy') + 0.25
T['freeze'] = round(t, 3); t += 0.45            # freeze + jar tips
t = put('aud/S.mp3', S[1], t, 'phrase') + 0.6
T['hug'] = round(t, 3); t += 0.25
t = put('aud/Hf.mp3', H[0], t, 'meaning') + 0.35
T['cta'] = round(t, 3); t += 0.15
t = put('aud/Hf.mp3', H[1], t, 'ctaV') + 0.9
TOTAL = round(t, 2); T['total'] = TOTAL
# sound effects (synthesised, no music)
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.9*sin(2*PI*95*t)*exp(-38*t)+0.5*sin(2*PI*210*t)*exp(-55*t)':s=48000:d=0.25\" -af lowpass=f=900 sfx_knock.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.32*sin(2*PI*1318*t)*exp(-5*t)+0.22*sin(2*PI*1976*t)*exp(-6*t)':s=48000:d=0.9\" sfx_ding.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.35:c=pink:a=0.5\" -af \"highpass=f=900,lowpass=f=6000,afade=t=in:d=0.14,afade=t=out:st=0.14:d=0.2,aresample=48000\" sfx_whoosh.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"anoisesrc=d=0.9:c=white:a=0.35\" -af \"bandpass=f=3800:w=2500,volume='if(lt(mod(t,0.07),0.012),1,0.05)':eval=frame,afade=t=out:st=0.4:d=0.5,aresample=48000\" sfx_beans.wav")
sh("ffmpeg -y -loglevel error -f lavfi -i \"aevalsrc='0.35*sin(2*PI*(700-500*t)*t)*exp(-4*t)':s=48000:d=0.4\" sfx_pop.wav")
sfx = [('sfx_knock.wav', T['knock']), ('sfx_knock.wav', T['knock'] + 0.22), ('sfx_whoosh.wav', T['dad'] - 0.1),
       ('sfx_whoosh.wav', T['freeze'] - 0.05), ('sfx_beans.wav', T['freeze'] + 0.2), ('sfx_ding.wav', T['phrase'][0] + 0.05),
       ('sfx_whoosh.wav', T['hug'] - 0.1), ('sfx_pop.wav', T['meaning'][0] + 0.6), ('sfx_whoosh.wav', T['cta'] - 0.05)]
ins, flt = [], []
for k, (f, a, b, at) in enumerate(ev):
    ins.append(f'-ss {a:.3f} -to {b:.3f} -i {f}')
    flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(at*1000)}|{int(at*1000)}[a{k}]')
n = len(ev)
for j, (f, at) in enumerate(sfx):
    ins.append(f'-i {f}'); v = {'sfx_whoosh.wav': .45, 'sfx_knock.wav': .8, 'sfx_beans.wav': .5, 'sfx_pop.wav': .4}.get(f, .55)
    flt.append(f'[{n+j}:a]aformat=channel_layouts=stereo,volume={v},adelay={int(max(0,at)*1000)}|{int(max(0,at)*1000)}[s{j}]')
mix = ''.join(f'[a{k}]' for k in range(n)) + ''.join(f'[s{j}]' for j in range(len(sfx)))
flt.append(f'{mix}amix=inputs={n+len(sfx)}:normalize=0,apad,atrim=duration={TOTAL},loudnorm=I=-14:TP=-1:LRA=11[out]')
sh(f'ffmpeg -y -loglevel error {" ".join(ins)} -filter_complex "{";".join(flt)}" -map "[out]" -ar 48000 mix.wav')
json.dump(T, open('timeline.json', 'w'), indent=1); print(json.dumps(T))
