#!/usr/bin/env python3
"""Free "living painting" motion for a still (extends animate-story-picture/magic_motion.py).

usage: magic2.py IMAGE OUT.mp4 --seconds 9 --move in|out|left|right|up --fx snow,fog,embers,wisps,sparkles,dust,rays,flicker
          [--glow 0.5] [--rays-at 0.6,0.1] [--snow-dir 1]

fx: particles (dust, sparkles, embers rising, wisps = pale-blue marsh lights, snow), fog (two layers of
drifting soft noise), rays (slowly turning god-rays from a point), flicker (fire-like breathing of the
bright parts). Camera: eased Ken Burns inside a 1.18x canvas, rendered at 1920x1080.
"""
import argparse, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

W, H = 1920, 1080


def ease(t): return t * t * (3 - 2 * t)


def noise_tex(w, h, rng, scales=((6, 0.55), (14, 0.3), (40, 0.15))):
    acc = np.zeros((h, w), np.float32)
    for cells, amp in scales:
        small = rng.random((max(2, h // cells), max(2, w // cells))).astype(np.float32)
        acc += amp * np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
    acc = (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)
    return acc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image"); ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=8)
    ap.add_argument("--move", default="in", choices=["in", "out", "left", "right", "up"])
    ap.add_argument("--fx", default="dust")
    ap.add_argument("--glow", type=float, default=0.4)
    ap.add_argument("--rays-at", default="0.5,0.1")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    fx = set(a.fx.split(",")) if a.fx else set()
    rng = np.random.default_rng(a.seed)
    src = Image.open(a.image).convert("RGB")
    S = 1.18
    cw, ch = int(W * S), int(H * S)
    r = max(cw / src.width, ch / src.height)
    big = src.resize((int(src.width * r) + 1, int(src.height * r) + 1), Image.LANCZOS)
    l, t = (big.width - cw) // 2, (big.height - ch) // 2
    big = big.crop((l, t, l + cw, t + ch))
    bloomI = big.filter(ImageFilter.GaussianBlur(30))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = np.clip(1 - 0.32 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2), 0.6, 1)[..., None]

    # particles
    P = []
    spec = {"dust": (110, (1.2, 2.8), (255, 225, 160), (0, -8), 6),
            "sparkles": (90, (1.5, 3.8), (255, 236, 190), (0, -16), 6),
            "embers": (70, (1.6, 3.6), (255, 150, 60), (6, -34), 10),
            "wisps": (40, (3.0, 6.5), (150, 215, 255), (0, -3), 8),
            "snow": (260, (1.4, 4.4), (245, 248, 255), (30, 70), 10)}
    for k, (n, sz, col, v, jit) in spec.items():
        if k in fx:
            P.append(dict(col=np.array(col, np.float32), x=rng.uniform(0, W, n), y=rng.uniform(0, H, n),
                          s=rng.uniform(*sz, n), vx=v[0] + rng.normal(0, jit, n), vy=v[1] + rng.normal(0, jit / 2, n) * (1 + (k == "snow")),
                          ph=rng.uniform(0, 6.28, n), kind=k))
    fogA = noise_tex(W * 2, H, rng) if "fog" in fx else None
    fogB = noise_tex(W * 2, H, np.random.default_rng(a.seed + 3), ((4, 0.7), (10, 0.3))) if "fog" in fx else None
    fog_mask = np.clip((yy / H - 0.25) / 0.75, 0, 1) ** 0.8 if "fog" in fx else None
    if "rays" in fx:
        rx, ry = [float(v) for v in a.rays_at.split(",")]
        ang = np.arctan2(yy - ry * H, xx - rx * W)
        dist = np.sqrt((xx - rx * W) ** 2 + (yy - ry * H) ** 2) / W
        ray_fall = np.clip(1.1 - dist * 1.3, 0, 1) ** 1.6
        ray_n = rng.uniform(0, 6.28, 9); ray_f = rng.integers(5, 17, 9)
    frames = int(a.seconds * a.fps)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                           "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
    fl_seed = rng.uniform(0, 100)
    for f in range(frames):
        p = ease(f / max(frames - 1, 1)); tt = f / a.fps
        z = {"in": 1.0 + 0.13 * p, "out": 1.13 - 0.13 * p}.get(a.move, 1.08)
        vw, vh = cw / z / S, ch / z / S
        cx = cw / 2 + {"left": 1, "right": -1}.get(a.move, 0) * (p - 0.5) * (cw - vw) * 0.9
        cy = ch / 2 + ((0.5 - p) * (ch - vh) * 0.9 if a.move == "up" else 0)
        x0, y0 = cx - vw / 2, cy - vh / 2
        box = (x0, y0, x0 + vw, y0 + vh)
        img = np.asarray(big.transform((W, H), Image.EXTENT, box, Image.BICUBIC)).astype(np.float32)
        bl = np.asarray(bloomI.transform((W, H), Image.EXTENT, box, Image.BILINEAR)).astype(np.float32)
        if "flicker" in fx:
            b = 0.55 + 0.25 * np.sin(tt * 7.3 + fl_seed) + 0.15 * np.sin(tt * 13.1) + 0.1 * np.sin(tt * 3.7 + 1)
        else:
            b = 0.5 + 0.5 * np.sin(2 * np.pi * tt / 4.0)
        img = img + a.glow * 0.28 * b * np.maximum(bl - 105, 0)
        if fogA is not None:
            off1 = int((tt * 22) % W); off2 = int((tt * 9) % W)
            fog = 0.6 * fogA[:, off1:off1 + W] + 0.4 * fogB[:, W - off2: 2 * W - off2]
            fog = np.clip(fog * 1.3 - 0.35, 0, 1) * fog_mask * 0.42
            img = img * (1 - fog[..., None]) + np.array([200, 210, 225], np.float32) * fog[..., None] * 0.85
        if "rays" in fx:
            rot = tt * 0.025
            rays = sum(np.clip(np.sin((ang + rot) * fq + ph), 0, 1) ** 6 for fq, ph in zip(ray_f, ray_n)) / 3.0
            pulse = 0.75 + 0.25 * np.sin(tt * 0.9)
            img = img + (rays * ray_fall * pulse)[..., None] * np.array([255, 214, 140], np.float32) * 0.55
        img = img * vig
        for pt in P:
            k = pt["kind"]
            x = (pt["x"] + pt["vx"] * tt + 12 * np.sin(tt * 0.7 + pt["ph"])) % W
            y = (pt["y"] + pt["vy"] * tt) % H
            if k == "wisps":
                tw = 0.5 + 0.5 * np.sin(tt * 1.3 + pt["ph"])
            elif k == "snow":
                tw = np.full_like(x, 0.85)
            else:
                tw = 0.55 + 0.45 * np.sin(tt * 3 + pt["ph"])
            layer = np.zeros((H, W), np.float32)
            for xi, yi, si, wi in zip(x, y, pt["s"], tw):
                r0 = int(si * 3); xs, ys = int(xi), int(yi)
                xa, xb, ya, yb = max(xs - r0, 0), min(xs + r0 + 1, W), max(ys - r0, 0), min(ys + r0 + 1, H)
                if xa >= xb or ya >= yb:
                    continue
                gx, gy = np.meshgrid(np.arange(xa, xb) - xi, np.arange(ya, yb) - yi)
                layer[ya:yb, xa:xb] += wi * np.exp(-(gx ** 2 + gy ** 2) / (2 * (si * 0.8) ** 2))
            img = img + np.clip(layer, 0, 1.2)[..., None] * pt["col"] * 0.9
        ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode:
        sys.exit("ffmpeg failed")


if __name__ == "__main__":
    main()
