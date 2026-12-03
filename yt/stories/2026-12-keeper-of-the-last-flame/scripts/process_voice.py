#!/usr/bin/env python3
"""Slow the ElevenLabs takes down for learners (rubberband, pitch kept) and give the Long Night its sound.
voice/<chunk>.mp3 -> voice_proc/<chunk>.wav (44.1 kHz mono)."""
import glob, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
TEMPO = {"N": 0.86, "MAREN": 0.92, "KAEL": 0.92, "WREN": 0.92, "SHADOW": 0.94, "SHADOW2": 0.95}
for f in sorted(glob.glob(f"{ROOT}/voice/*.mp3")):
    chunk = os.path.basename(f)[:-4]
    spk = chunk.split("-", 1)[1]
    t = TEMPO[spk]
    out = f"{ROOT}/voice_proc/{chunk}.wav"
    base = f"aresample=44100,rubberband=tempo={t}:pitchq=quality:formant=preserved"
    if spk == "SHADOW":   # inhuman: blend a voice an octave-ish lower, cold reverb tail
        fc = (f"[0:a]{base},asplit=2[a][b];[b]rubberband=pitch=0.71:formant=shifted,volume=0.8[lo];"
              f"[a][lo]amix=inputs=2:normalize=0,lowpass=f=6500,aecho=0.8:0.55:70|140|260:0.35|0.25|0.18,"
              f"apad=pad_dur=1.0[o]")
    elif spk == "SHADOW2":  # the marsh voice: ghostly, airy, far away
        fc = (f"[0:a]{base},highpass=f=180,aecho=0.8:0.7:90|180|330:0.4|0.3|0.2,apad=pad_dur=1.0[o]")
    else:
        fc = f"[0:a]{base}[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-filter_complex", fc, "-map", "[o]", "-ac", "1", out], check=True)
    print(chunk, t)
