"""python bf_caps.py -> source/bf_captions.json: one word at a time, times from the word list, spelling from the clip plan, colour = who speaks."""
import json, re, difflib, sys
sys.stdout.reconfigure(encoding="utf-8")
R = r"SHORT14_FOLDER" + "\\"; C = json.load(open(R + "kit/studio_brief/butterfingers_full_clips.json", encoding="utf-8")); W = json.load(open(R + "kit/voice/butterfingers_word_times.json", encoding="utf-8")); END = 5070 / 30
WHO = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}; COL = {"narrator": "#ffffff", "hero": "#ffffff", "lily": "#fa89ac", "lullaby": "#fc5a5f", "grandma": "#ffd27a", "sam": "#ff9f43", "boy": "#7dc8fc"}
key = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); out = []; q = False; A0 = []
for c in C:
    for raw in c["words"].replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'").split():
        if raw.startswith('"'): q = True
        who = WHO.get(str(c["n"]), "hero") if q else "narrator"; quoted = q
        if raw.rstrip(".,!?").endswith('"') or raw.endswith('"'): q = False
        t = re.sub(r"[^\w'?!-]", "", raw).strip("-'"); k = key(raw)
        if not k: continue
        out.append({"text": t if t[:1].isupper() and k in ("i", "im", "ive", "lily", "sam", "grandma", "grandmas", "rosie", "lullaby", "mr", "butterfingers", "lilys") or t.isupper() and len(t) > 1 else t.lower(), "speaker": who, "color": COL[who], "clip": c["n"], "quoted": quoted})
SAY = {25: "lily", 31: "grandma", 44: "lullaby", 59: "sam", 90: "grandma", 93: "lily", 118: "lullaby", 144: "boy", 145: "boy"}
for o in out:
    if o["clip"] in SAY and not (o["clip"] == 31 and key(o["text"]) in ("she", "said") or o["clip"] == 93 and key(o["text"]) in ("lily", "said")): o["speaker"] = SAY[o["clip"]]; o["color"] = COL[o["speaker"]]
A, B = [key(o["text"]) for o in out], [key(w[2]) for w in W]; ok = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if tag == "equal":
        for i, j in zip(range(i1, i2), range(j1, j2)): out[i]["start"], out[i]["end"] = W[j][:2]; ok += 1
    elif i2 > i1:
        a = W[j1][0] if j2 > j1 else W[j1 - 1][1]; b = W[j2 - 1][1] if j2 > j1 else W[j1][0]; print("not the same:", A[i1:i2], "|", B[j1:j2], a, b)
        for i in range(i1, i2): out[i]["start"], out[i]["end"] = a + (b - a) * (i - i1) / (i2 - i1), a + (b - a) * (i - i1 + 1) / (i2 - i1)
for i in range(len(out) - 1): out[i + 1]["start"] = max(out[i + 1]["start"], round(out[i]["start"] + .1, 3))
for i, o in enumerate(out): o["end"] = round(min(out[i + 1]["start"], o["end"] + .45) if i + 1 < len(out) else END, 3)
off = [(o["text"], o["clip"], o["start"]) for o in out if not C[o["clip"] - 1]["start"] - .15 <= o["start"] <= C[o["clip"] - 1]["end"] + .05]
json.dump(out, open(R + "source/bf_captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print(len(out), "words, matched", ok, "zero", [o["text"] for o in out if o["end"] <= o["start"]], "outside", off)
if not WHO:
    for c in C:
        if '"' in c["words"].replace("\u201c", '"').replace("\u201d", '"'): print(c["n"], c["words"])
    print(" | ".join(f'{c["n"]}: {c["words"]}' for c in C))
