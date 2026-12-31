"""python s12_caps.py -> source/s12_captions.json: one word at a time, exact times, colour = who speaks."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; C = json.load(open(R + "kit/winner_pays_full_clips.json", encoding="utf-8")); NAME = (sys.argv + ["water_wuggy"])[1]; W = json.load(open(R + ("kit/winner_pays_words_exact.json" if NAME == "crookfinger" else f"kit/water_wuggy/winner_pays_words_{NAME}.json"), encoding="utf-8")); END = 5229 / 30
COL = {"narrator": "#ffffff", "hero": "#ffffff", "crookfinger": "#FF1414", "mom": "#FF4F9E", "walt": "#FF9A1F"}
NAMES = {"wuggy", "gluggy", "i", "i'm", "i'd", "i'll", "i've", "crookfinger", "crookfinger's", "walt", "walt's", "lily", "lily's", "mom", "mom's", "dan", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"}
print("speakers:", sorted({w["speaker"] for w in W}), "without colour:", sorted({w["speaker"] for w in W} - set(COL)))
out = []
for w, wn in zip(W, W[1:] + W[-1:]):
    t = re.sub(r"[^\w'?!-]", "", w["word"].replace("\u2019", "'").replace("\u2018", "'")).strip("-'")
    if not t: continue
    low = t.lower().rstrip("?!"); n = next((c["n"] for c in reversed(C) if w["start"] >= c["startFrame"] / 30 - .1), 1)
    keep = (t.isupper() and len(t) > 1) or low in NAMES or (low == "water" and wn["word"].lower()[:4] in ("wugg", "glug"))
    out.append({"text": t if keep else t.lower(), "speaker": w["speaker"], "color": COL.get(w["speaker"], "#ffffff"), "clip": n, "start": w["start"], "end": w["end"]})
for i in range(len(out) - 1): out[i + 1]["start"] = max(out[i + 1]["start"], round(out[i]["start"] + .1, 3))
for i, o in enumerate(out): o["end"] = round(min(out[i + 1]["start"], o["end"] + .45) if i + 1 < len(out) else END, 3)
json.dump(out, open(R + "source/s12_captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
z = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split()
A = z(" ".join(w["word"] for w in W)); B = z(" ".join(q.get("words") or "" for q in C)); print(len(out), "words; same as the clip plan:", A == B, len(A), len(B), "; zero length:", [o["text"] for o in out if o["end"] <= o["start"]])
if A != B: print("first difference", next(((i, A[i - 2:i + 4], B[i - 2:i + 4]) for i in range(min(len(A), len(B))) if A[i] != B[i]), "only the length"))
s = None
for o in out:
    if o["clip"] != s: print(f"\n{o['clip']}:", end=" "); s = o["clip"]
    print(o["text"] + ("" if o["speaker"] == "narrator" else "<" + o["speaker"][0] + ">"), end=" ")
