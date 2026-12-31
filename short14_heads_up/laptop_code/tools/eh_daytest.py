"""python eh_daytest.py day : clip 57 (picture 1849) once more in another light -> film/day_<day>/01849.jpg. The change in Film13.luau is only for this and is always taken back."""
import sys, os, subprocess
R = "SHORT14_FOLDER/"; p = R + "src/Film13.luau"; d = sys.argv[1]; F = sys.argv[2] if len(sys.argv) > 2 else "1849"
s0 = open(p, encoding="utf-8", newline="").read(); a = 'function K.place(n, day) PL.use(n, day)'; assert s0.count(a) == 1 and "DAYTEST" not in s0
s = s0.replace(a, f'function K.place(n, day) local DAYTEST = "{d}" day = DAYTEST PL.use(n, day)').replace("K.O = PL.O K.placed = n .. day end", 'K.O = PL.O K.placed = n .. day if K.fore and not K.ghost then K.fore{{"eggs", 2.6, -8.6, 30, 1, 5, 2}, {"eggs", -2.4, -7.4, 80, 1, 5, 6}} end if day == "snight" and PL.lamps then ST.spot("dm", V3(-22, 30, -26), V3(0, 2, 0), C3(158, 184, 255), 1.0, 90, 46, true) ST.spot("dl0", V3(9, 10, -7), V3(1.5, 0, .5), C3(255, 200, 128), 1.7, 34, 112, true) for i, v in K.O.lamps do ST.spot("dl" .. i, v + V3(0, .2, -.5), v * V3(1, 0, 1) + V3(0, 0, -4), C3(255, 206, 134), 1.8, 28, 118, i < 3) local b = not K.ghost and K.bit(CF(v), V3(.86, 1.02, .86), C3(255, 206, 120)) if b then b.Material = Enum.Material.Neon end end end end'); assert s.count("DAYTEST") == 2 and '"snight" and PL.lamps' in s
out = R + f"film/day_{d}/"; os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(out + f)
try:
    open(p, "w", encoding="utf-8", newline="").write(s); e = dict(os.environ, LIST=F); r = subprocess.run([sys.executable, "eh_film.py", "0", "4924", "1", f"day_{d}", "3"], capture_output=True, text=True, encoding="utf-8", errors="replace", env=e)
finally: open(p, "w", encoding="utf-8", newline="").write(s0)
print(d, os.listdir(out), r.stdout[-260:].replace("\n", " | "), r.stderr[-200:])
