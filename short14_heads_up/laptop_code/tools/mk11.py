import os, json
S = "eh_page10.py"; s = open(S, encoding="utf-8").read()
a = "ft = ImageFont.truetype("; assert s.count(a) == 1
new = '''J = json.load(open(R + "kit/egg_hunt_full_clips.json", encoding="utf-8")); J = J if isinstance(J, list) else J.get("clips") or list(J.values())[0]
def clipof(f): return max(q["n"] for q in J if q["startFrame"] <= f)
RP = [(2, 83, 123, "Night"), (5, 279, 322, "Early morning"), (6, 322, 357, "Early morning"), (11, 653, 718, "Sunset"), (25, 1541, 1585, "Park"), (29, 1767, 1814, "Park"), (33, 2045, 2132, "Bedroom, night"), (35, 2174, 2241, "Bedroom, night"), (36, 2241, 2297, "Closet"), (37, 2297, 2328, "Closet"), (38, 2328, 2438, "Closet"), (48, 2923, 2946, "Noon")]
T = [q for q in T if not any(x <= q[1] < y for _, x, y, _ in RP) and q[0] < 98]
BL = {}
for k, x, y, n in RP:
    f = min(y - 4, x + (y - x) * 2 // 3); ok = os.path.exists(R + f"film/review/{f:05d}.jpg")
    if not ok:
        z = [int(v[:5]) for v in os.listdir(R + "film/h1") if v[:5].isdigit() and x <= int(v[:5]) < y]
        if not z: continue
        f = min(z, key=lambda v: abs(v - f)); BL[f] = 1
    T.append((clipof(f), f, n + (", filmed again" if ok else ", test picture")))
for f, n in [(3280, "Night"), (3310, "Night"), (3372, "Green egg, empty"), (3434, "Yellow egg"), (3465, "Night"), (3520, "Night"), (3570, "Mom comes"), (3592, "Mouth opens"), (3625, "Inside the mouth"), (3707, "The egg shakes"), (3746, "Night"), (3785, "Hatching"), (3824, "Hatching"), (3876, "Hatched"), (3915, "Little henhouse"), (3954, "Little henhouse"), (3967, "It falls over"), (3993, "Eggs come back here"), (4060, "Eggs come back here"), (4086, "Lights on"), (4115, "Night"), (4136, "It runs home"), (4184, "Sunset"), (4252, "Late sunset"), (4304, "Night"), (4388, "Doors open"), (4460, "Inside"), (4496, "Inside"), (4532, "Inside"), (4568, "Slide"), (4628, "Tucked in"), (4664, "Early morning"), (4736, "Walking home"), (4796, "Sunrise"), (4840, "Sunrise"), (4870, "Sunrise"), (4900, "Ending"), (4920, "Last picture")]: T.append((clipof(f), f, n))
T.sort(key=lambda q: q[1])
'''
s = s.replace(a, new + a)
s = s.replace("in (90, 340, 700): p = R + f\"film/{'g8' if f == 700 else 'g7'}/{f:05d}.jpg\"", "in BL: p = R + f\"film/h1/{f:05d}.jpg\"")
s = s.replace('q = f"clip_{c:03d}.jpg"', 'q = f"p_{f:05d}.jpg"').replace("quality=86", "quality=82")
s = s.replace("One picture for each finished shot. Clips 4, 12 and 23 show test pictures of the repairs.", "The hatching starts at clip 114 and the ending at clip 132. A few repaired shots are still being filmed and show a test picture. In clip 108 and in clips 119 to 122 the spilled eggs come back on the street when I film them again.").replace("Egg Hunt: finished town shots</title>", "Egg Hunt: finished shots</title>").replace('R + "look/page10/"', 'R + "look/page11/"')
open("eh_page11.py", "w", encoding="utf-8").write(s)
