"""New film out of the old one and changed parts. Nothing old is encoded again, the sound is copied. Needs no room for pieces: they run through a pipe.
python k_join.py small               look/k_small.npy (for k_gain.py) and look/odd_0.raw out of frames_k
python k_join.py parts a-b a-b ...   makes the changed parts (a, b multiples of 60, or b = 4993) -> look/part_a_b.mp4 (keeps those that are there)
python k_join.py join a-b a-b ...    look/Backwards_new.mp4 = old film with these parts
python k_join.py check a-b a-b ...   every packet of the new film against the old film and the parts, steps of time, sound"""
import sys, os, subprocess, time
AR = sys.argv[:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = "SHORT14_FOLDER/"; L = R + "look/"; PH = os.environ.get("PHONE") == "1"; OLD = R + ("Backwards phone copy.mp4" if PH else "Backwards.mp4"); NEW = L + ("phone_new.mp4" if PH else "Backwards_new.mp4"); N = 4993; D = R + "frames_k/"
CC = "HOME_FOLDER/AppData/Local/CapCut/Apps/9.9.0.4252/ffmpeg.exe"; F = [CC, "-y", "-hide_banner", "-loglevel", "error"]
def one(i):
    from PIL import Image
    im = Image.open(f"{D}{i:04d}.jpg"); assert im.size == (1800, 3200), i; im.draft("RGB", (450, 800)); im = im.convert("RGB")
    return im.resize((90, 160), Image.BOX).tobytes(), im.convert("L").resize((180, 320), Image.BOX).tobytes()
def low(): import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
def segs(P):
    o = []; at = 0
    for a, b in P + [(N, N)]:
        if a > at: o.append((at, a, None))
        if b > a: o.append((a, b, f"{L}{'ph' if PH else ''}part_{a}_{b}.mp4"))
        at = b
    return o
def hashes(f, a=0, n=0):
    o = subprocess.run(F + (["-ss", f"{a / 30 + .001:.4f}"] if a else []) + ["-i", f, "-map", "0:v:0", "-c", "copy", "-bsf:v", "h264_mp4toannexb,filter_units=remove_types=7|8|9"] + (["-frames:v", str(n)] if n else []) + ["-f", "framemd5", "-"], capture_output=True)
    return [(x.split(",")[2].strip(), x.split(",")[-1].strip()) for x in o.stdout.decode().splitlines() if x and x[0] != "#"]
if __name__ == "__main__":
    t = time.time(); P = sorted(tuple(map(int, x.split("-"))) for x in AR[2:])
    for a, b in P: assert a % 60 == 0 and (b % 60 == 0 or b == N), (a, b)
    if AR[1] == "small":
        from multiprocessing import Pool
        h = "{'descr': '|u1', 'fortran_order': False, 'shape': (%d, 160, 90, 3), }" % N; h += " " * (-(len(h) + 11) % 64) + "\n"
        with open(L + "k_small.npy", "wb") as f, open(L + "odd_0.raw", "wb") as g, Pool(6, low) as pool:
            f.write(b"\x93NUMPY\x01\x00" + len(h).to_bytes(2, "little") + h.encode())
            for x, y in pool.imap(one, range(N), 16): f.write(x); g.write(y)
    if AR[1] == "parts":
        sys.argv = ["x", "none"]; import k_fast
        for a, b in P:
            m = f"{L}part_{a}_{b}.mp4"
            if not os.path.exists(m): k_fast.run(a, b, m[:-4] + "_tmp.mp4"); os.replace(m[:-4] + "_tmp.mp4", m)
    if AR[1] == "join":
        out = subprocess.Popen(F + ["-f", "mpegts", "-i", "-", "-i", OLD, "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-movflags", "+faststart", "-video_track_timescale", "15360", NEW], stdin=subprocess.PIPE)
        for a, b, f in segs(P):
            src = ["-i", f] if f else (["-ss", f"{a / 30 + .001:.4f}"] if a else []) + ["-i", OLD]
            p = subprocess.run(F + src + ["-map", "0:v:0", "-c", "copy", "-frames:v", str(b - a), "-bsf:v", "h264_mp4toannexb", "-output_ts_offset", f"{a / 30 + 1 + (.001 if a and not f else 0):.6f}", "-muxdelay", "0", "-muxpreload", "0", "-f", "mpegts", "-"], stdout=out.stdin); assert p.returncode == 0, a
        out.stdin.close(); assert out.wait() == 0; print("joined", len(segs(P)), "pieces", os.path.getsize(NEW))
    if AR[1] == "check":
        n = hashes(NEW); w = []; o = hashes(OLD)
        for a, b, f in segs(P): w += hashes(f) if f else o[a:b]
        bad = [i for i, (x, y) in enumerate(zip(n, w)) if x[1] != y[1]]; q = [int(x[0]) for x in n]
        print("pictures", len(n), "wanted", len(w), "different", len(bad), bad[:20], "steps", sorted({y - x for x, y in zip(sorted(q), sorted(q)[1:])}))
        s = [subprocess.run(F + ["-i", f, "-map", "0:a:0", "-c", "copy", "-f", "md5", "-"], capture_output=True).stdout.decode().strip() for f in (OLD, NEW)]; print("sound the same", s[0] == s[1], s)
    print(round(time.time() - t), "s")
