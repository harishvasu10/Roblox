#!/usr/bin/env python3
"""Measures the clip lengths in a finished video and compares them with Baseplate's.

  python3 check_cuts.py our_short.mp4 [--out report.md] [--csv cuts.csv]

Needs ffmpeg and numpy. Same cut detector that measured Baseplate's Shorts: a cut is a frame whose
difference to the previous frame jumps far above its neighbours. The caption band is ignored.
Whip pans and dips to black count as a change. Slow crossfades can be missed, so look at any clip
it reports as very long.
"""
import argparse, json, os, subprocess, sys
import numpy as np

W, H, FPS = 36, 64, 30
HERE = os.path.dirname(os.path.abspath(__file__))


def frames(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", f"fps={FPS},scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE)
    if p.returncode or not p.stdout:
        sys.exit(f"ffmpeg could not read {path}")
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3)


def find_cuts(f):
    n = len(f)
    rows = np.r_[0:38, 52:64]                              # skip the caption band
    g = f[:, rows]
    D = np.zeros(n)
    D[1:] = np.abs(g[1:].astype(np.int16) - g[:-1]).mean((1, 2, 3))
    code = (g[..., 0] >> 6) * 16 + (g[..., 1] >> 6) * 4 + (g[..., 2] >> 6)
    band = np.where(rows < 21, 0, np.where(rows < 38, 1, 2))[None, :, None] * 64
    code = (code + band).reshape(n, -1)
    hist = np.stack([np.bincount(c, minlength=192) for c in code]) / code.shape[1]
    Hd = np.zeros(n)
    Hd[1:] = np.abs(hist[1:] - hist[:-1]).sum(1) / 2
    L = f[..., 0].mean((1, 2))
    cuts = []
    for k in range(1, n):
        nb = np.sort(np.r_[D[max(1, k - 6):k], D[k + 1:k + 7]])
        if not len(nb):
            continue
        med = nb[len(nb) // 2]
        if D[k] < max(D[max(1, k - 3):k].max(initial=0), D[k + 1:k + 4].max(initial=0)):
            continue
        if (D[k] > 9 and D[k] > 3 * med + 4) or (D[k] > 1.8 * med + 8 and D[k] > 16 and Hd[k] > .11):
            cuts.append(k)
    for k in range(8, n - 8):                              # dips to black count as a change
        a, b = L[max(0, k - 25):k].max(), L[k:k + 25].max()
        if L[k] < .45 * min(a, b) and min(a, b) > 18 and L[k] == L[k - 8:k + 9].min() and all(abs(c - k) >= 12 for c in cuts):
            cuts.append(k)
    y = f.mean(3)                                          # whip pans: the picture smears, then a new one lands
    S = np.abs(np.diff(y[:, rows], axis=1)).mean((1, 2)) + np.abs(np.diff(y[:, rows], axis=2)).mean((1, 2))
    for k in range(12, n - 12):
        a, b = np.median(S[k - 12:k - 5]), np.median(S[k + 6:k + 13])
        if S[k] < .72 * min(a, b) and S[k] == S[k - 6:k + 7].min() and D[k - 5:k + 6].max() > 10 and all(abs(c - k) >= 10 for c in cuts):
            cuts.append(k)
    out = []
    for k in sorted(cuts):
        if k / FPS > .3 and (not out or (k - out[-1]) / FPS > .12):
            out.append(k)
    return [k / FPS for k in out], n / FPS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--out"); ap.add_argument("--csv")
    a = ap.parse_args()
    R = json.load(open(os.path.join(HERE, "baseplate_rules.json")))
    cuts, end = find_cuts(frames(a.video))
    b = [0.0] + cuts + [end]
    d = np.diff(b)
    ref = R["measured"]
    rows = []
    for s in R["sections"]:
        lo = rows[-1][-1] if rows else 0
        hi = s["until"] * end
        x = [q for t, q in zip(b, d) if lo <= t < hi]
        rows.append((s["name"], len(x), f"{np.mean(x):.2f} s" if x else "none", f"{s['measured_avg']:.2f} s", hi))
    long_ = [(t, q) for t, q in zip(b, d) if q > ref["hold_limit"]]
    txt = [f"# Clip timing check: {os.path.basename(a.video)}", "",
           "| | Ours | Baseplate |", "|---|---|---|",
           f"| Clips per minute | {len(d) / end * 60:.0f} | {ref['clips_per_minute']:.0f} |",
           f"| Average clip | {d.mean():.2f} s | {ref['average']:.2f} s |",
           f"| Middle value | {np.median(d):.2f} s | {ref['median']:.2f} s |",
           f"| Clips over {ref['hold_limit']:.0f} s | {100 * len(long_) / len(d):.0f}% | {ref['share_over_hold_limit']:.0f}% |", "",
           "| Part | Our clips | Our average | Baseplate average |", "|---|---|---|---|"]
    txt += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |" for r in rows]
    txt += ["", f"## Clips over {ref['hold_limit']:.0f} s (split these first, or check for a soft transition)", ""]
    txt += [f"- {int(t // 60)}:{t % 60:05.2f} for {q:.1f} s" for t, q in long_] or ["- None."]
    txt = "\n".join(txt) + "\n"
    print(txt)
    if a.out:
        open(a.out, "w").write(txt)
    if a.csv:
        open(a.csv, "w").write("clip,start,seconds\n" + "".join(f"{i + 1},{t:.2f},{q:.2f}\n" for i, (t, q) in enumerate(zip(b, d))))


if __name__ == "__main__":
    main()
