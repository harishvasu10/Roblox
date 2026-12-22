F = "../src/film2.luau"; s = open(F, encoding="utf-8").read()
def rp(a, b):
    global s
    assert s.count(a) >= 1, a[:100]; s = s.replace(a, b)
rp("CROSS = {RA = {80, 0, -68}, LA = {56, 0, 62}}", "CROSS = {RA = {-14, 0, 38}, LA = {-14, 0, -38}}")
rp("h - .06, 1.25, .2, -2)", "h - .06, 1.1, .35, -1.3)")
rp("bub(V3(2.7, 7.3 + .1 * a, 21), .5)", "bub(V3(1.9, 7.6 + .1 * a, 21), .45)")
rp("H = 26, y = 14, p = 20, f = .36, v = 46}, {T = V3(8, 5, -22), H = 30, y = -10, p = 24}", "H = 26, y = 14, p = 20, f = .32, v = 46}, {T = V3(5, 5, -23), H = 28, y = -8, p = 24}")
open(F, "w", encoding="utf-8").write(s)
s = open("fast.py", encoding="utf-8").read()
a, b = s.index("s = Studio()"), s.index("print(s.luau('''"); s = s[:a] + "s = Studio(); load(s)\nif not play(s): stop(s); raise SystemExit('film did not load')\n" + s[b:]
rp("from studio import Studio\n", "from studio import Studio\nfrom filmio import *\n")
a, b = s.index("pcall(function() game:GetService(\"StarterGui\")"), s.index("local g=Instance.new"); s = s[:a] + "local F=shared.F local pg=game.Players.LocalPlayer.PlayerGui\n" + s[b:]
rp("for i=0,11 do local f=", "for i=0,14 do local f=")
rp("for i=0,11 do local on = i==0 or (i<=10 and bit32.extract(n,i-1)==1)", "local par=bit32.countlz(0)*0 for q=0,11 do par=bit32.bxor(par,bit32.extract(n,q)) end for i=0,14 do local on = i==0 or (i<=12 and i>0 and bit32.extract(n,i-1)==1) or (i==13 and par==1)")
rp("shared.code(1023)", "shared.code(4095)")
a, b = s.index("CUT = [0, 1.27"), s.index("G, cur, sec"); s = s[:a] + s[b:]
rp("for n, g in enumerate(G):\n", "FROM = int(sys.argv[5]) if len(sys.argv) > 5 else 0; print(len(G), 'parts', flush=True)\nfor n, g in enumerate(G):\n    if n < FROM: continue\n")
open("fast.py", "w", encoding="utf-8").write(s)
s = open("pick.py", encoding="utf-8").read()
rp("for j in range(12)]", "for j in range(15)]"); rp("c[11] > .4", "c[14] > .4"); rp("for j in range(1, 11) if c[j] > .5)", "for j in range(1, 13) if c[j] > .5)")
rp("if n != 1023:", "if (bin(n).count('1') % 2 == 1) != (c[13] > .5): continue\n    if n != 4095:")
open("pick.py", "w", encoding="utf-8").write(s)
