# clips 73 and 74: the held hands and the post must be seen (Lily farther out in 73, below him in 74)
import shutil
S = 'C:/Users/HP/Downloads/roblox_studio_short16/tools/'
shutil.copy(S + 'film16.py', 'C:/Users/HP/Downloads/roblox_studio_short16/safety/film16_0455_before_hands.py')
s = open(S + 'film16.py', encoding='utf8').read()
for a, b in (("'local J = W(LX - 4.0 + sw * .3, 1.6, 31.9)'", "'local J = W(LX - 4.3 + sw * .3, 1.7, 30.8)'"),
             ("'up(\"Lily\", LX - 5.1 + sw * .6, 32.1,'", "'up(\"Lily\", LX - 5.4 + sw * .6, 27.5,'")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
new = """    # 1 Jan 04:55: the held hands and the hand on the post must be seen
    ('TiltClipsB', '(hx - 2.5 - 11.4)', '(hx - 4.6 - 11.4)', 1),
    ('TiltClipsB', 'local J = W(hx - 1.4, 1.0, z - .1)', 'local J = W(hx - 2.3, 1.5, z + .3)', 1),
    ('TiltClipsB', 'local g2 = W(LX - .55, 1.9, 33.2) local d = RT(LX - 2.2 + sw * .15, 1.35, 33.3,', 'local g2 = W(LX - .75, 3.3, 33.1) local d = RT(LX - 2.2 + sw * .15, 1.35, 31.9,', 1),
"""
k = s.index('\n]\n', s.index('PATCH = [')) + 1; s = s[:k] + new + s[k:]
compile(s, 'f', 'exec'); open(S + 'film16.py', 'w', encoding='utf8', newline='\n').write(s); print('patched')
