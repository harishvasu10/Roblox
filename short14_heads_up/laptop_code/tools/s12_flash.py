"""Looks for one wrong picture inside a clip: python (Blender's) s12_flash.py <folder>. Uses the small grey pictures of s12_motion.py.
flash = picture differs from both neighbours, who are alike. frozen = 3 or more same pictures. old = first picture of a clip is still the place before."""
import sys, os, json, numpy as np
R = r"SHORT14_FOLDER" + "\\"; S = [c["startFrame"] for c in json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8"))] + [5229]
a = np.memmap(os.environ["TEMP"] + "\\s12_gray_" + sys.argv[1], np.uint8, "r").reshape(5229, 384, 216)[:, ::3, ::3].astype(np.int16)
d1 = np.abs(a[1:] - a[:-1]).mean((1, 2)); d2 = np.abs(a[2:] - a[:-2]).mean((1, 2)); fl, fr, old, run = [], [], [], 0
for n in range(len(S) - 1):
    s, e = S[n], S[n + 1]
    for i in range(s + 1, e - 1):
        if min(d1[i - 1], d1[i]) > 7 and min(d1[i - 1], d1[i]) > 1.8 * d2[i - 1]: fl.append((n + 1, i, round(float(d1[i - 1]), 1), round(float(d2[i - 1]), 1)))
    run = 0
    for i in range(s, e - 1):
        run = run + 1 if d1[i] < .05 else 0
        if run == 2: fr.append((n + 1, i))
    if s and d1[s - 1] < d1[s] * .6 and d1[s] > 12: old.append((n + 1, s, round(float(d1[s - 1]), 1), round(float(d1[s]), 1)))
    j = [(i, round(float(d1[i]), 1)) for i in range(s, e - 1) if d1[i] > 30 and d1[i] > 4 * np.median(d1[s:e - 1])]
    if j: print("jump in clip", n + 1, j[:4])
print("flash", fl); print("frozen", fr); print("old first picture", old); print("mean light of clips under 45:", [(n + 1, round(float(a[S[n]:S[n + 1]].mean()))) for n in range(153) if a[S[n]:S[n + 1]].mean() < 45])
