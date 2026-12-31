"""python k_small.py : small copies (90x160) of all pictures of frames_k -> look/k_small.npy for k_gain.py. Needs no numpy: writes the file head itself."""
import os, sys
from multiprocessing import Pool
from PIL import Image
D = "SHORT14_FOLDER/frames_k/"; END = 4993
def low(): import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
def one(i):
    im = Image.open(f"{D}{i:04d}.jpg"); assert im.size == (1800, 3200), i; im.draft("RGB", (225, 400)); return im.convert("RGB").resize((90, 160), Image.BOX).tobytes()
if __name__ == "__main__":
    miss = [i for i in range(END) if not os.path.exists(f"{D}{i:04d}.jpg")]; print("missing", len(miss), miss[:30])
    if miss: sys.exit(1)
    h = "{'descr': '|u1', 'fortran_order': False, 'shape': (%d, 160, 90, 3), }" % END; h += " " * (-(len(h) + 11) % 64) + "\n"
    with open("SHORT14_FOLDER/look/k_small.npy", "wb") as f, Pool(5, low) as P:
        f.write(b"\x93NUMPY\x01\x00" + len(h).to_bytes(2, "little") + h.encode())
        for b in P.imap(one, range(END), 16): f.write(b)
    print("ok")
