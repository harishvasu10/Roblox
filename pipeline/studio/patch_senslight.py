"""Puts SensLight into the film. Run once from the tools folder: python patch_senslight.py
Needs ../src/senslight.luau next to film.luau. Keeps the old files as *.before_senslight. Running it twice changes nothing."""
import shutil, os
def edit(path, pairs):
    t = open(path, encoding="utf-8").read()
    if "SensLight" in t: print(path, "already done"); return
    for old, new in pairs:
        assert t.count(old) == 1, f"{path}: expected this once, found {t.count(old)} times: {old[:80]}"
        t = t.replace(old, new)
    shutil.copy(path, path + ".before_senslight"); open(path, "w", encoding="utf-8", newline="").write(t); print(path, "patched")
assert os.path.exists("../src/senslight.luau"), "copy senslight.luau into src first"
edit("../src/film.luau", [
    ("local look\nlocal function light(m)\n\tif look == m then return end look = m\n",
     "local look\nlocal SL = require(script.Parent:WaitForChild(\"SensLight\"))\nlocal function light(m)\n\tif look == m then return end look = m SL.apply(m)\n"),
    ("H.finish() hideUnused() return i",
     "H.finish() hideUnused() if Film.cf then local c = workspace.CurrentCamera SL.follow(Film.cf, c.Focus.Position, c.FieldOfView, i) end return i"),
])
edit("filmio.py", [
    ("def load(s):\n", "def load(s):\n    SLT = open(\"../src/senslight.luau\", encoding=\"utf-8\").read()  # SensLight\n"),
    ("{\"Film\",\"Film2\"}", "{\"Film\",\"Film2\",\"SensLight\"}"),
    ("m(\"Film\",[==[' + A", "m(\"SensLight\",[==[' + SLT + ']==]) m(\"Film\",[==[' + A"),
])
