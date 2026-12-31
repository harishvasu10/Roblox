import bpy, aud, sys, numpy as np
F, W = sys.argv[-2:]; s = bpy.context.scene; m = s.sequence_editor_create().strips.new_movie("m", F, 1, 1); print("CHK", m.elements[0].orig_width, m.elements[0].orig_height, m.frame_final_duration, round(m.fps, 3))
x = aud.Sound.file(F).data(); y = aud.Sound.file(W).data(); print("CHK audio", x.shape, y.shape, "peak", np.abs(x).max(), np.abs(y).max(), "over 1:", int((np.abs(x) > 1).sum()))
for t in (5, 60, 125, 165): a = y[t * 48000:t * 48000 + 96000, 0]; b = x[t * 48000 - 2400:t * 48000 + 98400, 0]; c = np.fft.irfft(np.fft.rfft(b, 262144) * np.conj(np.fft.rfft(a, 262144)))[:4800]; k = int(c.argmax()); q = b[k:k + 96000]; print("CHK at", t, "offset ms", (k - 2400) / 48, "match", round(float(np.corrcoef(a, q)[0, 1]), 4), "gain", round(float((q * a).sum() / (a * a).sum()), 3))

