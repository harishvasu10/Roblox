"""python ml_make.py build 4 head,cap,skinA,skinB,gown,box     builds pieces one after another (new number each time: Studio remembers names)
python ml_make.py look gown,box,head,limbs,sleeve             quick pictures without Studio -> peek/<name>.png"""
import sys, os, re, subprocess
T = os.path.dirname(os.path.abspath(__file__)); BL = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
def run(a, keep="used|seconds|Error|line |tris'"):
    r = subprocess.run([BL, "-b", "--factory-startup", "--python-exit-code", "1", "-P", *a], cwd=T, capture_output=True, text=True, encoding="utf-8", errors="replace"); print("\n".join(l[:300] for l in (r.stdout + r.stderr).splitlines() if re.search(keep, l) and "Deprecation" not in l), flush=True); return r.returncode
if sys.argv[1] == "build":
    for g in sys.argv[3].split(","):
        a = [f"ml_{g}.py", "--", sys.argv[2]] if g in ("gown", "box") else ["ml_body.py", "--", sys.argv[2], g]
        if run(a): raise SystemExit("failed " + g)
else:
    gw = ["bodice", "bodicestitch", "collar@0/3.85/-.12", "collarstitch@0/3.85/-.12", "trunk", "plate@0/2.0/.52", "key@0/2.0/.58"]; s = open(os.path.join(T, "..", "src", "ml_gown.luau")).read()
    for i, m in enumerate(re.findall(r"V\(([-\d.]+),([-\d.]+),([-\d.]+)\)", s)): gw += [f"{n}{i}@{'/'.join(m)}" for n in ("panel", "pstitch")]
    J = {"gown": ",".join(gw) + " 0,90,180 700", "box": "box,boxbrass,comb@0/.46/-.10,drum@0/.50/.34,key@-2.2/.6/0,plate@-2.2/1.6/0,disc@2.2/.8/0,pegs@2.2/.8/0,nameplate@2.2/.3/0,dancer@2.2/1/0 20,-160 900", "sleeve": "sleeve1,s1stitch,sleeve2@1.4/0/0,s2stitch@1.4/0/0,upper@2.6/0/0,fore1@3.2/0/0 0 700",
         "head": "skull,jaw,teethU,teethL,wire,facestitch,cap,capstitch,tip0@-1.07/.7/0,tip1@-1.07/.34/0,tip2@-1.07/-.02/0,tip3@-1.07/-.38/0,tip4@-1.07/-.74/0,knot@-1.07/-1.1/0 0,40,150 600", "limbs": "upper,fore1@.8/0/0,fore2@1.6/0/0,thigh@2.4/0/0,shin@3.2/0/0,footR@4.2/-1.5/0,palmR@5.2/-1/0,f1@5.7/-1/0,f2@6/-1/0,f3@6.3/-1/0,neck0@5.2/-.1/0,neck1@6.2/-.1/0 0,45 900"}
    run(["ml_peek.py", "--", " ; ".join(os.path.join(T, "..", "peek", n + ".png").replace("\\", "/") + " " + J[n] for n in sys.argv[2].split(","))])
