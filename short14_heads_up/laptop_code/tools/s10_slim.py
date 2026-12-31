"""half-size bump pictures (_n2) for every newest s10 set, so Studio's picture memory is enough. python s10_slim.py"""
import os, re, shutil
from PIL import Image
C = os.path.join(os.environ["LOCALAPPDATA"], r"Roblox\Versions\version-f5b76192db064e09\content\bubbleboy"); R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); t = open(os.path.join(R, "src", "s10_manifest.luau")).read(); n = 0
for s in re.findall(r'"(s10_\w+)"', t.split("P._sets")[1]):
    f = os.path.join(C, s + "_n2.png")
    if not os.path.exists(f) and os.path.exists(os.path.join(C, s + "_n.png")):
        im = Image.open(os.path.join(C, s + "_n.png")); im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(f); shutil.copy2(f, os.path.join(R, "assets", "bubbleboy")); n += 1
print("slimmed", n)
