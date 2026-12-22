"""Measures the hero's shadow on the ground in Studio and compares it with SensBlox. Run from the tools folder, after light_tune.py:
   python shadow_check.py            only measure, save ../shadow_sheet.jpg (red dots = in the hero's shadow, green dots = lit ground)
   python shadow_check.py tune       also correct the fill (outdoors) or the light from above (rooms) and write it into ../src/senslight.luau
   python shadow_check.py set 1,24   other clips
Needs sens_shadow_targets.json in this folder and senslight.luau v5 (it has SL.probe). ratio = shadow / lit ground: small = dark shadow, 1 = no shadow."""
import sys, json, re, os
from statistics import median
from PIL import Image, ImageDraw
SRC = "../src/senslight.luau"
KIND = {"day": "sun", "dusk": "dusk", "lava": "dusk", "final": "dusk", "room": "room", "party": "room", "hall": "room", "lily": "room", "bedroom": "room"}
def score(im, txt):
    """im = upright picture, txt = SL.probe() answer in sideways picture coordinates -> ratio and the dots"""
    pts = {"S": [], "L": []}; g = im.convert("L"); W, H = im.size
    for k, x, y in re.findall(r"([SL]) (-?[\d.]+) (-?[\d.]+)", txt):
        a, b = int(float(y) * W), int((1 - float(x)) * H)
        if 3 < a < W - 4 and 3 < b < H - 4: pts[k].append((a, b, median(g.crop((a - 2, b - 2, a + 3, b + 3)).getdata())))
    if len(pts["S"]) < 4 or len(pts["L"]) < 4: return None, pts
    near = lambda p: median(q[2] for q in sorted(pts["L"], key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)[:9])   # compare with lit ground close by
    return median(p[2] / max(1, near(p)) for p in pts["S"]), pts
def merge(src, new):
    """puts the corrected numbers into the SL.T table and leaves the other numbers alone"""
    a, b = src.index("--TUNED"), src.index("--END"); rows = {}
    for name, body in re.findall(r"\n\t(\w+) = \{([^}]*)\}", src[a:b]): rows[name] = {k: float(v) for k, v in re.findall(r"(\w+) = (-?[\d.]+)", body)}
    for name, q in new.items(): rows.setdefault(name, {}).update(q)
    return src[:a] + "--TUNED (light_tune.py and shadow_check.py write this table)\nSL.T = {" + "".join(f"\n\t{n} = {{" + ", ".join(f"{k} = {v:.3f}" for k, v in q.items()) + "}," for n, q in rows.items()) + "\n}\n" + src[b:]
def main():
    sys.stdout.reconfigure(encoding="utf-8"); os.environ["SENS"] = "1"
    from studio import Studio
    from filmio import load, play, stop, CUT
    T = json.load(open("sens_shadow_targets.json", encoding="utf-8")); TUNE = "tune" in sys.argv
    CL = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 and sys.argv[1] == "set" else [21, 1, 19, 24, 43, 122]
    s = Studio(); load(s); pics, new = [], {}
    try:
        if not play(s): raise SystemExit("film did not load, see the message above")
        s.luau('''game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)''', "Client")
        for n in CL:
            t = CUT[n - 1] + .6 * (CUT[n] - CUT[n - 1])
            for k in range(5 if TUNE else 1):
                r = s.luau(f'''local ok,e=xpcall(shared.F.at,debug.traceback,{t:.5f}) task.wait({8 if k == 0 else 2.5}) if not ok then return "ERR "..e end
local SL=shared.SL if not SL or not SL.probe then return "ERR needs senslight v5" end local n=SL.name() local q=SL.T[n] or {{}} return string.format("%s %f %f\\n",n,q.fill or 1,q.top or 1)..SL.probe()''', "Client")
                if "ERR" in r[:12]: raise SystemExit(r[:900])
                m = re.search(r"([a-z]+) ([\d.]+) ([\d.]+)", r); place, fill, top = m[1], float(m[2]), float(m[3]); kind = KIND.get(place, "night_lamp"); G = T[kind]
                s.shot("../f.jpg", None, None, "Client"); im = Image.open("../f.jpg").convert("RGB").rotate(90, expand=True); v, pts = score(im, r[m.end():])
                if v is None: print(f"clip {n:3} {place:8} NO SHADOW TO MEASURE: {r[m.end():].strip()[:120]}", flush=True); break
                lo, hi = G["ratio"]; ok = lo <= v <= hi; print(f"clip {n:3} {place:8} ground shadow {v:.2f} (SensBlox {lo}-{hi})  {'ok' if ok else 'TOO WEAK' if v > hi else 'TOO DARK'}  fill {fill:.2f} top {top:.2f}", flush=True)
                if ok or not TUNE or kind == "night_lamp": break
                if kind == "room": key, val = "top", max(.3, min(4, top * (1.5 if v > hi else .7)))
                else: key, val = "fill", max(.3, min(2, fill * (G["aim"] / v) ** 1.5))
                new.setdefault(place, {})[key] = val
                s.luau(f'local SL=shared.SL SL.T["{place}"]=SL.T["{place}"] or {{}} SL.T["{place}"].{key}={val:.3f} SL.apply(SL.BASE["{place}"]) return "ok"', "Client")
            d = ImageDraw.Draw(im); z = max(3, im.width // 200)
            for k, c in (("L", (0, 255, 0)), ("S", (255, 0, 0))):
                for a, b, _ in pts[k]: d.ellipse((a - z, b - z, a + z, b + z), fill=c)
            im = im.resize((360, 640), Image.LANCZOS); d = ImageDraw.Draw(im); d.rectangle((0, 0, 230, 16), fill=(0, 0, 0)); d.text((4, 2), f"{n} {place} shadow {'none' if v is None else format(v, '.2f')}", fill=(255, 255, 0)); pics.append(im)
        W = Image.new("RGB", (360 * min(6, len(pics)), 640 * ((len(pics) + 5) // 6))); [W.paste(p, ((i % 6) * 360, (i // 6) * 640)) for i, p in enumerate(pics)]; W.save("../shadow_sheet.jpg", quality=90)
        if new:
            src = open(SRC, encoding="utf-8").read(); open(SRC, "w", encoding="utf-8", newline="").write(merge(src, new)); print("numbers written into senslight.luau")
    finally: stop(s); s.close()
if __name__ == "__main__": main()
