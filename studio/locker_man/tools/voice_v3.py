"""python voice_v3.py: new copy of the voice with the scream right after "One" (0.13 s moved from the pause before it to after it) -> source/locker_voice_v3.wav,
and src/Loud.luau: how loud the voice is in every picture (0 to 9), for the loudspeaker."""
import wave, array, math
R = "C:/Users/Admin/Downloads/roblox_studio_locker_man/"
w = wave.open(R + "source/locker_voice.wav"); sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes(); b = w.readframes(n); w.close(); print(sr, ch, sw, n / sr); fr = ch * sw
def rms(b, a, z):
    q = b[int(a * sr) * fr:int(z * sr) * fr]; assert sw == 2; x = array.array("h", q); return math.sqrt(sum(v * v for v in x) / max(1, len(x)))
print("pause before:", [round(rms(b, 24.40 + i * .02, 24.42 + i * .02)) for i in range(12)]); print("after:", [round(rms(b, 25.24 + i * .02, 25.26 + i * .02)) for i in range(12)])
c = int(.13 * sr) * fr; i0 = int(24.445 * sr) * fr; i1 = int(25.36 * sr) * fr
q = b[:i0] + b[i0 + c:i1] + b"\0" * c + b[i1:]; assert len(q) == len(b)
o = wave.open(R + "source/locker_voice_v3.wav", "wb"); o.setnchannels(ch); o.setsampwidth(sw); o.setframerate(sr); o.writeframes(q); o.close()
v = [rms(q, i / 30, (i + 1) / 30) for i in range(5093)]; top = sorted(v)[int(len(v) * .95)]
open(R + "src/Loud.luau", "w", newline="\n").write('return "' + "".join(str(min(9, round(9 * (x / top) ** .8))) for x in v) + '"\n'); print("written, length same:", len(q) == len(b))
