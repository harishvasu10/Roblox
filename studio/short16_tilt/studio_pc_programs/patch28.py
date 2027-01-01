# clip 21 in the light of the approved review ("sunrise"); the kits since r20 have "day" there. Also lists every other shot whose light differs between kit r17 (review) and now
import re, glob
S = 'C:/Users/HP/Downloads/roblox_studio_short16/'
def lights(files):
    o = {}
    for f in files:
        t = open(f, encoding='utf8').read()
        for m in re.finditer(r'\n\t*(?:U\.)?(street|shot)\((\d+), ?', t):
            j = t.find('\n\tstreet(', m.end()); k = t.find('\n\tshot(', m.end()); e = min(x for x in (j, k, len(t)) if x > 0); b = t[m.start():e]
            o[int(m[2])] = re.match(r'"\w+", ?"(\w+)"', t[m.end():m.end() + 40])[1] if m[1] == 'shot' and re.match(r'"\w+", ?"(\w+)"', t[m.end():m.end() + 40]) else (re.findall(r'end, "(\w+)"\)', b) or ['midnight'])[0]
    return o
a = lights(glob.glob(S + 'film_in/tilt_code_r17/**/TiltClips*', recursive=True)); b = lights(glob.glob(S + 'tools/film/TiltClips*.luau'))
print(len(a), len(b), 'different light:', {k: (a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)})
t = open(S + 'tools/film/TiltClipsC.luau', encoding='utf8').read(); i = t.index('street(12, 0,'); j = t.index('\n', i); l = t[i:j]; print(l[-60:])
old = l[-60:]; assert t.count(old) == 1 and l.endswith('"day")')
s = open(S + 'tools/film16.py', encoding='utf8').read(); k = s.index('\n]\n', s.index('PATCH = [')) + 1
if 'clip 21 in the light' not in s:
    s = s[:k] + "    # 1 Jan 04:25: clip 21 in the light of the approved review\n    ('TiltClipsC', %r, %r, 1),\n" % (old, old[:-5] + 'sunrise")') + s[k:]
    compile(s, 'f', 'exec'); open(S + 'tools/film16.py', 'w', encoding='utf8', newline='\n').write(s); print('patched')
