"""clip number in the corner was one too low; guard in the 4K and check tools. One time only."""
T = "SHORT14_FOLDER/tools/"
def ed(n, *p):
    t = open(T + n, encoding="utf-8").read()
    for a, b in p: assert t.count(a) == 1, (n, t.count(a), a[:70]); t = t.replace(a, b)
    compile(t, n, "exec"); open(T + n, "w", encoding="utf-8", newline="").write(t); print("ok", n)
ed("v5_small.py", ('f"clip {OF[i]}   ', 'f"clip {OF[i] + 1}   '))
ed("v5_small3.py", ('"pictures, clips", OF[q[0]], "to", OF[q[-1]],', '"pictures, clips", OF[q[0]] + 1, "to", OF[q[-1]] + 1,'), ("clips {OF[q[0]]} to {OF[q[-1]]}</h2>", "clips {OF[q[0]] + 1} to {OF[q[-1]] + 1}</h2>"))
ed("guard.py", ("def start(name, minutes=20, mingb=None):\n    global MINGB", "def start(name, minutes=20, mingb=None, minpc=None):\n    global MINGB, MINPC"), ("MINGB = mingb or MINGB", "MINGB = mingb or MINGB; MINPC = minpc or MINPC"))
ed("v2_seg.py", ("import numpy as np\n", 'import numpy as np, guard\nif A[0] == "run": guard.start("seg", float(A[1]) + 25, 1.0, 6)  # one run at a time, stops itself when memory gets short\n'),
   ("q1 = subprocess.Popen(", "q1 = guard.popen("), ("q2 = subprocess.Popen(", "q2 = guard.popen("), ("subprocess.PIPE, stdout=subprocess.PIPE, creationflags=PRI)", "subprocess.PIPE, stdout=subprocess.PIPE)"), ("cwd=RM, creationflags=PRI)", "cwd=RM)"),
   ("have = {int(k) for k, v in _j.items() if v == _s}", "have = {int(k) for k, v in _j.items() if v == _s or 'any' in A}"))
