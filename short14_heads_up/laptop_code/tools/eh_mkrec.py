"""python eh_mkrec.py : s12_rec.py -> eh_rec.py (Short 13: own loader, memory guard, one converter at a time, no battery pause)"""
t = open("s12_rec.py", encoding="utf-8").read()
def rep(a, b):
    global t
    assert t.count(a) >= 1, a; t = t.replace(a, b)
rep("Recorder of Short 12:", "Recorder of Short 13 (made from s12_rec.py by eh_mkrec.py):"); rep(" Pauses by itself when the battery is low.", ""); rep("s12_rec.py", "eh_rec.py")
rep("from s12_look import cut, shots, C, load, R", "import guard\nfrom eh_look import cut, shots, C, load, R"); rep("from s12_power import must_pause", "must_pause = lambda: False")
rep(' or cut[n - 1] in (275, 321, 679) or cut[p - 1] in (275, 321, 679)', ''); rep('    try:\n        vs = s.luau', '    try:\n        time.sleep(3); print("free", round(guard.memory()[0], 2), "GB before Play", flush=True)\n        vs = s.luau'); rep('raise SystemExit("film did not load")\n', 'raise SystemExit("film did not load")\n        print("free", round(guard.memory()[0], 2), "GB film loaded", flush=True)\n')
rep("ThreadPoolExecutor(3)", "ThreadPoolExecutor(1)")
rep("p = subprocess.run([FP,", "guard.check(); p = subprocess.run([FP,"); rep("P = subprocess.Popen(", "P = guard.popen("); rep("stdout=subprocess.PIPE, creationflags=LOW, cwd=FD", "stdout=subprocess.PIPE, cwd=FD")
rep('p = _pl[n - 1]; w = p.split()[0]; return "BEACH" if w in ("BEACH", "SEA", "LIGHTHOUSE") else p.split(",")[0]', 'return _pl[n - 1]')
rep('    m = ARGV[1]\n', '    m = ARGV[1]; guard.start("eh_rec", minutes=45)\n'); t = t.rstrip() + "\n    guard.report()\n"
open("eh_rec.py", "w", encoding="utf-8", newline="\n").write(t); compile(t, "eh_rec.py", "exec"); print("eh_rec.py made")
