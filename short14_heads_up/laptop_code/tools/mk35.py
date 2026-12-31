import shutil, re
T = "SHORT14_FOLDER/tools/"
def ed(f, pairs):
    s = open(T + f, encoding="utf-8").read(); shutil.copy(T + f, T + "../backup_2812/" + f + ".before35")
    for a, b in pairs: assert s.count(a) == 1, (f, s.count(a), a[:60]); s = s.replace(a, b)
    open(T + f, "w", encoding="utf-8", newline="\n").write(s)
# measure: rules of the pause in one place
s = open(T + "eh_measure.py", encoding="utf-8").read()
s = s.replace('if __name__ == "__main__":', '''PAUSE, GOON, HARD, COMMIT = 1.5, 1.8, 1.0, 4.0
LOG = {"trims": 0, "paused": 0.0, "low": 99.0, "priv": 0.0, "ws": 0.0}
def care(maxwait=900):
    """before every picture. Enough memory -> goes on at once. Under 1.5 GB -> filming pauses, my Studio stays open and gives its unused pages back, on again from 1.8 GB.
    False = memory keeps falling (under 1.0 GB, or under 4 GB commit left): my Studio has to be closed"""
    p = pid(); f, c, _ = full(); w, v, _ = proc(p); LOG["low"] = min(LOG["low"], f); LOG["priv"] = max(LOG["priv"], v); LOG["ws"] = max(LOG["ws"], w)
    if f >= PAUSE and c >= COMMIT: return True
    t = time.time(); trim(p); LOG["trims"] += 1
    while time.time() - t < maxwait:
        time.sleep(1); f, c, _ = full()
        if c < COMMIT or (f < HARD and time.time() - t > 5): LOG["paused"] += time.time() - t; return False
        if f >= GOON: LOG["paused"] += time.time() - t; return True
        if int(time.time() - t) % 20 == 19: trim(p)
    LOG["paused"] += time.time() - t; return False
if __name__ == "__main__":''', 1)
open(T + "eh_measure.py", "w", encoding="utf-8", newline="\n").write(s)
ed("eh_film.py", [
 ("import eh_test\n", "import eh_test, eh_measure as mem\n"),
 ('guard.start("eh_film", minutes=mins + 2)', 'guard.start("eh_film", minutes=mins + 2, mingb=.8, minpc=5)'),
 ("            if awake(): hits += 1\n            r = s.luau", '            if not mem.care(): print("MEMORY too low, my Studio has to be closed, next picture", i, flush=True); break\n            if awake(): hits += 1\n            r = s.luau'),
 ('"s each, window or picture trouble:", hits)', '"s each, window or picture trouble:", hits, "| memory:", {k: round(v, 2) for k, v in mem.LOG.items()})'),
])
s = open(T + "eh_check.py", encoding="utf-8").read(); print([l for l in s.split("\n") if "guard." in l])
