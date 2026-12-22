# blender -b --factory-startup -P align.py : fit the 122 clip texts to the pauses of the real voice -> source/times.json
import aud, numpy as np, json, re
R = r"C:\Users\Admin\Downloads\roblox_studio_sample\source\\"; s = aud.Sound(R + "bubble_boy_full_voice_adam_1.35x.mp3"); rate = int(s.specs[0]); d = np.abs(s.data()).max(axis=1); L = len(d) / rate
h = rate // 100; e = np.array([np.sqrt(np.mean(d[i:i + h] ** 2)) for i in range(0, len(d) - h, h)]); db = 20 * np.log10(e + 1e-6); db = np.convolve(db, np.ones(3) / 3, "same")
C = json.load(open(R + "short07_bubble_boy_clips.json", encoding="utf-8"))
def syl(w):
    w = re.sub("[^a-z]", "", w.lower()); n = len(re.findall("[aeiouy]+", w)); n -= w.endswith("e") and not w.endswith("le") and n > 1; return max(1, n) + .12 * len(w)
W = [sum(syl(x) for x in c["text"].replace("-", " ").split()) + (1.1 if c["text"][-1] in ".?!\"" else .5 if c["text"][-1] == "," else 0) for c in C]
gaps = []; i = 0; q = db < -36
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 4: gaps.append((i / 100, j / 100))
        i = j
    else: i += 1
print("GAPS", len(gaps), "sound ends", gaps[-1])
end = gaps[-1][0] if gaps[-1][1] > L - .3 else L
# boundary candidates: end of each pause (next word starts), or any quiet dip
cand = [(b - .03, 1.0 + min(2.5, 9 * (b - a)), b - a) for a, b in gaps if b < end]
for k in range(3, len(db) - 3):
    if db[k] == db[k - 3:k + 4].min() and db[k] < -27 and not any(a - .02 <= k / 100 <= b + .02 for a, b in gaps): cand.append((k / 100, .15, 0))
cand.sort(); T = np.array([c[0] for c in cand]); N = len(C); rt = end / sum(W); INF = 1e18
# dp over clips: cost = duration mismatch (local) - pause reward by punctuation
D = np.full((N, len(cand)), INF); B = np.zeros((N, len(cand)), int); sc = rt
for n in range(N - 1):
    p = C[n]["text"][-1]; want = 1.0 if p in ".?!\"" else .7 if p == "," else .15; ex = W[n] * sc
    for k in range(len(cand)):
        rew = want * cand[k][1] * 1.3 - (0 if cand[k][2] > .08 or want < .5 else 1.6)
        if n == 0: D[n, k] = ((T[k] - ex) / (.16 * ex + .08)) ** 2 - rew; continue
        lo = max(0, np.searchsorted(T, T[k] - 3.2));
        if lo >= k: continue
        du = T[k] - T[lo:k]; c = D[n - 1, lo:k] + ((du - ex) / (.16 * ex + .08)) ** 2; m = c.argmin(); D[n, k] = c[m] - rew; B[n, k] = lo + m
last = D[N - 2] + ((end - T - W[-1] * sc) / (.16 * W[-1] * sc + .08)) ** 2; k = int(last.argmin()); out = [k]
for n in range(N - 2, 0, -1): k = B[n, k]; out.append(k)
out = out[::-1]; t = [0.0] + [float(T[k]) for k in out] + [round(L, 3)]
for n in range(N): print("CLIP %3d %7.2f %5.2f exp %.2f pause %.2f  %s" % (n + 1, t[n], t[n + 1] - t[n], W[n] * sc, cand[out[n]][2] if n < N - 1 else 0, C[n]["text"]))
json.dump({"t": [round(x, 3) for x in t], "text": [c["text"] for c in C]}, open(R + "times.json", "w"), indent=0)
