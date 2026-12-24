"""python lm_song_mix.py [dB]: voice and effects as they are + the song at -17 dB, constant, no ducking, no fade. Only if the sum passes -1 dBFS, those few samples are held under it (soft gain with 5 ms look ahead).
-> ../source/v3_voice_sfx_song.wav (stereo, 48 kHz) and ../locker_man_music_only.wav (the song at the level in the mix)"""
import sys, subprocess, wave, array, math, random
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"; F = R + "captions_kit/node_modules/@remotion/compositor-win32-x64-msvc/"; DB = float(sys.argv[1]) if len(sys.argv) > 1 else -17.0
w = wave.open(R + "source/v3_voice_sfx.wav"); assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 48000); V = array.array("h", w.readframes(w.getnframes())); N = len(V)
subprocess.run([F + "ffmpeg.exe", "-y", "-v", "error", "-i", R + "source/locker_man_song.flac", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", R + "source/locker_man_song_48k.wav"], check=True, cwd=F); w = wave.open(R + "source/locker_man_song_48k.wav"); S = array.array("f", (x / 32768 for x in array.array("h", w.readframes(w.getnframes())))); print("film", N / 48000, "song", len(S) / 96000)
S = S[:2 * N]; S.extend([0.0] * (2 * N - len(S))); FO = 48000 * 3 // 2; S[2 * (N - FO):] = array.array("f", (S[2 * (N - FO) + j] * (1 - (j // 2) / FO) ** 1.5 for j in range(2 * FO))); g = 10 ** (DB / 20) * 32768; L = [V[i] + S[2 * i] * g for i in range(N)]; r = [V[i] + S[2 * i + 1] * g for i in range(N)]
C = 10 ** (-1 / 20) * 32768; db = lambda x: round(20 * math.log10(x / 32768 + 1e-9), 2); pk = max(max(map(abs, L)), max(map(abs, r))); print("peak voice+effects", db(max(max(V), -min(V))), "song", db(max(map(abs, S)) * g), "sum", db(pk))
over = [i for i in range(N) if abs(L[i]) > C or abs(r[i]) > C]; print("samples over -1 dB", len(over))
if over:
    G = {}; A, B = 240, 2400
    for i in over:
        k = C / max(abs(L[i]), abs(r[i]))
        for j in range(max(0, i - A), min(N, i + B)):
            u = (i - j) / A if j < i else (j - i) / B; x = k + (1 - k) * min(1, u)
            if x < G.get(j, 1): G[j] = x
    for j, x in G.items(): L[j] *= x; r[j] *= x
    print("held down", round(len(G) / 48000, 2), "s, most", db(min(G.values()) * 32768), "dB, new peak", db(max(max(map(abs, L)), max(map(abs, r)))))
def save(p, a, b):
    o = array.array("h", [0]) * (2 * N); q = lambda x: max(-32768, min(32767, round(x))); o[0::2] = array.array("h", map(q, a)); o[1::2] = array.array("h", map(q, b)); w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(o.tobytes()); w.close()
save(R + "source/v3_voice_sfx_song.wav", L, r); save(R + "locker_man_music_only.wav", [S[2 * i] * g for i in range(N)], [S[2 * i + 1] * g for i in range(N)]); print("saved")
