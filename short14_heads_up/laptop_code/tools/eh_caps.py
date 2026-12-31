"""python eh_caps.py -> source/eh_captions.json: one word at a time, exact times, colour = who speaks"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
R = "SHORT14_FOLDER/"; J = lambda p: json.load(open(R + p, encoding="utf-8")); C = J("kit/egg_hunt_full_clips.json"); C = C if isinstance(C, list) else C.get("clips") or list(C.values())[0]; W = J("kit/egg_hunt_words_exact.json"); END = C[-1]["endFrame"] / 30
COL = {"narrator": "#FFFFFF", "hero": "#FFFFFF", "clutchmaw": "#FF1414", "mom": "#FF4F9E", "brock": "#FF9A1F"}
NAMES = {"i", "i'm", "i'd", "i'll", "i've", "clutchmaw", "clutchmaw's", "ruby", "ruby's", "brock", "brock's", "max", "mom", "mom's", "dad", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"}
print("speakers:", sorted({w["speaker"] for w in W}), "without colour:", sorted({w["speaker"].lower() for w in W} - set(COL)))
out = []
for w in W:
    t = re.sub(r"[^\w'?!-]", "", w["word"].replace("\u2019", "'").replace("\u2018", "'")).strip("-'")
    if not t: continue
    low = t.lower().rstrip("?!"); n = next((c["n"] for c in reversed(C) if w["start"] >= c["startFrame"] / 30 - .1), 1)
    out.append({"text": t if (t.isupper() and len(t) > 1) or low in NAMES else t.lower(), "speaker": w["speaker"], "color": COL.get(w["speaker"].lower(), "#FFFFFF"), "clip": n, "start": w["start"], "end": w["end"]})
for i in range(len(out) - 1): out[i + 1]["start"] = max(out[i + 1]["start"], round(out[i]["start"] + .1, 3))
for i, o in enumerate(out): o["end"] = round(min(out[i + 1]["start"], o["end"] + .45) if i + 1 < len(out) else END, 3)
json.dump(out, open(R + "source/eh_captions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
z = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ").replace("\u2019", "")).split()
A, B = z(" ".join(w["word"] for w in W)), z(" ".join(c.get("text") or "" for c in C)); print(len(out), "words; same as the clip plan:", A == B, len(A), len(B), "; zero length:", [o["text"] for o in out if o["end"] <= o["start"]])
if A != B: print("first difference", next(((i, A[i - 2:i + 4], B[i - 2:i + 4]) for i in range(min(len(A), len(B))) if A[i] != B[i]), "only the length"))
caps = sorted({o["text"] for o in out if o["text"][0].isupper()}); print("capital letters:", caps, "| capital in the script but small here:", sorted({w["word"] for w in W if w["word"][0].isupper()} - set(caps))[:60])
