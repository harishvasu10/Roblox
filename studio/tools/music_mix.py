# blender -b --factory-startup --python-exit-code 1 -P music_mix.py   -> source/voice_sfx_music.wav (stereo): music under the finished voice + effects mix, levels as in Short #6
# music 15 dB under the voice (RMS), at every moment at least 6 dB under the voice's speaking level, and up to 6 dB lower while the voice speaks
import numpy as np, wave, aud
R = r"C:\Users\Admin\Downloads\roblox_studio_sample\source" + "\\"; SR = 48000; N = int(4073 / 30 * SR); db = lambda x: 20 * np.log10(np.maximum(x, 1e-9)); rms = lambda x: float(np.sqrt(np.mean(x ** 2)))
def load(n, ch): d = aud.Sound.file(R + n).resample(SR, 2).data(); d = d.reshape(len(d), -1); return d if d.shape[1] == ch else np.repeat(d[:, :1], ch, 1) if ch == 2 else d.mean(1, keepdims=True)
def pad(x): y = np.zeros((N, x.shape[1])); y[:min(N, len(x))] = x[:N]; return y
def env(x, ms): w = int(ms * SR / 1000); c = np.cumsum(np.concatenate([[0], x ** 2])); i = np.arange(len(x)); a = np.maximum(0, i - w // 2); b = np.minimum(len(x), i + w // 2); return np.sqrt((c[b] - c[a]) / (b - a))
def lufs(x): # BS.1770, gated; K weighting applied in the frequency domain
    f = np.fft.rfftfreq(len(x), 1 / SR); z = np.exp(-2j * np.pi * f / SR)
    H = (1.53512485958697 - 2.69169618940638 * z + 1.19839281085285 * z ** 2) / (1 - 1.69065929318241 * z + .73248077421585 * z ** 2) * (1 - 2 * z + z ** 2) / (1 - 1.99004745483398 * z + .99007225036621 * z ** 2)
    p = sum(np.fft.irfft(np.fft.rfft(x[:, c]) * H, len(x)) ** 2 for c in range(x.shape[1])); s = np.concatenate([[0], np.cumsum(p)]); h = SR // 10; w = 4 * h; b = np.array([(s[i + w] - s[i]) / w for i in range(0, len(x) - w, h)])
    L = lambda q: -.691 + 10 * np.log10(q + 1e-12); b = b[L(b) > -70]; b = b[L(b) > L(b.mean()) - 10]; return float(L(b.mean()))
V = pad(load("bubble_boy_full_voice_adam_1.35x.mp3", 1))[:, 0]; X = pad(load("voice_sfx.wav", 2)); M0 = load("numbers_intro_loop_3min.mp3", 2); print("music s", len(M0) / SR, "voice+sfx peak", np.abs(X).max()); assert len(M0) >= N; M = pad(M0)
e = env(V, 50); talk = e > 10 ** (-45 / 20); sp = rms(V[talk]); print("voice rms", db(rms(V)), "speaking", db(sp))
duck = np.clip((db(env(V, 250)) - (db(sp) - 18)) / 12, 0, 1) * -6; w = int(.2 * SR); c = np.cumsum(np.concatenate([[0], np.pad(duck, (w // 2, w - w // 2 - 1), "edge")])); duck = (c[w:] - c[:-w]) / w; G = 10 ** (duck / 20)
g = 10 ** (-10 / 20)
for _ in range(12):
    Y = M * g * G[:, None]; me = env(Y.mean(1), 50); lim = np.minimum(1, sp * 10 ** (-6 / 20) / np.maximum(me, 1e-9)); Y = Y * lim[:, None]; g *= 10 ** ((db(rms(V)) - 15 - db(rms(Y))) / 20)
k = int(.4 * SR); Y[-k:] *= np.linspace(1, 0, k)[:, None]; T = X + Y; pk = np.abs(T).max(); print("sum peak", pk)
if pk > .97: a = .85; q = np.abs(T); T = np.where(q > a, np.sign(T) * (a + (.97 - a) * np.tanh((q - a) / (.97 - a))), T)   # only the few loudest peaks are rounded
print("music under voice dB", db(rms(V)) - db(rms(Y)), "loudest moment under speaking level", db(sp) - db(env(Y.mean(1), 50).max()), "in speech", db(rms(Y[talk])) - db(sp), "in pauses", db(rms(Y[~talk])) - db(sp))
print("LUFS before", lufs(X), "after", lufs(T), "peak", np.abs(T).max(), "limited part", float((lim < .99).mean()))
for s in range(0, 136, 15): i, j = s * SR, min(N, (s + 15) * SR); print(s, "music", round(float(db(rms(Y[i:j]))), 1), "voice", round(float(db(rms(V[i:j]))), 1))
def save(n, x):
    with wave.open(R + n, "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())
save("voice_sfx_music.wav", T); save("music_only.wav", Y); print("OK")
