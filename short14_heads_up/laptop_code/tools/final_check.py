"""python final_check.py <file in the project folder>: the finished 4K, read from the file itself: size, frames, tags, caption colours, pictures = our pictures at start, middle, end"""
import sys, os, subprocess, json, re
from PIL import Image, ImageStat, ImageChops
NAME = sys.argv[1]; sys.argv = ["x", "none"]; exec(open("v2_final.py", encoding="utf-8").read().split('if __name__ == "__main__":')[0])
P = R + NAME; print(probe(P, "-show_entries", "stream=codec_name,profile,width,height,nb_frames,r_frame_rate,duration,bit_rate,pix_fmt,color_space,color_primaries,color_transfer,color_range,start_time", "-of", "compact"))
def grab(f):
    o = R + f"look\\g_{f:04d}.png"; subprocess.run([FF, "-y", "-v", "error", "-ss", f"{max(0, f / 30 - .004):.4f}", "-i", P, "-frames:v", "1", "-vf", "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24", o], check=True, cwd=F); return Image.open(o).convert("RGB")
seen = {}
for i in range(END):
    c = CP[i]
    if c and c["color"] not in seen and i > round(c["start"] * 30) + 1: seen[c["color"]] = (i, c["text"], c["speaker"])
for col, (f, t, s) in list(seen.items()):
    im = grab(f); w, y = word4(t, col); want = tuple(int(col[k:k + 2], 16) for k in (1, 3, 5)); px = []; wp = w.load(); ip = im.load()
    for yy in range(12, w.height - 12, 3):
        for xx in range(12, w.width - 12, 3):
            if all(wp[xx + a, yy + b] == want + (255,) for a, b in ((0, 0), (9, 0), (-9, 0), (0, 9), (0, -9))): px.append(ip[xx, yy + y])
    m = [sorted(p[k] for p in px)[len(px) // 2] for k in range(3)]; ex = [(min(p[k] for p in px), max(p[k] for p in px)) for k in range(3)]; print(s, col, "wanted", want, "frame", f, repr(t), "middle of the letters", m, "from..to", ex, "points", len(px), flush=True)
    if col.upper() == "#FF1414": im.save(R + "look\\red_full.png"); im.crop((400, 2380, 1760, 2800)).save(R + "look\\red_crop.png")
for f in (0, 1, 918, 2541, 3199, 4480, 5069):
    im = grab(f); d = sum(ImageStat.Stat(ImageChops.difference(im, big(f))).mean) / 3; n = [round(sum(ImageStat.Stat(ImageChops.difference(im.resize((540, 960)), big(g).resize((540, 960)))).mean) / 3, 2) for g in (max(0, f - 1), f, min(END - 1, f + 1))]; print("frame", f, "difference to our picture", round(d, 2), "with the picture before, the same, after:", n, flush=True)
