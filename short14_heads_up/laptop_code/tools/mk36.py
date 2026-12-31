import shutil
T = "SHORT14_FOLDER/tools/"
def ed(f, pairs):
    s = open(T + f, encoding="utf-8").read(); shutil.copy(T + f, T + "../backup_2812/" + f + ".before36")
    for a, b in pairs: assert s.count(a) == 1, (f, s.count(a), a[:60]); s = s.replace(a, b)
    compile(s, f, "exec"); open(T + f, "w", encoding="utf-8", newline="\n").write(s)
ed("eh_run.py", [
 ("import guard, eh_test\n", "import guard, eh_test, eh_measure as mem\n"),
 ("Memory: less than 2.45 GB free before a shot, or a shot stopped by the guard -> save, close and open MY Studio, go on.", "Memory (measured 29 Dec 2026): Studio needs about 1.3 GB while filming when its unused pages are given back. eh_film pauses under 1.5 GB free and goes on from 1.8 GB; only when memory keeps falling, or Studio has grown over 6.5 GB, MY Studio is closed, and opened again from 3.9 GB free."),
 ("    # never open Studio into too little memory: wait for 5.5 GB free, three readings in a row\n", "    # enough to open Studio safely, three readings in a row\n"),
 ("NEED = 5.5; restart()", """NEED = 3.9
if guard.alive(mem.pid()) and mem.proc(mem.pid())[1] > .5: say("my Studio is open, free", round(guard.memory()[0], 1))
else: restart()"""),
 ("        if guard.memory()[0] < 2.45: tries += 1; restart()\n", "        if mem.proc(mem.pid())[1] > 6.5: say('Studio has grown'); tries += 1; restart()\n"),
 ('''            if "STOPPED" not in r.stdout: time.sleep(5)
''', '''            if "time over" in r.stdout: continue
            if "STOPPED" not in r.stdout: time.sleep(5)
'''),
 ('" ".join(r.stdout.split("\\n")[-6:])[-230:]', '" ".join(r.stdout.split("\\n")[-6:])[-330:]'),
])
ed("eh_open.py", [
 ("import guard\n", "import guard, threading, eh_measure as mem\n"),
 ("    from studio import Studio\n", """    # while it loads: unused pages go back as soon as less than 1.8 GB is free; closed at once under 0.8 GB
    def watch():
        while True:
            f = free()
            if f < .8: subprocess.run(["taskkill", "/PID", str(p.pid), "/F"]); print("CLOSED while loading, too little memory", flush=True); os._exit(9)
            if f < 1.8: mem.trim(p.pid)
            time.sleep(1.5)
    threading.Thread(target=watch, daemon=True).start()
    from studio import Studio
"""),
 ("s = Studio(); s.close(); print(", "s = Studio(); s.close(); time.sleep(3); mem.trim(p.pid); time.sleep(3); print("),
])
