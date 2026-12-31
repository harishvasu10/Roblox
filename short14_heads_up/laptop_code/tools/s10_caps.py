"""python s10_caps.py -> source/s10_captions.json: one word at a time, exact times, colour = who speaks."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
R = r"SHORT14_FOLDER" + "\\"; C = json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8")); W = json.load(open(R + "source/film/backwards_words_exact.json", encoding="utf-8")); END = 4993 / 30
COL = {"narrator": "#ffffff", "hero": "#ffffff", "inkjaw": "#FF1414", "dad": "#38C4FF", "crowd": "#FF9200"}; NAMES = {"i", "i'm", "i'd", "inkjaw", "jake", "dad", "backwards", "dictionary", "h"}
out = []
for k, w in enumerate(W):
    t = re.sub(r"[^\w'?!-]", "", w["word"].replace("\u2019", "'").replace("\u2018", "'")).strip("-'"); 
    if not t: continue
    low = t.lower().rstrip("?!"); n = next(c["n"] for c in reversed(C) if w["start"] >= c["start"] - .1)
    keep = t.isupper() and (len(t) > 1 or n in range(74, 185)) or low in NAMES and not (low == "backwards" and n == 179) or low == "a" and w["speaker"] == "hero" and w["word"].strip('"\u201c\u201d').startswith("A.")
    if t == "A" and not w["word"].strip('"\u201c\u201d')[1:2] in (".", "!", ","): keep = False
    out.append({"text": t if keep else t.lower(), "speaker": w["speaker"], "color": COL[w["speaker"]], "clip": n, "start": w["start"], "end": w["end"]})
for i in range(len(out) - 1): out[i + 1]["start"] = max(out[i + 1]["start"], round(out[i]["start"] + .1, 3))
for i, o in enumerate(out): o["end"] = round(min(out[i + 1]["start"], o["end"] + .45) if i + 1 < len(out) else END, 3)
json.dump(out, open(R + "source/s10_captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
A = " ".join(re.sub(r"[^a-z0-9]", "", w["word"].lower()) for w in W).split(); B = " ".join(re.sub(r"[^a-z0-9]", "", c.lower()) for q in C for c in q["words"].split()).split()
print(len(out), "words; same as the clip plan:", A == B, "; zero length:", [o["text"] for o in out if o["end"] <= o["start"]], "; Typo in text:", any("typo" in o["text"].lower() for o in out))
s = None
for o in out:
    if o["clip"] != s: print(f"\n{o['clip']}:", end=" "); s = o["clip"]
    print(o["text"] + ("" if o["speaker"] in ("narrator",) else "<" + o["speaker"][0] + ">"), end=" ")
