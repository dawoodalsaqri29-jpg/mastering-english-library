#!/usr/bin/env python3
"""Local fixes on generated stills (no new credits): dim oversized flames, desaturate a blood-like red,
darken daylight windows, clone a second candle. Writes img/<id>.png from img/<id>_raw.png."""
import numpy as np, cv2, os, sys
from PIL import Image, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img")

def load(n): return np.asarray(Image.open(f"{D}/{n}").convert("RGB")).astype(np.float32)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f"{D}/{n}")

def dim_flame(a, box, strength=0.8):
    x0, y0, x1, y1 = box
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = 0.3 * r + 0.59 * g + 0.11 * b
    m = ((lum > 150) & (r - b > 40)).astype(np.float32)
    box_m = np.zeros_like(m); box_m[y0:y1, x0:x1] = 1
    box_m = cv2.GaussianBlur(box_m, (0, 0), 25)
    m = cv2.GaussianBlur(m, (0, 0), 6) * box_m
    m = np.clip(m * 1.4, 0, 1)[..., None]
    dim = a * np.array([0.42, 0.2, 0.12])  # keep the brush texture, burn it down to a weak red glow
    return a * (1 - strength * m) + dim * (strength * m)

def fix_flames():
    a = load("S29_raw.png"); save(dim_flame(a, (1150, 760, 1400, 1160)), "S29.png")
    a = load("S31_raw.png"); save(dim_flame(a, (1150, 900, 1450, 1250)), "S31.png")
    a = load("S32_raw.png"); save(dim_flame(a, (1130, 700, 1300, 1020), 0.7), "S32.png")

def fix_s27():  # red trail on the snow reads like blood: cover it with clean snow copied from the left, keep the cloak heap
    a = load("S27_raw.png")
    hsv = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2HSV)
    red = (((hsv[..., 0] < 14) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 40)).astype(np.uint8)
    red[:1000] = 0
    trail = red.copy(); trail[:, :1500] = 0
    trail = cv2.dilate(trail, np.ones((45, 45), np.uint8)).astype(np.float32)
    ramp = np.clip((np.arange(trail.shape[1]) - 1480) / 60.0, 0, 1)  # soft start right of the cloak heap
    trail = trail * ramp[None, :]
    alpha = cv2.GaussianBlur(trail, (0, 0), 12)[..., None]
    alpha = np.clip(alpha * 1.6, 0, 1)
    snow = a.copy()
    base = a[1100:1440, 0:1000]                     # clean snow left of the sword
    src = np.concatenate([base[:, ::-1], base], 1)[:, :1110]
    snow[1100:1440, 1450:2560] = src
    out = a * (1 - alpha) + snow * alpha
    heap = red.copy(); heap[:, 1540:] = 0
    heap = cv2.GaussianBlur(heap.astype(np.float32), (0, 0), 3)[..., None]
    gray = out.mean(-1, keepdims=True)
    save(out * (1 - heap) + (0.6 * out + 0.4 * gray) * heap, "S27.png")

def fix_s33():  # daylight behind -> dim hall, keep the light on hands/candle
    a = load("S33_raw.png")
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = 0.5 * w, 0.72 * h
    d = np.sqrt(((xx - cx) / (0.55 * w)) ** 2 + ((yy - cy) / (0.6 * h)) ** 2)
    v = np.clip(1.15 - 0.75 * d, 0.32, 1)[..., None]
    a = a * v * np.array([1.0, 0.93, 0.85])
    save(a, "S33.png")

def night_window(src, dst, box):  # darken a daylight window to a night-blue
    a = load(src)
    x0, y0, x1, y1 = box
    m = np.zeros(a.shape[:2], np.float32); m[y0:y1, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
    night = a * np.array([0.28, 0.34, 0.55])
    save(a * (1 - m) + night * m, dst)

def two_candles():
    a = load("S37_raw.png")
    x0, y0, x1, y1 = 1180, 735, 1285, 965  # candle + flame
    patch = a[y0:y1, x0:x1].copy()
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    cv2.rectangle(m, (12, 52), (92, 222), 1, -1)       # body
    cv2.ellipse(m, (52, 40), (16, 40), 0, 0, 360, 1, -1)  # flame
    m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    out = a.copy()
    dx = 98
    out[y0:y1, x0 + dx:x1 + dx] = patch * m + out[y0:y1, x0 + dx:x1 + dx] * (1 - m)
    # warm glow around the new candle
    g = np.zeros(a.shape[:2], np.float32)
    cv2.circle(g, (x0 + dx + 52, y0 + 120), 70, 1, -1)
    g = cv2.GaussianBlur(g, (0, 0), 40)[..., None]
    out = out + g * np.array([60, 40, 10])
    save(out, "S37.png")

if __name__ == "__main__":
    fix_flames(); fix_s27(); fix_s33(); two_candles()
    night_window("S05_raw.png" if os.path.exists(f"{D}/S05_raw.png") else "S05.png", "S05.png", (0, 0, 1180, 1300))
    night_window("S06_raw.png" if os.path.exists(f"{D}/S06_raw.png") else "S06.png", "S06.png", (1580, 0, 2400, 1100))
    print("ok")
