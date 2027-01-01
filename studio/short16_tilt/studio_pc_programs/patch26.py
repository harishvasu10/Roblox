import shutil
S = 'C:/Users/HP/Downloads/roblox_studio_short16/'
shutil.copy(S + 'tools/film16.py', S + 'safety/film16_0405_r25_first.py')
s = open(S + 'tools/film16.py', encoding='utf8').read()
new = r"""    # 1 Jan 04:05: four small repairs on the new kit, all in the changed pictures
    # clip 74: the boy's right hand was 2.7 studs from Lily's hand; Lily hangs 2.5 studs higher, so the hands really meet
    ('TiltClipsB', 'local J = W(LX - 4.0 + sw * .3, 1.5, 29.5)', 'local J = W(LX - 4.0 + sw * .3, 1.6, 31.9)', 1),
    ('TiltClipsB', 'up("Lily", LX - 5.1 + sw * .6, 29.7,', 'up("Lily", LX - 5.1 + sw * .6, 32.1,', 1),
    # clip 72: Lily was suddenly there in the corner at 2393; she slides in from below
    ('TiltClipsB', 'up("Lily", 11.4, z - 10.2 + 3.2 * ss(F[72], F[73], f),', 'up("Lily", 11.4, z - 10.2 - 6 * (1 - ss(F[71] - 1, F[71] + 24, f)) + 3.2 * ss(F[72], F[73], f),', 1),
    # clip 133: Shop and Pizza jumped aside at 4539; the row steps aside softly
    ('TiltClipsC', 'local w = ss(0, 1, 1.7 - abs(zz - z) / 3.2) A.pose', 'local soft_ = ss(F[132] - 1, F[132] + 11, f) b = b * soft_ local w = soft_ * ss(0, 1, 1.7 - abs(zz - z) / 3.2) A.pose', 1),
"""
i = s.index('\n]\n', s.index('PATCH = [')) + 1
s = s[:i] + new + s[i:]
a = 'Lily = V3(-1.5, 0, 0)}'; assert s.count(a) == 1; s = s.replace(a, 'Lily = V3(-3, 0, 0)}')
compile(s, 'f', 'exec'); open(S + 'tools/film16.py', 'w', encoding='utf8', newline='\n').write(s); print('ok')
