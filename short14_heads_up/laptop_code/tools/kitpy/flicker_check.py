#!/usr/bin/env python3
"""Find flicker in a finished film: compare every picture with both neighbours.

Camera and object movement is removed first (optical flow), so what is left is
something that is in one picture but in neither neighbour: flicker, a flash, a
wrong picture, or something very small and fast.

    python3 flicker_check.py film.mp4 outdir [--places 72]

Writes outdir/places_1.png, places_2.png, ...: the strongest places, each shown
as three pictures side by side (before, this one, after) with its film time.
LOOK at them: fast real movement (drops, confetti, a fist) shows up here too.
Needs ffmpeg, numpy, Pillow and opencv-python-headless.
"""
import argparse
import os
import subprocess
from concurrent.futures import ProcessPoolExecutor

import cv2
import numpy as np
from PIL import Image, ImageDraw

W, H = 216, 384          # size used for measuring
VW, VH = 432, 768        # size used for looking
CROP_W, CROP_H = 160, 190
PER_SHEET = 36


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
         "-show_entries", "stream=nb_read_packets,r_frame_rate",
         "-of", "default=nw=1", path],
        capture_output=True, text=True, check=True).stdout
    info = dict(line.split("=") for line in out.split())
    num, den = info["r_frame_rate"].split("/")
    return int(info["nb_read_packets"]), int(num) / int(den)


def read_gray(path, first, count, fps):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{first / fps:.6f}", "-i", path,
         "-frames:v", str(count), "-vf", f"scale={W}:{H}:flags=area",
         "-f", "rawvideo", "-pix_fmt", "gray", "-"],
        stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


def measure(job):
    """Rows of (picture, strength, x, y, difference to the picture before)."""
    path, first, count, fps = job
    cv2.setNumThreads(1)
    pics = read_gray(path, first, count, fps)
    flow = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32),
                         np.arange(H, dtype=np.float32))

    def left_over(pic, other):
        f = flow.calc(pic, other, None)
        moved = cv2.remap(other, gx + f[..., 0], gy + f[..., 1],
                          cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return cv2.absdiff(pic, moved).astype(np.float32)

    rows = []
    for i in range(1, len(pics) - 1):
        rest = np.minimum(left_over(pics[i], pics[i - 1]),
                          left_over(pics[i], pics[i + 1]))
        rest = cv2.blur(rest, (9, 9))
        y, x = np.unravel_index(rest.argmax(), rest.shape)
        rows.append((first + i, rest.max(), x * VW // W, y * VH // H,
                     cv2.absdiff(pics[i], pics[i - 1]).mean()))
    return rows


def pick(rows, places):
    cuts = {int(r[0]) for r in rows if r[4] > 30}
    chosen = []
    for n, strength, x, y, _ in sorted(rows, key=lambda r: -r[1]):
        near_edge = not (24 <= x <= VW - 26 and 24 <= y <= VH - 28)
        near_cut = any(k in cuts for k in range(n - 1, n + 3))
        if near_edge or near_cut or any(abs(n - c[0]) < 12 for c in chosen):
            continue
        chosen.append((n, x, y, strength))
        if len(chosen) == places:
            break
    return sorted(chosen)


def view(path, n, fps):
    """The pictures n-1, n, n+1 in viewing size."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{(n - 1) / fps:.6f}", "-i", path,
         "-frames:v", "3", "-vf", f"scale={VW}:{VH}",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, VH, VW, 3)


def sheets(path, chosen, fps, outdir):
    for s in range(0, len(chosen), PER_SHEET):
        page = Image.new("RGB", (2000, 1800))
        draw = ImageDraw.Draw(page)
        for k, (n, x, y, _) in enumerate(chosen[s:s + PER_SHEET]):
            px, py = (k % 4) * 500, (k // 4) * 200
            cx = min(max(0, x - CROP_W // 2), VW - CROP_W)
            cy = min(max(0, y - CROP_H // 2), VH - CROP_H)
            for j, pic in enumerate(view(path, n, fps)):
                part = pic[cy:cy + CROP_H, cx:cx + CROP_W]
                page.paste(Image.fromarray(part), (px + j * 163, py + 5))
            t = n / fps
            draw.text((px + 3, py + 6), f"{int(t // 60)}:{t % 60:05.2f}",
                      fill=(255, 0, 0))
        page.save(os.path.join(outdir, f"places_{s // PER_SHEET + 1}.png"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("film")
    ap.add_argument("outdir")
    ap.add_argument("--places", type=int, default=72)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    total, fps = probe(a.film)
    step = 300
    jobs = [(a.film, s, min(step + 2, total - s), fps)
            for s in range(0, total - 2, step)]
    with ProcessPoolExecutor() as pool:
        rows = [r for part in pool.map(measure, jobs) for r in part]

    chosen = pick(rows, a.places)
    sheets(a.film, chosen, fps, a.outdir)
    print(f"{total} pictures, {len(rows)} measured, {len(chosen)} places to look at:")
    for n, x, y, strength in sorted(chosen, key=lambda c: -c[3])[:15]:
        t = n / fps
        print(f"  {int(t // 60)}:{t % 60:05.2f}  strength {strength:.0f}  at {x},{y}")


if __name__ == "__main__":
    main()
