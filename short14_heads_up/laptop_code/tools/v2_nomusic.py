"""(Blender's python) v2_nomusic.py : voice (Water Wuggy) + effects, no song -> source/Winner Pays sound without music.wav, same length, held at -1 dBFS."""
import wave
import numpy as np
S = "SHORT14_FOLDER/source/"
def rd(n): w = wave.open(S + n); assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (48000, 2, 2); return np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2).astype(np.float64) / 32768
q = rd("s12_voice_v2_water_wuggy.wav") + rd("s12_sfx_v2.wav"); lim = 10 ** (-1 / 20); need = np.minimum(1, lim / np.maximum(np.abs(q).max(1), 1e-9)); w = 240
pad = np.pad(need, w, constant_values=1); N = len(q); mn = np.minimum.reduce([pad[i:i + N] for i in range(0, 2 * w + 1, 8)]); g = np.minimum(np.convolve(np.pad(mn, w, constant_values=1), np.ones(w) / w, "same")[w:-w], need); q *= g[:, None]
o = wave.open(S + "Winner Pays sound without music.wav", "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(48000); o.writeframes((q * 32767).round().astype("<i2").tobytes()); o.close(); print("ok", N / 48000, "s, peak", round(20 * np.log10(np.abs(q).max()), 2))
