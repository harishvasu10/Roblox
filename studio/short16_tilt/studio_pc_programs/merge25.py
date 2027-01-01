import re
S = 'C:/Users/HP/Downloads/roblox_studio_short16/tools/'
s = open(S + 'film16_r25.py', encoding='utf8').read()
i = s.index('    # 1 Jan 02:16'); j = s.index('\n]\n', i); s = s[:i] + '    # 1 Jan 02:16 (boy at the gate): the new kit has its own way, ours is taken out' + s[j:]
assert s.count('E.STAY = {[2335] = 29}') == 1; s = s.replace('E.STAY = {[2335] = 29}', 'E.STAY = {}')
compile(s, 'f', 'exec'); open(S + 'film16.py', 'w', encoding='utf8', newline='\n').write(s)
t = open(S + 'stage16.luau', encoding='utf8').read()
open('C:/Users/HP/Downloads/roblox_studio_short16/safety/stage16_0305.luau', 'w', encoding='utf8', newline='\n').write(t)
for a, b in (('local farG function T.farModel()', 'local nohands local farG function T.farModel()'), ('local armparts local function nohands()', 'local armparts function nohands()'), ('q.frame = q.frame or R * CF(0, 21, -9) F.pose(q)', 'q.frame = q.frame or R * CF(0, 21, -9) F.pose(q) nohands()')):
    assert t.count(a) == 1, a; t = t.replace(a, b)
open(S + 'stage16.luau', 'w', encoding='utf8', newline='\n').write(t); print('merged')
