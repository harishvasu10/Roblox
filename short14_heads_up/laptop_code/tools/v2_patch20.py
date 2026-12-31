D = r"SHORT14_FOLDER\tools" + "\\"
for f, a, b in [("s12_sound_v2.py", 'save("s12_voice.wav", V)', 'save("s12_voice_v2.wav", V)'), ("s12_review.py", 'SND = R + "source\\\\s12_mix.wav"', 'SND = R + os.environ.get("SND", "source\\\\s12_mix.wav")'), ("v2_sample.py", 'subprocess.run([sys.executable, "s12_review.py"', 'os.environ["SND"] = "source\\\\s12_mix_v2.wav"; subprocess.run([sys.executable, "s12_review.py"')]:
    t = open(D + f, encoding="utf-8").read(); assert t.count(a) == 1, (f, t.count(a)); open(D + f, "w", encoding="utf-8", newline="\n").write(t.replace(a, b))
print("ok")
