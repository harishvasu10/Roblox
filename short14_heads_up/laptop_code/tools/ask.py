"""python ask.py <file.luau>: starts the film in Play, runs the file on the client (F, K, ST, CUT are given) and prints what it returns"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
from filmio import *
s = Studio(); load(s)
try:
    if play(s): print(s.luau("local F=shared.F local K,ST=F.K,F.ST local CUT=require(game.ReplicatedStorage.Cuts) " + open(sys.argv[1], encoding="utf-8").read(), "Client", 300))
finally: stop(s); s.close()
