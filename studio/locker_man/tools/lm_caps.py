"""python lm_caps.py -> source/locker_man_captions.json: one word at a time, times from word_times.json, spelling from the clip plan, colour = who speaks."""
import json, re, difflib, sys
sys.stdout.reconfigure(encoding="utf-8")
R = "../source/"; C = json.load(open(R + "locker_man_full_clips.json", encoding="utf-8")); W = json.load(open(R + "word_times.json", encoding="utf-8")); END = 5093 / 30
NUM = {"300": "three hundred", "80": "eighty", "10": "ten"}; T = []
for a, b, w in W:
    q = NUM.get(re.sub(r"\W", "", w), w).split()
    for i, x in enumerate(q): T.append([a + (b - a) * i / len(q), a + (b - a) * (i + 1) / len(q), x])
WHO = {16: "max", 21: "hero", 26: "lily", 27: "lily", 103: "lily", 108: "hero", 130: "hero", 146: "lily", 151: "hero"}; COL = {"narrator": "#ffffff", "hero": "#fccd37", "max": "#7dc8fc", "lily": "#fa89ac", "lockerman": "#fc7176"}
key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); out = []; q = False
for c in C:
    for raw in c["words"].replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'").split():
        if raw.startswith('"'): q = True
        who = WHO.get(c["n"], "lockerman") if q else "narrator"
        if raw.rstrip(".,!?").endswith('"') or raw.endswith('"'): q = False
        t = re.sub(r"[^\w'?-]", "", raw); k = key(raw)
        t = t if k in ("i", "im", "max", "lily", "lag") or t.isupper() and len(t) > 3 else t.lower()
        out.append({"text": t, "speaker": who, "color": COL[who], "line": c["n"] - 1, "clip": c["n"]})
for i in range(len(out) - 1):
    if out[i]["text"] == "locker" and out[i + 1]["text"] == "man": out[i]["text"], out[i + 1]["text"] = "Locker", "Man"
for o in out:
    if o["clip"] == 2 and o["text"] == "says": o["text"] = "Says"
A, B = [key(o["text"]) for o in out], [key(t[2]) for t in T]; ok = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if tag == "equal":
        for i, j in zip(range(i1, i2), range(j1, j2)): out[i]["start"], out[i]["end"] = T[j][:2]; ok += 1
    elif i2 > i1:
        a = T[j1][0] if j2 > j1 else (T[j1 - 1][1] if j1 else 0); b = T[j2 - 1][1] if j2 > j1 else (T[j1][0] if j1 < len(T) else END)
        print("not the same:", " ".join(A[i1:i2]), "|", " ".join(B[j1:j2]), round(a, 2), round(b, 2))
        for i in range(i1, i2): out[i]["start"], out[i]["end"] = a + (b - a) * (i - i1) / (i2 - i1), a + (b - a) * (i - i1 + 1) / (i2 - i1)
out[0]["start"] = 0
for i, o in enumerate(out): o["start"] = round(o["start"], 3); o["score"] = 1.0
for i, o in enumerate(out): o["end"] = round(out[i + 1]["start"], 3) if i + 1 < len(out) else round(END, 3)
bad = [(o["text"], o["clip"], o["start"]) for o in out if o["end"] <= o["start"]]; off = []
for o in out:
    c = C[o["clip"] - 1]
    if not c["startFrame"] / 30 - .15 <= o["start"] <= (c["endFrame"] + 1) / 30 + .05: off.append((o["text"], o["clip"], o["start"], round(c["startFrame"] / 30, 2)))
json.dump(out, open(R + "locker_man_captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(out), "words, matched", ok, "zero length", bad, "\noutside their clip", off); print(" ".join(o["text"] + ("" if o["speaker"] == "narrator" else "(" + o["speaker"][0:2] + ")") for o in out))
