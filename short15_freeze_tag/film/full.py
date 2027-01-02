from run15 import rec
import json,math
o,rest=rec('''for f = 0, DT.shots[#DT.shots][2] - 1 do local ok, e = pcall(D.at, f) if not ok then print("ERR " .. f .. " " .. tostring(e)) else D.emit("" .. f) end end
for _, h in {"hook2", "hook3"} do for f = 0, 102 do local ok, e = pcall(D.at, f, h) if not ok then print("ERR " .. h .. f .. " " .. tostring(e)) else D.emit(h .. "_" .. f) end end end''','/tmp/f15/full.json')
print(len(o),rest[:10])
from collections import Counter,defaultdict
W=defaultdict(list)
for x in o:
    for w in x['w']: W[(str(x['shot']) if x['tag'].isdigit() else x['tag'][:5], w.split(':')[0],w.split(' ')[1])].append(x['f'])
print('faults over all frames:')
for k,v in sorted(W.items(),key=lambda z:z[0]):
    if k[1]!='STEP': print(k,len(v),v[0],v[-1])
J=defaultdict(list)
import re
cuts={int(x) for x in re.findall(r'\{(\d+), \d+\}',open('/tmp/f15/Data15.luau').read().split('clip = ')[1])}
for p,q in zip(o,o[1:]):
    if q['f'] in cuts or p['shot']!=q['shot'] or q['f']<p['f'] or p['tag'].isdigit()!=q['tag'].isdigit(): continue
    for n in q['act']:
        if n in p['act']:
            for nm,g in (('body',lambda a:a['F']['Torso'][:3]),('R',lambda a:a['R'][2]),('L',lambda a:a['L'][2])):
                d=math.dist(g(p['act'][n]),g(q['act'][n]))
                if d>(1.0 if nm=='body' else 1.25): J[(q['shot'],n,nm)].append((round(d,1),q['f']))
        
    if p.get('rc') and q.get('rc'):
        for nm in('root','R','L'):
            if nm in p['rc'] and nm in q['rc']:
                g=(lambda r:r['root'][:3]) if nm=='root' else (lambda r:r[nm]['at'])
                d=math.dist(g(p['rc']),g(q['rc']))
                if d>(.8 if nm=='root' else 1.6): J[(q['shot'],'RC',nm)].append((round(d,1),q['f']))
    d=math.dist(p['cam']['C'],q['cam']['C'])
    if d>1.8: J[(q['shot'],'CAM','')].append((round(d,1),q['f']))
print('jumps:')
for k,v in J.items(): print(k,max(v),len(v))
