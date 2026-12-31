"""python k_pass.py : reads all 4993 pictures of frames_k ONE time and writes everything the checks need (only when Studio does not film):
look/k_small.npy (colour 90x160, for k_gain.py), look/odd_0.raw (grey 180x320, for k_odd.py find), look/cam.raw (grey 216x384, for the camera check), look/mid/NNNN.jpg (middle picture of every clip, 220x391),
look/cam_shots.json (first pictures of the camera shots)"""
import os, sys, json, re
from multiprocessing import Pool
from PIL import Image
R = "SHORT14_FOLDER/"; D = R + "frames_k/"; O = R + "look/"; END = 4993
S = [c["startFrame"] for c in json.load(open(R + "source/film/backwards_full_clips.json", encoding="utf-8"))] + [END]; MID = {(S[i] + S[i + 1] - 1) // 2: i + 1 for i in range(184)}
def low(): import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
def one(i):
    im = Image.open(f"{D}{i:04d}.jpg"); assert im.size == (1800, 3200), i; im.draft("RGB", (450, 800)); im = im.convert("RGB")
    if i in MID: im.resize((220, 391), Image.LANCZOS).save(f"{O}mid/{MID[i]:03d}.jpg", quality=88)
    return im.resize((90, 160), Image.BOX).tobytes(), im.convert("L").resize((180, 320), Image.BOX).tobytes(), im.convert("L").resize((216, 384), Image.BOX).tobytes()
if __name__ == "__main__":
    miss = [i for i in range(END) if not os.path.exists(f"{D}{i:04d}.jpg")]; print("missing", len(miss), miss[:30])
    if miss: sys.exit(1)
    os.makedirs(O + "mid", exist_ok=True); A = set(S); src = open(R + "src/LookRows.luau", encoding="utf-8").read() # clips inside one row of LookRows are one camera shot
    for a, b in re.findall(r'^\t\{(\d+), (\d+), "', src, re.M):
        for k in range(int(a) + 1, int(b) + 1): A.discard(S[k - 1])
    json.dump(sorted(A), open(O + "cam_shots.json", "w"))
    h = "{'descr': '|u1', 'fortran_order': False, 'shape': (%d, 160, 90, 3), }" % END; h += " " * (-(len(h) + 11) % 64) + "\n"
    with open(O + "k_small.npy", "wb") as f, open(O + "odd_0.raw", "wb") as g, open(O + "cam.raw", "wb") as c, Pool(6, low) as P:
        f.write(b"\x93NUMPY\x01\x00" + len(h).to_bytes(2, "little") + h.encode())
        for x, y, z in P.imap(one, range(END), 16): f.write(x); g.write(y); c.write(z)
    print("ok", len(A) - 1, "camera shots")
