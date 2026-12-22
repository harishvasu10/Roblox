import sys
sys.stdout.reconfigure(encoding="utf-8")
from studio import Studio
s = Studio()
A, B = (open(f"../src/{n}.luau", encoding="utf-8").read() for n in ("film", "film2"))
B = B.replace("return function(H, S)", "local FILM2 = function(H, S)", 1)
A = A.replace('require(script.Parent:WaitForChild("Film2"))(H, S)', "FILM2(H, S)").replace("return Film", "return 'fine'")
print(s.luau(A.replace("FILM2(H, S)", ""))[:700]); print(s.luau(B + "\n do " + A + "\n end")[:900]); s.close()
