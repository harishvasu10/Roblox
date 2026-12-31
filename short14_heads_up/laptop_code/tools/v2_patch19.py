import re
D = r"SHORT14_FOLDER\tools" + "\\"
t = open(D + "s12_sound.py", encoding="utf-8").read()
def r1(a, b):
    global t; assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
r1('pa(1, .06, mix(', 'pa(1, .20, mix('); r1('x = i * (D_(4) - .1) / 5;', 'x = i * D_(4) / 5;'); r1('pa(6, .3, slam(1.1)', 'pa(6, .2, slam(1.1)'); r1('at(9, .6, slam(1.2, .5)', 'at(9, .8, slam(1.2, .5)')
r1('pa(16, .2, slam(1.1)', 'pa(16, .18, slam(1.1)'); r1('pa(17, .3, slam(1.1)', 'pa(17, .98, slam(1.1)'); r1('at(17, .4, paper(.9)', 'at(17, .98, paper(.9)'); r1('pa(18, .9, slam(1.1, .6)', 'pa(18, 1.05, slam(1.1, .6)')
print(re.findall(r'"s12_\w+\.(?:wav|txt)"', t), [l[:200] for l in t.splitlines() if "s12_" in l and ("open(" in l or "save(" in l)])
t = re.sub(r'"s12_(sfx|music|mix)\.wav"', r'"s12_\1_v2.wav"', t); t = t.replace("s12_cues.txt", "s12_cues_v2.txt")
open(D + "s12_sound_v2.py", "w", encoding="utf-8", newline="\n").write(t)
