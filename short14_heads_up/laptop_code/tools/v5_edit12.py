T = "SHORT14_FOLDER\\tools\\"
def ed(f, L):
    t = open(T + f, encoding="utf-8-sig").read()
    for a, b in L: assert t.count(a) == 1, (f, t.count(a), a[:70]); t = t.replace(a, b)
    open(T + f, "w", encoding="utf-8", newline="").write(t); print(f, len(L))
ed("v5_shots1.lua.txt", [(" bar(12, sh, hp, .11)", ""), ("bar(13, hp + V3(-.06, -.030, 0)", "bar(12, sh, hp, .11) bar(13, hp + V3(-.06, -.030, 0)")])
ed("v5_shots6.lua.txt", [("A(BR.X, BR.Y - .04, BR.Z, .34, 0), A(BR.X, BR.Y - .06, BR.Z, .52, 0), {el = 38", "A(BR.X, BR.Y + .02, BR.Z, .30, 0), A(BR.X, BR.Y, BR.Z, .44, 0), {el = 66"),
  ("PL.foamsoft = true end", "PL.foamsoft = true end for _, n in {58, 59} do local s0 = S[n] S[n] = function(...) s0(...) PL.foamsoft = true end end")])
