"""Run once. New name Water Wuggy in captions, sound and 4K pieces; the Crookfinger version stays (files ..._crookfinger)."""
import shutil, os
R = r"SHORT14_FOLDER" + "\\"
for a in ("s12_captions.json", "s12_mix_v2.wav", "s12_voice_v2.wav"):
    b = a.replace(".", "_crookfinger."); assert not os.path.exists(R + "source\\" + b); shutil.copy2(R + "source\\" + a, R + "source\\" + b)
new = {}
def rep(f, L):
    t = open(R + "tools\\" + f, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (f, a[:70], t.count(a)); t = t.replace(a, b)
    compile(t, f, "exec"); new[f] = t
rep("s12_caps.py", [('W = json.load(open(R + "kit/winner_pays_words_exact.json", encoding="utf-8"))', 'NAME = (sys.argv + ["water_wuggy"])[1]; W = json.load(open(R + ("kit/winner_pays_words_exact.json" if NAME == "crookfinger" else f"kit/water_wuggy/winner_pays_words_{NAME}.json"), encoding="utf-8"))'),
    ('NAMES = {"i",', 'NAMES = {"wuggy", "gluggy", "i",'), ("for w in W:\n    t = re", "for w, wn in zip(W, W[1:] + W[-1:]):\n    t = re"), ("low in NAMES\n", 'low in NAMES or (low == "water" and wn["word"].lower()[:4] in ("wugg", "glug"))\n')])
rep("s12_sound_v2.py", [('[dec(R + f"kit\\\\voice_part{k}of5.flac") for k in range(1, 6)]', '[dec(R + f"kit\\\\water_wuggy\\\\water_wuggy_{k}.flac") for k in "ABC"] if VN else [dec(R + f"kit\\\\voice_part{k}of5.flac") for k in range(1, 6)]'),
    ("import numpy as np, wave, json, subprocess, os\n", 'import numpy as np, wave, json, subprocess, os, sys\nVN = "" if "crookfinger" in sys.argv else "_water_wuggy"\n'),
    ('save("s12_voice_v2.wav", V); save("s12_sfx_v2.wav", S); save("s12_music_v2.wav", M); save("s12_mix_v2.wav", Q)', 'save(f"s12_voice_v2{VN}.wav", V); save(f"s12_mix_v2{VN}.wav", Q)')])
rep("v2_seg.py", [('names[k] = f"c{len(names):03d}.png"; im = word4(*k)[0]; assert im.size == (2160, 520), im.size; im.save(C4 + names[k], compress_level=1)', 'names[k] = "w" + hashlib.md5(repr(k).encode()).hexdigest()[:12] + ".png"\n            if not os.path.exists(C4 + names[k]): im = word4(*k)[0]; assert im.size == (2160, 520), im.size; im.save(C4 + "tmp.png", compress_level=1); os.replace(C4 + "tmp.png", C4 + names[k])'),
    ('import sys, os, json, time,', 'import hashlib, sys, os, json, time,'), ("(2, 82, 127, 145) if a", "() if a"), ("source/s12_mix_v2.wav", "source/s12_mix_v2_water_wuggy.wav")])
for f, t in new.items(): open(R + "tools\\" + f, "w", encoding="utf-8", newline="\n").write(t)
print("ok")
