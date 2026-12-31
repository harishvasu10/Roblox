"""python mk37.py join : puts the second part of the film (src/next) into src. Only while nothing is filmed. Old src goes to backup_2812/src_sample first."""
import sys, os, shutil, glob, subprocess, json
R = "SHORT14_FOLDER/"
if sys.argv[1:] != ["join"]: raise SystemExit(__doc__)
if os.path.exists(R + "look/lock_eh_film.json"): raise SystemExit("filming is running: nothing changed")
B = R + "backup_2812/src_sample"
if not os.path.exists(B): shutil.copytree(R + "src", B)
def ed(f, pairs):
    s = open(R + f, encoding="utf-8").read()
    for a, b in pairs:
        if b in s: continue
        assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    open(R + f, "w", encoding="utf-8", newline="\n").write(s)
for f in glob.glob(R + "src/next/*.luau"): shutil.copy(f, R + "src/" + os.path.basename(f))
p = R + "src/Places13.luau"; s = open(p, encoding="utf-8").read().rstrip()
if "Places13b" not in s:
    assert s.endswith("return PL")
    s = s[:-len("return PL")] + '''-- second part of the film
PL.now = function() return {G, O} end PL.lamps = nil
local EXTRA = {"Places13b", "Places13c"} local init0 = PL.init function PL.init(a, b) init0(a, b) local H = {E = E, P = P, tree = tree, lamp = lamp, cob = cob, leaves = leaves, LV = LV, grass = grass, tufts = tufts, flowers = flowers, hills = hills, homes = homes, house = house, puddle = puddle, sign = sign} for _, n in EXTRA do local m = script.Parent:FindFirstChild(n) if m then require(m)(PL, ST, KT, H) end end return PL end
return PL
'''
    open(p, "w", encoding="utf-8", newline="\n").write(s)
ed("src/Film13.luau", [('require(RS:WaitForChild("Cast13"))(PE, ST, KT) ST.ready()', 'require(RS:WaitForChild("Cast13"))(PE, ST, KT) if RS:FindFirstChild("Cast13b") then require(RS.Cast13b)(PE, ST, KT) end ST.ready()')])
ed("tools/eh_film.py", [('"EHProps,EHManifest,Cast13,Clutch,Places13,Data13', '"EHProps,EHManifest,Cast13,Cast13b,Clutch,Places13,Places13b,Places13c,Data13')])
print("joined")
