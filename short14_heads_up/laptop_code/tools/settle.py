"""how long the light needs after a cut: brightness of the picture 1.5..14 s after jumping to a clip"""
import time, sys
from studio import Studio
from filmio import *
from PIL import Image, ImageStat
s = Studio(); load(s)
try:
    play(s)
    for c in (43, 24, 80, 43):
        t = (CUT[c - 1] + CUT[c]) / 2; print(c, s.luau(f"shared.F.at({t:.4f}) return 'ok'", "Client")[:200]); a = time.time(); o = []
        while time.time() - a < 14: s.shot("../f.jpg", None, None, "Client"); b = time.time() - a; o.append(f"{b:.1f}s {ImageStat.Stat(Image.open('../f.jpg').convert('L')).mean[0]:.1f}"); time.sleep(1)
        print("   ", "  ".join(o), flush=True)
finally: stop(s); s.close()
