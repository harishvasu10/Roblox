"""light, no Studio: syntax and unknown names in the cues; the slow flicker check rebuilt beside the fast one, to compare both after filming"""
import ast, builtins, re
T = "SHORT14_FOLDER/tools/"
rd = lambda n: open(T + n, encoding="utf-8").read()
cues = rd("eh_cues2.py"); snd = rd("eh_sound.py"); base = rd("s12_sound.py")
ast.parse(snd)
def bound(src):
    o = set()
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store): o.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)): o.add(n.name)
        elif isinstance(n, ast.arg): o.add(n.arg)
        elif isinstance(n, ast.alias): o.add((n.asname or n.name).split(".")[0])
    return o
ok = bound(cues) | bound(snd) | bound(base) | set(dir(builtins))
used = {n.id for n in ast.walk(ast.parse(cues)) if isinstance(n, ast.Name)}
print("unknown names in the cues:", sorted(used - ok))
print("sound files used:", sorted(set(re.findall(r'S_\("([^"]+)"', cues))), "| not used in the sample:", sorted(set(re.findall(r'S_\("([^"]+)"', cues)) - set(re.findall(r'S_\("([^"]+)"', snd))))
print("cues:", len(re.findall(r"(?m)(?:^|; |\[)(?:T|K)\(", cues)))
# slow flicker check = fix14 taken back
s = rd("eh_flick.py"); f = rd("fix14.py")
pairs = []
for n in ast.walk(ast.parse(f)):
    if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "rep": pairs.append((n.args[0].value, n.args[1].value))
for a, b in pairs: assert s.count(b) == 1, b[:60]; s = s.replace(b, a)
s = s.replace("look/flick_{", "look/flickslow_{"); ast.parse(s)
open(T + "eh_flick_slow.py", "w", encoding="utf-8").write(s); print("eh_flick_slow.py written,", len(pairs), "changes taken back")
