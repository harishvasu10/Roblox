"""python hu_tune.py pictures key=v,v,v key=v,v ... : tries every mix of F.P values in edit mode, prints the ten with the smallest overlaps of Grimthumb (own arms, own columns, brow, lamps, floor deeper than .45)"""
import sys, itertools, time
sys.stdout.reconfigure(encoding="utf-8")
import guard, eh_test, hu_check
from studio import Studio
guard.start("hu_tune", minutes=6, mingb=1.0, minpc=6); eh_test.calm(120); s = Studio()
fr = [i for p in sys.argv[1].split(",") for i in (range(int(p.split("-")[0]), int(p.split("-")[1]) + 1) if "-" in p else [int(p)])]
keys = [a.split("=")[0] for a in sys.argv[2:]]; vals = [[float(x) for x in a.split("=")[1].split(",")] for a in sys.argv[2:]]
assert eh_test.put(s, [m for m in eh_test.BASE if m not in hu_check.EX] + hu_check.EX, "Film14")
out = []; t0 = time.time(); print("free", guard.memory()[0], "mixes", len(list(itertools.product(*vals))), flush=True)
for v in itertools.product(*vals):
    r = s.luau("local F=shared.F " + " ".join(f"F.P.{k}={x}" for k, x in zip(keys, v)) + " local t=F.thru({%s},.12) return t" % ",".join(map(str, fr)))
    L = [l for l in r.split("\n") if __import__("os").environ.get("FILTER", "GRIM") in l and "| floor" not in l and "|" in l]; L = [(float(l.split()[0]), l) for l in L]
    out.append((sum(max(0, d - .15) for d, _ in L), max([d for d, _ in L] or [0]), dict(zip(keys, v)), [l for _, l in L[:3]]))
    if time.time() - t0 > 240: print("time over"); break
for o in sorted(out, key=lambda o: o[1] + .15 * o[0])[:8]: print("%.2f max %.2f" % o[:2], o[2], o[3])
guard.report() if hasattr(guard, "report") else None
