"""(Blender's python) read only: real size on disk of the measuring files in TEMP; sheet of the pictures of Mom at the door"""
import ctypes, os, glob
from PIL import Image, ImageDraw
k = ctypes.windll.kernel32; k.GetCompressedFileSizeW.argtypes = [ctypes.c_wchar_p, ctypes.POINTER(ctypes.c_ulong)]; k.GetCompressedFileSizeW.restype = ctypes.c_ulong; T = 0
for f in sorted(glob.glob(os.environ["TEMP"] + "/*_gray_*")):
    h = ctypes.c_ulong(); l = k.GetCompressedFileSizeW(f, ctypes.byref(h)); s = (h.value << 32) + l; T += s; print(os.path.basename(f), round(s / 2**20), "MB on disk")
print("all", round(T / 2**20))
R = "SHORT14_FOLDER/"; S = Image.new("RGB", (9 * 210, 3 * 374))
for i, n in enumerate(range(2560, 2695, 5)):
    im = Image.open(R + "frames_k2/%04d.jpg" % n).convert("RGB").resize((207, 370)); ImageDraw.Draw(im).text((5, 5), str(n), fill=(255, 0, 0)); S.paste(im, (i % 9 * 210, i // 9 * 374))
S.save(R + "look/mom.jpg", quality=88)
