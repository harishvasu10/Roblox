def edit(p, reps):
    t = open(p, encoding="utf-8-sig").read()
    for a, b in reps:
        assert a in t, (p, a); t = t.replace(a, b)
    open(p, "w", encoding="utf-8").write(t)
