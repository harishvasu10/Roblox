"""AFTER the sample is filmed: loads T12b (takes 19 to 106), gives it the helpers of S12b-d, takes the new plan files. Keeps a copy of the sample's source in src_v2_sample."""
import shutil, os, subprocess, sys
R = r"SHORT14_FOLDER" + "\\"
assert not os.path.exists(R + "src_v2_sample"); shutil.copytree(R + "src", R + "src_v2_sample")
def ed(p, L):
    t = open(R + p, encoding="utf-8").read()
    for a, b in L: assert t.count(a) == 1, (p, a, t.count(a)); t = t.replace(a, b)
    open(R + p, "w", encoding="utf-8", newline="\n").write(t)
ed("src/T12a.luau", [("table.clear(S) local letters", "K.old = table.clone(S) table.clear(S) local letters")])
ed("src/Film12.luau", [('"World12", "T12a"}', '"World12", "T12a", "T12b"}')])
ed("src/Cam12.luau", [("(o.sizeMul or 1) local at", "(o.sizeMul or 1) if o.smin then size = math.max(size, o.smin) end local at")])
ed("src/S12b.luau", [("\tS[37] = ", "\tK.bath, K.tubboy = bath, tubboy\n\tS[37] = "), ("\tS[69] = ", "\tK.pair, K.street = pair, street\n\tS[69] = "), ("\tS[74] = ", "\tK.stroller = stroller\n\tS[74] = ")])
ed("src/S12c.luau", [("\tlocal TI = .07\n", "\tlocal TI = .07 K.rdoor = rdoor\n"), ("\tS[98] = ", "\tK.doll = doll\n\tS[98] = "), ("\tS[101] = ", "\tK.two = two\n\tS[101] = "), ("\tS[114] = ", "\tK.shd = shd\n\tS[114] = "), ("\tS[116] = ", "\tK.sat, K.crumbs = sat, crumbs\n\tS[116] = ")])
ed("src/S12d.luau", [("\tS[129] = ", "\tK.mouth = mouth\n\tS[129] = "), ("\tS[132] = ", "\tK.shrink = shrink\n\tS[132] = "), ("\tS[147] = ", "\tK.gold = gold\n\tS[147] = ")])
ed("tools/s12_data.py", [('"kit_v2/"', '"kit_v2b/"')])
print(subprocess.run([sys.executable, "s12_data.py"], cwd=R + "tools", capture_output=True, text=True).stdout[-900:])
