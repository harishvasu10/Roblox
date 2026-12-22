"""Tunes SensLight against SensBlox's measured light, in Studio. Run from the tools folder, after patch_senslight.py:
   python light_tune.py            tune every place, write the numbers into ../src/senslight.luau, save ../light_sheet.jpg
   python light_tune.py check      only take the pictures and compare, change nothing
Needs sens_light_targets.json in this folder. It looks at the hero's white head: SensBlox's is about 200-232 on the lit side
(never pure white) and clearly darker on the shaded side."""
import sys, json, math, time, re
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
from PIL import Image, ImageDraw
T = json.load(open("sens_light_targets.json", encoding="utf-8")); ONLY = len(sys.argv) > 1 and sys.argv[1] == "check"
# place in SensLight: (clip with the hero facing us, target to match)
TEST = {"dusk": (1, "dusk"), "party": (19, "room"), "day": (21, "day"), "hall": (24, "room"), "lily": (28, "room"), "night": (43, "night"),
        "lava": (54, "lava"), "maze": (68, "maze"), "final": (80, "final"), "stars": (122, "stars")}
SUN = ('day', 'dusk', 'lava', 'final')
for g in T.values():
    if isinstance(g, dict) and 'head' in g: g['head']['shade'] = round(g['head']['lit'] * .83)
lin = lambda v: (v / 255 / 12.92 if v / 255 <= .04045 else ((v / 255 + .055) / 1.055) ** 2.4)
SRC = "../src/senslight.luau"; src = open(SRC, encoding="utf-8").read()
s = Studio(); load(s); out = {}; pics = []
def shot(t, w=2.5):
    r = s.luau(f'''local ok,e=xpcall(shared.F.at,debug.traceback,{t:.5f}) task.wait({w}) if not ok then return "ERR "..e end
local c,h=workspace.CurrentCamera,workspace.Cast.Hero.Head local z=c.ViewportSize local a,b,d,g=1,1,0,0
for _,q in {{Vector3.new(-.5,-.5,-.6),Vector3.new(.5,-.5,-.6),Vector3.new(-.5,.1,-.6),Vector3.new(.5,.1,-.6)}} do local v=c:WorldToViewportPoint(h.CFrame*q) local x,y=v.X/z.X,v.Y/z.Y a=math.min(a,x) b=math.min(b,y) d=math.max(d,x) g=math.max(g,y) end
return string.format("%f %f %f %f",a,b,d,g)''', "Client")
    if r.startswith("ERR") or "ERROR" in r: raise SystemExit("film error at " + str(t) + ": " + r[:900])
    x0, y0, x1, y1 = map(float, re.findall(r"-?[\d.]+", r)[:4]); s.shot("../f.jpg", None, None, "Client")
    im = Image.open("../f.jpg").convert("RGB").rotate(90, expand=True); W, H = im.size
    return im, (int(y0 * W), int((1 - x1) * H), int(y1 * W), int((1 - x0) * H))   # sideways recording -> upright picture
def read(im, box):
    x0, y0, x1, y1 = box; c = im.crop((max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)))
    if c.width < 6 or c.height < 6: raise ValueError(f"head not in picture {box} of {im.size}")
    P = sorted(c.convert("L").resize((60, 60)).getdata()); top = P[int(len(P) * .95)]; P = [p for p in P if p > top * .45]   # leave the drawn face out
    g = sorted(im.convert("L").resize((90, 160)).getdata()); q = lambda a: g[int(a * (len(g) - 1))] / 2.55
    m = lambda a, b: sum(P[int(a * len(P)):int(b * len(P))]) / max(1, int(b * len(P)) - int(a * len(P)))
    return {"lit": m(.8, .97), "shade": m(.05, .2), "p5": q(.05), "p50": q(.5), "p95": q(.95), "white": 100 * sum(v > 245 for v in g) / len(g)}
def setT(n, v):
    r = s.luau(f'local SL=shared.SL if not SL then return "ERR SensLight is not running, run patch_senslight.py first" end SL.T["{n}"]={{exp={v["exp"]:.3f},fill={1 if n in SUN else v["fill"]:.3f},up={v["fill"] if n in SUN else 1:.3f},key={v["key"]:.3f}}} SL.apply(SL.BASE["{n}"]) return "ok"', "Client")
    if "ok" not in r[:4]: raise SystemExit("light error: " + r[:900])
try:
    if not play(s): raise SystemExit("film did not load, see the message above")
    s.luau('''game:GetService("RunService"):BindToRenderStep("Film",3000,function() local F=shared.F if F.cf then local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=F.cf end end)''', "Client")
    for n, (clipn, tg) in TEST.items():
        G = T[tg]; t = CUT[clipn - 1] + .5 * (CUT[clipn] - CUT[clipn - 1]); m = re.search(r'\n\t' + n + r' = \{exp = ([-\d.]+), fill = ([-\d.]+), key = ([-\d.]+)\}', src)
        v = dict(zip(("exp", "fill", "key"), map(float, m.groups()))) if m else {"exp": 0., "fill": 1., "key": 1.}; best = None
        for k in range(1 if ONLY else 6):
            setT(n, v); im, box = shot(t, 8 if k == 0 else 1.5)
            try: r = read(im, box)
            except ValueError as e: print(n, e, flush=True); im.save("../miss_%s.jpg" % n); break
            err = abs(r["lit"] - G["head"]["lit"]) / 12 + abs(r["shade"] - G["head"]["shade"]) / 25 + max(0, r["white"] - G["white_max"]) / 2 + max(0, G["p50"][0] - r["p50"], r["p50"] - G["p50"][1]) / 6
            print(f'{n:8} try {k + 1}  head {r["lit"]:.0f}/{r["shade"]:.0f} (want {G["head"]["lit"]}/{G["head"]["shade"]})  middle {r["p50"]:.0f} (want {G["p50"][0]}-{G["p50"][1]})  bright {r["p95"]:.0f}  white {r["white"]:.1f}%  off by {err:.2f}', flush=True)
            if best is None or err < best[0]: best = (err, dict(v), r, im.resize((360, 640), Image.LANCZOS))
            if err < .8: break
            step = -.6 if r["lit"] > 250 else math.log2(lin(G["head"]["lit"]) / max(.004, lin(r["lit"])))
            v["exp"] = max(-2.5, min(2, v["exp"] + max(-.8, min(.8, .5 * step))))
            ratio = lin(r["shade"]) / max(.004, lin(r["lit"])); want = lin(G["head"]["shade"]) / lin(G["head"]["lit"])
            v["fill"] = max(.35, min(3, v["fill"] * max(.6, min(1.6, (want / max(.02, ratio)) ** .7)))); 
            if r["p50"] < G["p50"][0] and r["lit"] >= G["head"]["lit"] - 6: v["key"] = max(.4, v["key"] * .8)   # head fine but the place too dark: less face light, more exposure next round
        if best is None: continue
        out[n] = best[1]; d = ImageDraw.Draw(best[3]); d.rectangle((0, 0, 200, 16), fill=(0, 0, 0)); d.text((4, 2), f"{n}  clip {clipn}", fill=(255, 255, 0)); pics.append(best[3])
    W = Image.new("RGB", (360 * 6, 640 * 2)); [W.paste(p, ((i % 6) * 360, (i // 6) * 640)) for i, p in enumerate(pics)]; W.save("../light_sheet.jpg", quality=90)
    if not ONLY:
        a, b = src.index("--TUNED"), src.index("--END"); L = "--TUNED (light_tune.py writes this table)\nSL.T = {" + "".join(f'\n\t{n} = {{exp = {v["exp"]:.3f}, fill = {1 if n in SUN else v["fill"]:.3f}, up = {v["fill"] if n in SUN else 1:.3f}, key = {v["key"]:.3f}}},' for n, v in out.items()) + "\n}\n"
        open(SRC, "w", encoding="utf-8", newline="").write(src[:a] + L + src[b:]); print("numbers written into senslight.luau")
finally: stop(s); s.close()
