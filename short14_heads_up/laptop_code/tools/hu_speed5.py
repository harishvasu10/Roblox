"""python hu_speed5.py : which frame of its wait does the capture tool take? Number plates in the scene count frames; Studio writes down when the camera or the scene is touched."""
import sys, time, base64, io; sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_rec
from studio import Studio
from filmio import awake
from PIL import Image
def code(b):
    im = Image.open(io.BytesIO(b)).convert("RGB"); W, H = im.size; y = int(H * .993); c = [sum(im.getpixel((int(W * (.2 + j * .03 + .015)), y))) / 765 for j in range(16)]; v = sum(1 << (j - 1) for j in range(1, 14) if c[j] > .5); return v if c[0] > .6 and c[15] < .4 and (bin(v).count("1") % 2 == 1) == (c[14] > .5) else (None, [round(x, 1) for x in c])
if __name__ == "__main__":
    guard.start("hu_speed", minutes=2, mingb=1.0, minpc=6); eh_test.calm(45); s = Studio(); c = s.c
    try:
        awake(); print(s.luau('shared.F.at(20/30) return "at"'), s.luau(hu_rec.SETUP)); print(s.luau('''shared.cn=0 shared.tm={} if shared.ch then shared.ch:Disconnect() end shared.ch=game:GetService("RunService").RenderStepped:Connect(function() shared.cn=(shared.cn+1)%8000 shared.tm[shared.cn]=os.clock() shared.show(shared.cn) end) return "counting"'''))
        for k in range(3):
            n0 = int(s.luau("return shared.cn").strip().strip('"')); t = time.time(); r = s.tool("screen_capture", {"capture_id": "ScreenCapture_1", "datamodel_type": "Edit"}); dt = time.time() - t; n1 = int(s.luau("return shared.cn").strip().strip('"')); b = [x for x in r["result"]["content"] if "data" in x]
            print(f"asked after frame {n0}, answered before frame {n1}, {dt:.2f} s, picture shows frame", code(base64.b64decode(b[0]["data"])) if b else r, flush=True)
    finally:
        print(s.luau('if shared.ch then shared.ch:Disconnect() shared.ch=nil end if shared.hold then shared.hold:Disconnect() shared.hold=nil end local o=workspace:FindFirstChild("HUcode") if o then o:Destroy() end return "off"')); s.close()
    guard.report()
