def ed(p, L):
    t = open(p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
# beaten claw: flat hand, palm up, on the stone under the human fist and a little to his own side
ed("../src/Act12.luau", [
 ('palm = pal, shape = "hand", size = .9, pole = pole}, L = o.L or', 'palm = pal, shape = win > .5 and "flat" or "hand", size = .9, pole = pole}, L = o.L or'),
 ("if W.Y < TOP + .34 * s then", "W -= V3(.50 * s * win, 0, 0) if W.Y < TOP + .34 * s then"),
])
print("ok")
