# blender -b --factory-startup --python-exit-code 1 -P lm_sfx_v2.py -> source/v2_sfx_mix.wav, v2_voice_sfx.wav, v2_cues.txt. Sound of review v2, the whole film.
# Clips 1-5 and 29-46 = the approved sample sounds (lm_sfx_cs.py). Everywhere else the creature's old code-made sounds (screech, moan, slither, growl, its laugh, creak)
# are swapped for pieces of the recordings in source/creepy, at the same moments and levels.
T_ = r"C:\Users\Admin\Downloads\roblox_studio_locker_man\tools" + "\\"
Y_ = open(T_ + "lm_sfx.py", encoding="utf-8").read(); Q_ = open(T_ + "lm_sfx_cs.py", encoding="utf-8").read()
NEW = '''
def _cr(name, a, d, fi=.05, fo=.15):
    x = aud.Sound.file(B + "source\\\\creepy\\\\" + name + ".mp3").rechannel(1).resample(SR, 2).data()[:, 0].astype(float); n = int(d * SR); x = x[int(a * SR):int(a * SR) + n]
    assert len(x) > .5 * n, (name, a, d, len(x) / SR); return fade(norm(x), min(fi, d / 4), min(fo, d / 3))
_turn = {}
def _next(kind, l): i = _turn.get(kind, 0); _turn[kind] = i + 1; return l[i % len(l)]
USED = []
def screech(d=.7, f=520):
    if d <= .55: n, a = _next("s", [("bones_a", .75), ("bones_b", 1.06), ("bones_a", 1.33), ("bones_b", 1.50)])
    else: n, a = _next("l", [("rise_a", 1.3), ("rise_b", .6), ("jaw_a", .3)] if d < 1.2 else [("rise_a", 1.2), ("rise_b", .5)])
    USED.append((n, a, d)); return _cr(n, a, d)
def moan(d=.8): n, a = _next("m", [("breath_a", 1.4), ("breath_b", 1.0)]); USED.append((n, a, d)); return _cr(n, a, d, .2, .3)
def slither(d): n, a = _next("a", [("arms_a", .8), ("arms_b", 1.4)]) if d <= 1.2 else ("arms_a", .5); USED.append((n, a, d)); return _cr(n, a, d, .06, .25)
def growl(d, f=50): n, a = _next("g", [("breath_b", 1.6), ("breath_a", 2.0), ("jaw_a", .3)]) if d < 1.2 else ("breath_b", 1.0); USED.append((n, a, d)); return _cr(n, a, d, .08, .25)
def creak(d, f=100): n, a = _next("k", [("bones_a", 1.92), ("bones_b", .60)]); USED.append((n, a, .25)); return _cr(n, a, .25, .004, .12)
def mlaugh(d): n, a = _next("h", LAUGH); USED.append((n, a, d)); return _cr(n, a, d, .04, .3)
def _loud(n):
    x = aud.Sound.file(B + "source\\\\creepy\\\\" + n + ".mp3").rechannel(1).resample(SR, 2).data()[:, 0].astype(float); h = int(.1 * SR); e = [float(np.sqrt(np.mean(x[i:i + h] ** 2))) for i in range(0, len(x) - h, h)]; w = 14
    s = [sum(e[i:i + w]) for i in range(max(1, len(e) - w))]; print("creepy", n, round(len(x) / SR, 2), "s, loudest 1.4 s starts", s.index(max(s)) / 10, flush=True); return s.index(max(s)) / 10
LAUGH = [("laugh_a", _loud("laugh_a")), ("laugh_b", _loud("laugh_b"))]
# ---- 1 to 5'''
assert Y_.count("\n# ---- 1 to 5\n") == 1; Y_ = Y_.replace("\n# ---- 1 to 5\n", NEW + "\n")
a0 = Q_.index("a_, b_ = Z.split"); assert Q_.count("lm_sfx.py\", encoding") == 1
Q_ = "Z = Y_; " + Q_[a0:]
for u, v in (('o.replace("lm_", "cs_")', 'o.replace("lm_", "v2_")'),): assert Q_.count(u) == 1; Q_ = Q_.replace(u, v)
exec(Q_)
print("creature pieces used:", len(USED), sorted({q[0] for q in USED}))
bad = [q for q in NOTE if any(w in str(q).lower() for w in ("slither", "moan", "growl from"))]; print("old notes left:", bad[:5])
