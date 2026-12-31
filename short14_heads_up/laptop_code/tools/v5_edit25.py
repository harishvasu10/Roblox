"""guard in the last check tools and in the old self-starting ones; join over a temporary name. One time only."""
T = "SHORT14_FOLDER/tools/"
def ed(n, *p):
    t = open(T + n, encoding="utf-8").read()
    for a, b in p: assert t.count(a) >= 1, (n, a[:70]); t = t.replace(a, b)
    compile(t, n, "exec"); open(T + n, "w", encoding="utf-8", newline="").write(t); print("ok", n)
G = 'import guard; guard.start("%s", 15, 1.5, 9)\nimport numpy as np\n'
ed("v2_check4k.py", ("import numpy as np\n", G % "check4k"), ("subprocess.Popen(", "guard.popen("))
ed("v2_same.py", ("import numpy as np\n", G % "same")); ed("v2_freeze.py", ("import numpy as np\n", G % "freeze"))
S = 'if __name__ == "__main__" and not globals().get("PART") and ARGX[:1] != ["part"]: import guard; guard.start("%s", 25, 1.5, 9)\n'
# the three old makers start copies of themselves (with other arguments): switched off, their functions stay readable for the other tools
for n, mark in (("v2_review4.py", "t0 = time.time(); print(\"pictures\""), ("v5_small.py", "t0 = time.time()\nfor g in")):
    ed(n, (mark, 'sys.exit("switched off: starts several copies of itself. Use v5_end.py small")\n' + mark))
