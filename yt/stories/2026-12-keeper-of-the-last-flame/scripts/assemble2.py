#!/usr/bin/env python3
"""Film assembler for multi-voice stories (based on assemble.py of the english-story-video skill).

Differences from assemble.py:
  * one voice file per chunk id (voice_proc/<chunk>.wav); a chunk may hold non-consecutive lines of one
    speaker — every line is aligned inside its chunk and then placed in story order
  * per-line "pause" and "min_dur", speaker-change breathing, music-only lead-in
  * subtitle "parts": a long line is shown as 2–3 consecutive subtitles, timed by text weight
  * --timeline-only: write timeline.json (line + shot times) and stop, so magic-motion clips and the
    music bed can be made to measure before the full render
  * --audio: use a finished mix (voice + music) instead of the bare voice track
  * --uhd: final pass upscales to 3840x2160

usage: assemble2.py story.json --clips img/ --voice voice_proc/ --out out/ [--timeline-only] [--audio mix.wav] [--uhd]
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, html
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import align as AL  # noqa

W, H, FPS = 1920, 1080, 30
AR = 44100
FONTS = os.path.join(HERE, "..", "assets", "fonts")
GFONTS = "/home/claude/igpush/growth/fonts"
LEAD = 1.6


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit("command failed:\n" + " ".join(cmd)[:800] + "\n" + r.stderr[-2500:])
    return r


def probe_dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout.strip())


def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(AR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


CSS_FONTS = f"""
@font-face{{font-family:Cairo;src:url(file://{FONTS}/cairo-arabic-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Cairo;src:url(file://{FONTS}/cairo-arabic-800-normal.woff2);font-weight:800}}
@font-face{{font-family:CairoV;src:url("file://{GFONTS}/Cairo%5Bslnt,wght%5D.ttf")}}
@font-face{{font-family:Play;src:url(file://{FONTS}/playfair-display-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Inter;src:url("file://{GFONTS}/Inter%5Bopsz,wght%5D.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:transparent;font-family:Inter,sans-serif}}
.ar{{font-family:Cairo,CairoV,sans-serif;direction:rtl;unicode-bidi:isolate}}
"""


def render_pngs(items):
    from playwright.sync_api import sync_playwright
    exe = (sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome")) or [None])[-1]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for body, css, out in items:
            hp = out + ".html"
            open(hp, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS_FONTS}{css}</style></head><body>{body}</body></html>")
            pg.goto("file://" + os.path.abspath(hp))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(50)
            pg.screenshot(path=out, omit_background=True)
        b.close()


esc = html.escape


def sub_html(en, ar):
    css = """.box{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;bottom:50px;max-width:1640px;
    background:linear-gradient(180deg,rgba(6,8,16,.58),rgba(6,8,16,.70));border-radius:20px;padding:16px 44px 18px;text-align:center;
    box-shadow:0 6px 30px rgba(0,0,0,.35)}
    .en{color:#fff;font-size:46px;font-weight:600;line-height:1.3;letter-spacing:.005em;text-shadow:0 2px 6px rgba(0,0,0,.6)}
    .ar{color:#f4cf86;font-size:42px;font-weight:700;line-height:1.55;margin-top:4px;text-shadow:0 2px 6px rgba(0,0,0,.6)}"""
    body = f'<div class="box"><div class="en">{esc(en)}</div>' + (f'<div class="ar" dir="rtl">{esc(ar)}</div>' if ar else "") + "</div>"
    return body, css


SLIDE_CSS = """
.bg{position:absolute;inset:0;background-size:cover;background-position:center;filter:blur(10px) brightness(.55) saturate(1.1);transform:scale(1.06)}
.veil{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(10,10,20,.25),rgba(4,4,10,.85))}
.wrap{position:absolute;inset:0;padding:70px 110px;color:#fff;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:22px;letter-spacing:.32em;color:#e9d3a0;font-weight:600}
.pill{display:inline-block;background:rgba(246,211,138,.12);border:2px solid rgba(246,211,138,.55);color:#f6d38a;border-radius:999px;padding:10px 32px;font-size:28px;font-weight:600;letter-spacing:.12em}
.word{font-family:Play,serif;font-size:150px;line-height:1.05;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.6)}
.ipa{font-size:40px;color:#cfd6e6}
.mean{font-size:48px;line-height:1.45;color:#fff;font-weight:500}
.arbig{font-size:66px;color:#f6d38a;font-weight:800}
.ex{font-size:44px;line-height:1.5;color:#e8ecf4;font-style:italic;border-left:6px solid #f6d38a;padding-left:30px}
.ex b{color:#f6d38a;font-style:normal}
.chips{display:flex;flex-wrap:wrap;gap:22px}
.chip{background:rgba(255,255,255,.08);border:2px solid rgba(246,211,138,.5);border-radius:999px;padding:16px 36px;font-size:44px;font-weight:600}
.foot{margin-top:auto;display:flex;justify-content:space-between;font-size:22px;color:#cfd6e6;letter-spacing:.08em}
.rule{width:220px;height:2px;background:linear-gradient(90deg,transparent,#f6d38a,transparent);margin:34px auto}
"""


def slide_html(sid, story, bg):
    vocab = {v["word"].lower(): v for v in story.get("vocab", [])}
    title = story["title"]
    head = f'<div class="bg" style="background-image:url(file://{bg})"></div><div class="veil"></div><div class="wrap"><div class="top"><span>MASTERING ENGLISH LIBRARY</span><span>ENGLISH STORY · {esc(story.get("level","B1–C1"))}</span></div>'
    foot = f'<div class="foot"><span>{esc(title)}</span><span>Dawood Al-Saqri</span></div></div>'
    if sid == "title":
        mid = f'''<div style="margin:auto 0;text-align:center"><div class="pill">AN ORIGINAL ENGLISH STORY</div>
        <div class="word" style="margin-top:36px;font-size:124px">{esc(title)}</div><div class="rule"></div>
        <div class="ar arbig" style="font-size:72px">{esc(story.get("title_ar",""))}</div></div>'''
    elif sid.startswith("chapter-"):
        ch = {str(c["n"]): c for c in story.get("chapters", [])}.get(sid[8:])
        label = ch.get("label") or f"Chapter {ch['n']}"
        mid = f'<div style="margin:auto 0;text-align:center"><div class="pill">{esc(label.upper())}</div><div class="word" style="margin-top:34px;font-size:120px">{esc(ch["title"])}</div><div class="rule"></div>' + (f'<div class="ar arbig">{esc(ch["ar"])}</div>' if ch.get("ar") else "") + '</div>'
    elif sid == "words-intro":
        chips = "".join(f'<div class="chip">{esc(v["word"])}</div>' for v in story.get("vocab", []))
        mid = f'<div style="margin-top:90px"><div class="pill">WORDS FROM THE STORY</div><div class="word" style="font-size:96px;margin:36px 0 50px">{len(story.get("vocab", []))} words to keep</div><div class="chips">{chips}</div></div>'
    elif sid.startswith("word-"):
        v = vocab[sid[5:].lower()]
        ex = esc(v.get("example", ""))
        stem = v["word"][:-1] if v["word"].endswith("e") else v["word"]
        ex = re.sub(rf"(?i)\b({re.escape(stem)}\w*)", r"<b>\1</b>", ex)
        mid = f'''<div style="margin-top:70px"><div class="pill">{esc(v.get("pos","").upper())}</div>
        <div style="display:flex;align-items:baseline;gap:40px;margin-top:26px"><div class="word">{esc(v["word"])}</div><div class="ipa">{esc(v.get("ipa",""))}</div></div>
        <div class="ar arbig" style="margin-top:10px;text-align:left">{esc(v.get("ar",""))}</div>
        <div class="mean" style="margin-top:26px">{esc(v.get("meaning",""))}</div>
        <div class="ex" style="margin-top:40px">{ex}</div></div>'''
    elif sid == "outro":
        mid = f'<div style="margin:auto 0;text-align:center"><div class="word" style="font-size:104px">Thank you for listening</div><div class="rule"></div><div class="mean" style="color:#e9d3a0">{esc(story.get("outro",{}).get("text",""))}</div><div class="chip" style="display:inline-block;margin-top:50px">Subscribe · Instagram @dawood_alsaqri</div></div>'
    else:
        sys.exit(f"unknown slide id {sid}")
    return head + mid + foot, SLIDE_CSS


def weight(t):
    return AL.weight(t)


def build_timeline(story, voice_dir):
    lines = story["lines"]
    chunks = list(dict.fromkeys(l["chunk"] for l in lines))
    spans, audio, report = {}, {}, {}
    for c in chunks:
        f = os.path.join(voice_dir, c + ".wav")
        if not os.path.exists(f):
            sys.exit(f"missing voice file {f}")
        cl = [l for l in lines if l["chunk"] == c]
        sp, rep = AL.align([l["text"] for l in cl], f)
        report[c] = rep
        if not rep["ok"]:
            print(f"warning: chunk {c}: lines {[cl[i]['id'] for i in rep['outliers']]} have odd durations", file=sys.stderr)
        a = load_audio(f)
        audio[c] = a
        for k, (l, (s, e)) in enumerate(zip(cl, sp)):
            lo = sp[k - 1][1] if k else 0.0
            hi = sp[k + 1][0] if k + 1 < len(sp) else len(a) / AR
            cs = max(lo + 0.02, s - 0.12, 0.0)
            ce = min(hi - 0.02, e + (0.9 if c.endswith("SHADOW") or c.endswith("SHADOW2") else 0.2))
            spans[l["id"]] = (c, cs, ce, s, e)
    t, pieces, tl = LEAD, [], []
    for i, l in enumerate(lines):
        c, cs, ce, s, e = spans[l["id"]]
        seg = audio[c][int(cs * AR): int(ce * AR)]
        start = t
        tl.append({"id": l["id"], "start": round(start, 3), "speech": [round(t + (s - cs), 3), round(t + (e - cs), 3)]})
        pieces.append((t, seg))
        t += len(seg) / AR
        nxt = lines[i + 1] if i + 1 < len(lines) else None
        sec = l.get("section")
        gap = 0.55 if sec == "hook" else 0.9
        if nxt is not None:
            if nxt.get("speaker") != l.get("speaker"):
                gap += 0.25
            if nxt.get("section") != sec:
                gap += 1.0
        else:
            gap = 1.5
        t += gap + float(l.get("pause", 0))
        if l.get("min_dur") and t - start < l["min_dur"]:
            t = start + l["min_dur"]
    total = t + 1.5
    for i, x in enumerate(tl):
        x["end"] = tl[i + 1]["start"] if i + 1 < len(tl) else total
    return tl, pieces, total, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story"); ap.add_argument("--clips", required=True); ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--xfade", type=float, default=0.6)
    ap.add_argument("--audio"); ap.add_argument("--preset", default="veryfast")
    ap.add_argument("--uhd", action="store_true"); ap.add_argument("--timeline-only", action="store_true")
    ap.add_argument("--no-subs", action="store_true")
    a = ap.parse_args()
    story = json.load(open(a.story))
    lines = story["lines"]
    os.makedirs(a.out, exist_ok=True)
    tmp = os.path.abspath(os.path.join(a.out, "_tmp"))
    os.makedirs(tmp, exist_ok=True)

    timeline, pieces, total, report = build_timeline(story, a.voice)
    buf = np.zeros(int(total * AR) + AR, np.float32)
    for st, seg in pieces:
        i = int(st * AR)
        buf[i:i + len(seg)] += seg
    buf = buf / (np.abs(buf).max() or 1) * 0.89
    wav = os.path.join(a.out, "voice_track.wav")
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(AR), "-ac", "1", "-i", "-", wav],
                       input=buf[: int(total * AR)].tobytes(), capture_output=True)
    if p.returncode:
        sys.exit(p.stderr.decode())

    # ---- visual segments (shot / slide per line; a line with n shots splits its time)
    segs = []
    for l, tl in zip(lines, timeline):
        vis = l.get("shots") or ([("slide", l["slide"])] if l.get("slide") else [])
        vis = [v if isinstance(v, tuple) else ("shot", v) for v in vis]
        if not vis:
            vis = [tuple(segs[-1][:2])]
        span = (tl["end"] - tl["start"]) / len(vis)
        for j, v in enumerate(vis):
            s0 = 0.0 if not segs else tl["start"] + j * span
            if segs and tuple(segs[-1][:2]) == v:
                segs[-1][3] = tl["start"] + (j + 1) * span
            else:
                segs.append([v[0], v[1], s0, tl["start"] + (j + 1) * span, l.get("section", "story")])
    segs[-1][3] = total

    # subtitles (parts split by text weight inside the spoken span)
    subs_t = []
    for l, tl in zip(lines, timeline):
        if l.get("section") not in ("story", "hook"):
            continue
        s0, s1 = tl["speech"]
        parts = l.get("parts") or [{"en": l["text"], "ar": l.get("ar", "")}]
        ws = [max(weight(p_["en"]), 1) for p_ in parts]
        acc = s0
        for k, (p_, w_) in enumerate(zip(parts, ws)):
            d = (s1 - s0) * w_ / sum(ws)
            subs_t.append({"line": l["id"], "k": k, "en": p_["en"], "ar": p_.get("ar", ""),
                           "start": round(acc - (0.15 if k == 0 else 0.05), 3), "end": round(acc + d + (0.35 if k == len(parts) - 1 else 0.0), 3)})
            acc += d
    json.dump({"duration": total, "lines": timeline, "segments": segs, "subs": subs_t, "align": report},
              open(os.path.join(a.out, "timeline.json"), "w"), indent=1, default=float)

    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
    with open(os.path.join(a.out, "story.srt"), "w") as f, open(os.path.join(a.out, "story.ar.srt"), "w") as g:
        for n, s_ in enumerate(subs_t, 1):
            f.write(f"{n}\n{ts(s_['start'])} --> {ts(s_['end'])}\n{s_['en']}\n\n")
            g.write(f"{n}\n{ts(s_['start'])} --> {ts(s_['end'])}\n{s_['ar']}\n\n")
    print(f"timeline: {total:.1f}s, {len(segs)} segments, {len(subs_t)} subtitles", file=sys.stderr)
    if a.timeline_only:
        return

    shot_ids = [s["id"] for s in story["shots"]] + [r["id"] for r in story.get("references", [])]
    media = {}
    for sid in shot_ids:
        for ext in (".mp4", ".png", ".jpg"):
            f = os.path.join(a.clips, sid + ext)
            if os.path.exists(f):
                media[sid] = f
                break
    miss = sorted({s[1] for s in segs if s[0] == "shot" and s[1] not in media})
    if miss:
        sys.exit(f"missing shots: {miss}")

    bg = os.path.join(tmp, "bg.jpg")
    run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(a.clips, story.get("slide_bg", "S08") + ".png"), bg])
    items = []
    for sid in sorted({s[1] for s in segs if s[0] == "slide"}):
        key = sid if sid in story.get("slide_bgs", {}) else ("word" if sid.startswith("word") else sid)
        name = story.get("slide_bgs", {}).get(key)
        bgi = os.path.abspath(os.path.join(a.clips, name + ".png")) if name else bg
        body, css = slide_html(sid, story, bgi)
        items.append((body, css, os.path.join(tmp, f"slide_{sid}.png")))
    subs = []
    if not a.no_subs:
        for n, s_ in enumerate(subs_t):
            fn = os.path.join(tmp, f"sub_{n:04d}.png")
            body, css = sub_html(s_["en"], s_["ar"])
            items.append((body, css, fn))
            subs.append((s_["start"], s_["end"], fn))
    print(f"rendering {len(items)} slides/subtitles…", file=sys.stderr)
    render_pngs(items)

    xf = a.xfade
    seg_files = []
    vf_cover = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1"
    moves = ["in", "right", "out", "left", "in", "up", "out", "right"]
    for n, (kind, sid, s0, s1, *_r) in enumerate(segs):
        dur = s1 - s0 + (xf if n + 1 < len(segs) else 0)
        out = os.path.join(tmp, f"seg_{n:04d}.mp4")
        enc = ["-an", "-c:v", "libx264", "-preset", a.preset, "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), out]
        frames = max(int(round(dur * FPS)), 1)
        if os.path.exists(out) and abs(probe_dur(out) - frames / FPS) < 0.05:
            seg_files.append(out); continue
        if kind == "slide":
            png = os.path.join(tmp, f"slide_{sid}.png")
            # slow push on slides too
            vf = (f"scale=3840:2160,zoompan=z='1.0+0.04*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},setsar=1")
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf", vf, "-frames:v", str(frames)] + enc)
        else:
            src = media[sid]
            if src.endswith(".mp4"):
                L = probe_dur(src)
                if L >= dur:
                    vf = f"trim=0:{dur:.3f},setpts=PTS-STARTPTS,{vf_cover},fps={FPS}"
                else:
                    f_ = max(L / dur, 0.7)
                    hold = max(dur - L / f_, 0)
                    vf = f"setpts=PTS/{f_:.4f},{vf_cover},fps={FPS},tpad=stop_mode=clone:stop_duration={hold + 0.1:.3f},trim=0:{dur:.3f}"
                run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", str(frames)] + enc)
            else:
                mv = moves[n % len(moves)]
                amt = 0.10 if dur > 6 else 0.07
                if mv == "in":
                    z, x, y = f"1.0+{amt}*on/{frames}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
                elif mv == "out":
                    z, x, y = f"{1+amt}-{amt}*on/{frames}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
                elif mv == "right":
                    z, x, y = f"{1+amt}", f"(iw-iw/zoom)*(0.15+0.7*on/{frames})", "ih/2-(ih/zoom/2)"
                elif mv == "left":
                    z, x, y = f"{1+amt}", f"(iw-iw/zoom)*(0.85-0.7*on/{frames})", "ih/2-(ih/zoom/2)"
                else:  # up
                    z, x, y = f"{1+amt}", "iw/2-(iw/zoom/2)", f"(ih-ih/zoom)*(0.85-0.7*on/{frames})"
                vf = (f"scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,"
                      f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={W}x{H}:fps={FPS},setsar=1")
                run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", src, "-vf", vf, "-frames:v", str(frames)] + enc)
        seg_files.append(out)
        print(f"  seg {n+1}/{len(segs)} {kind} {sid} {dur:.1f}s", file=sys.stderr, flush=True)

    def xjoin(files, starts, out, trans):
        if len(files) == 1:
            shutil.copy(files[0], out); return
        inp = []
        for f in files:
            inp += ["-i", f]
        fc, last = [], "[0:v]"
        for i in range(1, len(files)):
            off = starts[i] - starts[0]
            d = 0.25 if trans[i] in ("fadewhite", "fadeblack") else xf
            # keep the overlap end aligned: white flashes are short and start later
            off2 = off + (xf - d)
            lab = f"[x{i}]"
            fc.append(f"{last}[{i}:v]xfade=transition={trans[i]}:duration={d}:offset={off2:.3f}{lab}")
            last = lab
        run(["ffmpeg", "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc), "-map", last,
             "-c:v", "libx264", "-preset", a.preset, "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), out])

    starts = [s[2] for s in segs]
    trans = []
    for k in range(len(segs)):
        if k and segs[k][4] == "hook" and segs[k - 1][4] == "hook":
            trans.append("fadewhite")
        elif k and (segs[k][0] == "slide" or segs[k - 1][0] == "slide"):
            trans.append("fadeblack")
        else:
            trans.append("fade")
    B = 20
    parts, pstarts = [], []
    for i in range(0, len(seg_files), B):
        fs, ss = seg_files[i:i + B], starts[i:i + B]
        out = os.path.join(tmp, f"part_{i // B:03d}.mp4")
        xjoin(fs, ss, out, ["fade"] + trans[i + 1:i + B])
        parts.append(out); pstarts.append(ss[0])
        print(f"  joined part {i // B}", file=sys.stderr, flush=True)
    joined = os.path.join(tmp, "joined.mp4")
    xjoin(parts, pstarts, joined, ["fade"] + [trans[i] for i in range(B, len(seg_files), B)])

    inputs = ["-i", joined, "-i", a.audio or wav]
    fc, vchain = [], "[0:v]"
    if subs:
        blank = os.path.join(tmp, "blank.png")
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black@0.0:s={W}x{H},format=rgba", "-frames:v", "1", blank])
        lst, cur = [], 0.0
        for s, e, fn in subs:
            s = max(s, cur)
            if s - cur > 0.01:
                lst.append((blank, s - cur))
            if e - s > 0.05:
                lst.append((fn, e - s)); cur = e
        lst.append((blank, max(total - cur, 0.1))); lst.append((blank, 0.1))
        sl = os.path.join(tmp, "subs.txt")
        with open(sl, "w") as f:
            for fn, d in lst:
                f.write(f"file '{os.path.abspath(fn)}'\nduration {d:.3f}\n")
            f.write(f"file '{os.path.abspath(lst[-1][0])}'\n")
        inputs += ["-f", "concat", "-safe", "0", "-i", sl]
        fc.append(f"[2:v]fps={FPS},format=rgba,fade=t=in:st=0:d=0.01:alpha=1[subs];[0:v][subs]overlay=0:0:format=auto:shortest=0[v1]")
        vchain = "[v1]"
    up = ",scale=3840:2160:flags=lanczos,unsharp=5:5:0.55" if a.uhd else ""
    fc.append(f"{vchain}fade=t=in:st=0:d=1.0,fade=t=out:st={total - 1.5:.3f}:d=1.5{up},format=yuv420p[v]")
    final = os.path.join(a.out, "story_uhd.mp4" if a.uhd else "story.mp4")
    venc = ["-c:v", "libx264", "-preset", a.preset, "-crf", "20" if a.uhd else "18", "-tune", "film"]
    if a.uhd:
        venc += ["-maxrate", "45M", "-bufsize", "90M"]
    run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "1:a",
         "-t", f"{total:.3f}"] + venc + ["-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", final])
    print(json.dumps({"video": final, "duration_s": round(total, 1), "segments": len(segs), "subtitles": len(subs)}))


if __name__ == "__main__":
    main()
