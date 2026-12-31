"""(python of Blender) s10_stems.py -> folder 'Backwards sound files': voice, effects, song, and the finished sound without music (same limiter as the film). Changes nothing in source/."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(HERE + "\\s10_limit.py", encoding="utf-8").read(); exec(src[:src.index("X = read(")])
O = os.path.dirname(HERE) + "\\Backwards sound files\\"; os.makedirs(O, exist_ok=True)
V, S, M, X = (read(R + f"s10_{n}.wav") for n in ("voice", "sfx", "music", "mix")); print("mix minus the three parts, biggest rest", db(np.abs(X - V - S - M).max()), "dB")
for n, a in (("Backwards voice", V), ("Backwards effects", S), ("Backwards song", M)): save(O + n + ".wav", a); print(n, len(a) / 48000, "s, peak", db(np.abs(a).max()))
T = R; X0 = V + S; _s = save; _r = read
def read(p): return X0 if p.endswith("s10_mix.wav") else _r(p.replace(R + "s10_mix_tp.wav", O + "Backwards without music.wav"))
def save(p, x): _s(p.replace(R + "s10_mix_tp.wav", O + "Backwards without music.wav"), x)
exec(src[src.index("X = read("):src.index("for br in")])
