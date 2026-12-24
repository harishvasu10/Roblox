"""python lm_cut.py: from the full-length sound (source/v4_full_*.wav) and captions to the final length: clip 65 out (frames 2303-2357) and the 6 pictures after the scream out (4341-4346).
-> source/v3_voice_only.wav, v3_sfx_mix.wav, v3_voice_sfx.wav (mono, 48 kHz, 5032 pictures long), source/final_list.json (picture numbers), source/locker_man_captions_final.json. The uncut parts stay."""
import wave, array, json, math
S = "C:/Users/Admin/Downloads/roblox_studio_locker_man/source/"; SR = 48000; FR = SR // 30
P = list(range(0, 2303)) + list(range(2358, 4341)) + list(range(4347, 5093)); N = len(P); assert N == 5032; json.dump(P, open(S + "final_list.json", "w"))
def rd(n):
    w = wave.open(S + n); assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (SR, 1, 2); x = array.array("h", w.readframes(w.getnframes())); x.extend([0] * (5093 * FR - len(x))); return x[:5093 * FR]
def wr(n, x): w = wave.open(S + n, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes()); w.close()
def join(x, a, b, f, tail=0):
    """x without [a, b): short crossfade f; tail = the sounds before the cut ring out this long over what follows"""
    y = x[:a] + x[b:]; m = tail or f
    for i in range(m):
        o = x[a + i] * (1 - i / m); z = x[b + i] if tail else x[b + i] * i / m; y[a + i] = max(-32767, min(32767, round(o + z)))
    return y
s = lambda t: round(t * SR); V, E = rd("v4_full_voice.wav"), rd("v4_full_sfx.wav")
V = join(V, s(144.62), s(144.82), s(.005)); V = join(V, s(76.633), s(76.633) + 55 * FR, s(.005))
E = join(E, 4341 * FR, 4347 * FR, 0, s(.18)); E = join(E, 2303 * FR, 2358 * FR, 0, s(.5)); assert len(V) == len(E) == N * FR, (len(V), len(E))
L = 10 ** (-1.5 / 20) * 32768; T = array.array("h", [0]) * len(V); low = 0
for i in range(len(V)):
    t = V[i] + E[i]
    if abs(t) > L and abs(V[i]) < L: t = math.copysign(L, t); low += 1
    elif abs(t) > L: t = V[i]
    T[i] = round(t); E[i] = max(-32767, min(32767, T[i] - V[i]))
wr("v3_voice_only.wav", V); wr("v3_sfx_mix.wav", E); wr("v3_voice_sfx.wav", T); print("length", len(T) / SR, "s, samples held", low, "peak", round(20 * math.log10(max(map(abs, T)) / 32768), 2))
def new(t): return t if t < 2303 / 30 else max(2303 / 30, t - 55 / 30) if t < 4341 / 30 else t - 61 / 30 if t >= 4347 / 30 else (4341 - 55) / 30
C = json.load(open(S + "locker_man_captions.json", encoding="utf-8")); o = [dict(q) for q in C if q["clip"] != 65]
for q in o: q["start"], q["end"] = round(new(q["start"]), 3), round(new(q["end"]), 3)
for a, b in zip(o, o[1:]):   # two words at the same moment: the first one gets three pictures
    if b["start"] - a["start"] < .05: a["start"] = round(b["start"] - .1, 3)
for a, b in zip(o, o[1:]): a["end"] = min(a["end"], b["start"]) if b["start"] > a["start"] else a["end"]; assert a["end"] > a["start"] and b["start"] >= a["end"] - 1e-6, (a, b)
o[-1]["end"] = round(N / 30, 3); json.dump(o, open(S + "locker_man_captions_final.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("captions", len(C), "->", len(o))
for n in (64, 66, 100, 130, 131, 153): q = [x for x in o if x["clip"] == n]; print(n, " ".join(f'{x["text"]}@{x["start"]}' for x in q)[:230])
