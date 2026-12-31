"""Reads every film script for typing errors inside Studio, without starting the game. python s12_check.py"""
import os, sys
from s12_look import MODS, R
from studio import Studio
s = Studio(); bad = 0
for n in MODS + ["Film12"]:
    p = R + f"src/{n}.luau"
    if not os.path.exists(p) or n in ("Data12", "S12Manifest", "S12Props"): continue
    r = s.luau("local f,e=loadstring([==[" + open(p, encoding="utf-8").read() + "]==]) return f and 'ok' or e"); bad += r.strip() != "ok"; print(n, r.strip()[:300])
s.close(); sys.exit(1 if bad else 0)
