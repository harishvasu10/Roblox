"""python s10_ask.py file.lua   play the film once and run the Luau text of the file in it (shared.F = the film). Prints the answer."""
import sys, time
ARGV = sys.argv[:]; sys.argv = [sys.argv[0], "x"]
from s10_look import cut, load, R
sys.argv = ARGV
from studio import Studio
from filmio import play, stop
s = Studio(); load(s)
try:
    if not play(s): print(s.text(s.tool("get_console_output", {}))[-2500:]); raise SystemExit("film did not load")
    for f in ARGV[1:]: print(s.luau(open(f, encoding="utf-8").read(), "Client"))
finally: stop(s)
