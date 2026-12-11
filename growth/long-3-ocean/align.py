#!/usr/bin/env python3
"""Split a narration take into its script lines.
Candidates = every silence >= 0.25 s. Dynamic programming picks n-1 of them so that each
segment's length matches its line's character count, preferring long pauses.
Writes segs/<name>.json = [[start, end], ...] and prints the worst-fitting lines."""
import json, re, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def silences(f, d=0.25):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', f'silencedetect=noise=-38dB:d={d}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    T = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', out).group(3)) + 60 * int(re.search(r'Duration: (\d+):(\d+)', out).group(2))
    return list(zip(st, en)), T

def align(f, texts):
    sil, T = silences(f)
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] >= T - 0.05 else T
    cands = [s for s in sil if s[0] > lead + 0.1 and s[1] < tail - 0.1]
    n = len(texts); L = [max(len(t), 4) for t in texts]
    speech = (tail - lead) - sum(b - a for a, b in cands) * 0.0
    k = (tail - lead) / sum(L)
    # points: index 0 = start, candidates 1..m, m+1 = end ; boundary time = middle of silence
    pts = [(lead, lead)] + cands + [(tail, tail)]
    m = len(pts)
    INF = 1e18
    # dp[j][p] = best cost with j lines ending at point p
    dp = [[INF] * m for _ in range(n + 1)]; bk = [[-1] * m for _ in range(n + 1)]
    dp[0][0] = 0
    for j in range(1, n + 1):
        for p in range(1, m):
            if j == n and p != m - 1: continue
            if j < n and p == m - 1: continue
            gap = pts[p][1] - pts[p][0]
            best, arg = INF, -1
            for q in range(max(0, p - 40), p):
                if dp[j - 1][q] >= INF: continue
                d = pts[p][0] - pts[q][1]
                e = k * L[j - 1]
                c = dp[j - 1][q] + ((d - e) / (0.35 * e + 0.6)) ** 2 - 3.0 * min(gap, 1.5)
                if c < best: best, arg = c, q
            dp[j][p], bk[j][p] = best, arg
    segs, p = [], m - 1
    for j in range(n, 0, -1):
        q = bk[j][p]; segs.append([round(max(0, pts[q][1] - 0.05), 3), round(pts[p][0] + 0.08, 3)]); p = q
    segs.reverse()
    return segs, k

if __name__ == '__main__':
    lines = json.load(open('lines.json'))
    en = [x for k, h, x in lines if k == 'E']; ar = [x for k, h, x in lines if k == 'A']
    jobs = {'en1': en[0:56], 'en2': en[56:90], 'en3': en[90:110], 'ar': ar}
    os.makedirs('segs', exist_ok=True)
    for name, texts in jobs.items():
        segs, k = align(f'voice/{name}.mp3', texts)
        json.dump(segs, open(f'segs/{name}.json', 'w'))
        r = [((b - a) / (k * max(len(t), 4)), i, t[:40]) for i, ((a, b), t) in enumerate(zip(segs, texts))]
        r.sort()
        print(name, len(segs), 'worst:', [(round(x, 2), i, t) for x, i, t in r[:2] + r[-2:]])
