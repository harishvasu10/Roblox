"""Sam's house from the coordinator's page: joins the parts, checks every name, puts sh_*.png into Studio's picture folder (+ copy in assets/bubbleboy), modules into src. python -I sam_unpack.py <folder>"""
import sys, os, io, glob, base64, zipfile, re
F = sys.argv[1].replace("\\", "/") + "/"; R = "SHORT14_FOLDER/"; OUT = max(glob.glob(os.environ["LOCALAPPDATA"] + "/Roblox/Versions/*/content/bubbleboy"), key=os.path.getmtime).replace("\\", "/") + "/"
z = zipfile.ZipFile(io.BytesIO(base64.b64decode("".join(open(p).read() for p in sorted(glob.glob(F + "pictures_*.b64.txt")))))); n = t = 0
for i in z.infolist():
    if not re.fullmatch(r"sh_[A-Za-z0-9_]+\.png", i.filename): print("left out:", i.filename); continue
    d = z.read(i); assert d[:8] == b"\x89PNG\r\n\x1a\n", i.filename; n += 1; t += len(d)
    for o in (OUT, R + "assets/bubbleboy/"): open(o + i.filename, "wb").write(d)
print(n, "pictures", round(t / 1e6, 1), "MB"); print(sorted(i.filename for i in z.infolist()))
open(R + "look/sam_meshes.npz", "wb").write(base64.b64decode(open(F + "meshes_0.b64.txt").read()))
for m in ("Sam14", "Coat14", "SamProps"): s = open(F + m + ".luau.txt", encoding="utf-8").read(); open(R + f"src/{m}.luau", "w", encoding="utf-8").write(s); print(m, len(s))
