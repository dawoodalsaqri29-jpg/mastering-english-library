#!/usr/bin/env python3
"""Lay the three ElevenLabs score cues along the film's timeline, duck them under the voice and mix.

M1 warm theme (40 s), M2 darkness (32 s), M3 lament -> triumph (36 s: cello 0-14, build 14-22, peak 22-31).
usage: build_music.py story.json out/timeline.json out/voice_track.wav music/ out/mix.wav
"""
import json, subprocess, sys
import numpy as np

SR = 44100
story, tlf, voicef, mdir, outf = sys.argv[1:6]
story = json.load(open(story)); tl = json.load(open(tlf))
T = tl["duration"]
lines = story["lines"]; times = {x["id"]: x for x in tl["lines"]}


def at(prefix, key="start"):
    for l in lines:
        if l["text"].startswith(prefix):
            return times[l["id"]][key] if key != "speech0" else times[l["id"]]["speech"][0]
    sys.exit("line not found: " + prefix)


def load(p, mono=False):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1" if mono else "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    return a if mono else a.reshape(-1, 2)


def norm(a):
    sec = np.array([np.sqrt((a[i * SR:(i + 1) * SR] ** 2).mean() + 1e-12) for i in range(len(a) // SR)])
    ref = np.percentile(sec, 85)
    return a * (10 ** (-20 / 20) / ref)


M = {k: norm(load(f"{mdir}/{k}.mp3")) for k in ("M1", "M2", "M3")}


def region(track, t0, t1, length, xf=3.0):
    """track[t0:t1] repeated (crossfaded) to `length` seconds."""
    src = M[track][int(t0 * SR): int(t1 * SR)]
    n = int(length * SR); x = int(xf * SR)
    if len(src) >= n:
        return src[:n].copy()
    out = src.copy()
    ramp = np.linspace(0, 1, x)[:, None]
    while len(out) < n:
        nxt = src
        out = np.concatenate([out[:-x], out[-x:] * (1 - ramp) + nxt[:x] * ramp, nxt[x:]])
    return out[:n]


bed = np.zeros((int(T * SR) + SR, 2), np.float32)
boost = np.zeros(len(bed), np.float32)  # dB added (hook / flame moments)


def place(track, start, end, t0=0.0, t1=None, gain=0.0, fin=2.0, fout=2.5, xf=3.0):
    t1 = t1 or len(M[track]) / SR
    length = end - start
    seg = region(track, t0, t1, length, xf) * (10 ** (gain / 20))
    n = len(seg)
    env = np.ones(n, np.float32)
    a, b = int(fin * SR), int(fout * SR)
    if a: env[:a] = np.linspace(0, 1, a) ** 1.5
    if b: env[-b:] = np.minimum(env[-b:], np.linspace(1, 0, b) ** 1.5)
    i = int(start * SR)
    bed[i:i + n] += seg * env[:, None]


title = at("The Keeper of the Last Flame.")
c = {k: at(p) for k, p in {
    1: "Chapter one", 2: "Chapter two", 3: "Chapter three", 4: "Chapter four", 5: "Chapter five", 6: "Epilogue"}.items()}
h6 = at("But tonight, a candle-maker")
words = at("Five words from the story.")

# HOOK: darkness, then the build/peak of M3 lands on the last hook line, tail under the title card
place("M2", 0.0, h6 + 0.5, 0, 32, gain=0, fin=1.2, fout=2.0)
peak_at = h6 + 0.3                       # M3 peak starts at 22 s of the cue
place("M3", peak_at - 8.0, title + 6.0, 14.0, 36.0, gain=0, fin=1.5, fout=3.0)
boost[: int((title + 5) * SR)] = 5.0
# CH1: warm theme
place("M1", title + 3.0, c[2] + 1.5, 1.0, 38.0, gain=0, fin=3.0, fout=3.0)
# CH2: marsh darkness
place("M2", c[2] - 0.5, c[3] + 1.0, 0, 30.5, gain=-2, fin=2.5, fout=3.0)
# CH3: lament until Wren reaches out, then the warm theme (hope)
wren_looks = at("Wren looked at the broken prince")
place("M3", c[3] - 0.5, wren_looks + 1.5, 1.0, 14.0, gain=-1, fin=2.5, fout=3.0, xf=3.0)
place("M1", wren_looks - 1.0, c[4] + 1.0, 1.0, 38.0, gain=0, fin=3.0, fout=3.0)
# CH4: storm + darkness, Maren's farewell lament, battle swell, silence, lament
she_turned = at("She turned to Wren")
ran = at("Wren ran.")
silence = at("And then… silence.")
cried = at("He did not look back.")
place("M2", c[4] - 0.5, she_turned + 1.0, 0, 30.5, gain=0, fin=2.0, fout=2.5)
place("M3", she_turned - 1.0, ran + 1.0, 0.5, 14.0, gain=0, fin=2.0, fout=1.5)
place("M2", ran - 0.3, silence + 0.8, 8.0, 30.5, gain=3, fin=0.8, fout=1.5)
place("M3", cried - 1.0, c[5] + 1.0, 0.5, 14.0, gain=0, fin=2.5, fout=3.0)
# CH5: darkness until the candle, then build -> peak on "Then the flame caught", triumph
opened = at("He opened the lantern")
caught = at("Then the flame caught")
place("M2", c[5] - 0.5, opened + 1.0, 0, 30.5, gain=0, fin=2.0, fout=2.0)
place("M3", caught - 8.0, caught + 13.9, 14.0, 36.0, gain=0, fin=2.0, fout=2.0)   # no loop: build, peak, long final chord
boost[int((caught - 1) * SR): int((caught + 14) * SR)] = 6.0
# EPILOGUE + words + outro: warm theme rises out of the final chord, softer under the word lesson
place("M1", caught + 10.0, words + 1.0, 0.5, 38.0, gain=0, fin=5.0, fout=2.0)
place("M1", words - 1.0, T, 0.5, 38.0, gain=-4, fin=2.0, fout=4.0)

# ---- ducking under the voice
v = load(voicef, mono=True)
v = np.pad(v, (0, max(0, len(bed) - len(v))))[: len(bed)]
hop = SR // 100
fr = np.sqrt(np.add.reduceat(v[: len(v) // hop * hop] ** 2, np.arange(0, len(v) // hop * hop, hop)) / hop + 1e-12)
db = 20 * np.log10(fr)
speech_lvl = np.percentile(db[db > -50], 70)
act = (db > speech_lvl - 22).astype(np.float32)
act = np.convolve(act, np.ones(15) / 15, "same") > 0.05           # bridge tiny gaps
act = np.roll(act, -12).astype(np.float32)                         # 120 ms look-ahead
g = np.zeros_like(act); cur = 0.0
for i, x in enumerate(act):                                         # attack 80 ms, release 700 ms
    cur = cur + (x - cur) * (0.12 if x > cur else 0.014)
    g[i] = cur
# music level: speech - 22 dB under voice, speech - 11 dB in the gaps (+ boost)
voice_rms_lin = 10 ** (speech_lvl / 20)
under, gaps = -22.0, -11.0
gdb = gaps + (under - gaps) * g
gdb = np.repeat(gdb, hop)[: len(bed)]
gdb = np.pad(gdb, (0, len(bed) - len(gdb)), constant_values=gaps) + boost
music_ref = 10 ** (-20 / 20)
mg = voice_rms_lin / music_ref * 10 ** (gdb / 20)
mix = bed * mg[:, None] + v[:, None]
mix = mix[: int(T * SR)]
peak = np.abs(mix).max()
if peak > 0.98:
    mix *= 0.98 / peak
raw = outf.replace(".wav", "_pre.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", raw],
               input=mix.astype(np.float32).tobytes(), check=True)
# loudness: two-pass loudnorm to -14 LUFS, true peak -1.5
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
js = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "48000", outf], check=True)
print(json.dumps({"speech_level_dB": round(float(speech_lvl), 1), "measured_I": js["input_i"], "out": outf}))
