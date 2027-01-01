cd /mnt/project-files/short20/film
python3 glide.py | grep -E "Err|File|line|changed"; python3 rodfix.py; python3 rodfix2.py; python3 liftfix.py; python3 jump118.py; python3 capfix.py; python3 rodface.py; python3 popfix.py; python3 linefix.py; python3 midfix.py; python3 handfix.py; python3 floorfix.py; python3 /tmp/chk/hold.py; python3 - <<'P'
import json
g=set(json.load(open('/tmp/f17/glide.json'))['clips']); C=json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json')); W={f for c in C if c['n'] in g for f in range(c['startFrame'],c['endFrame'])}
A={}
for l in open('/tmp/f17/all.txt'): q=json.loads(l); A[q['f']]=q
json.dump([A[f] for f in sorted(W)],open('/tmp/f17/chg.json','w'))
# jumps: a person that moves/turns more than normal from one picture to the next while seen
import numpy as np
def seen(c,p):
    q=np.array(c['cf'][:3]);M=np.array(c['cf'][3:]).reshape(3,3); l=(np.array(p)-q)@M; t=np.tan(np.radians(c['fov']/2)); return -l[2]>1 and abs(l[0])<-l[2]*t*.5625+.5 and abs(l[1])<-l[2]*t+.5
F=sorted(A); G=set(json.load(open('/tmp/f17/glide.json'))['shots']); out={}
for a,b in zip(F,F[1:]):
    if A[a]['shot']!=A[b]['shot'] and A[b]['shot'] not in G: continue
    x,y=A[a]['act'],A[b]['act']
    for k in set(x)|set(y):
        if k in x and k in y:
            d=max(np.linalg.norm(np.array(x[k]['F'][z][:3])-y[k]['F'][z][:3]) for z in x[k]['F'] if z in y[k]['F']); h=max(np.linalg.norm(np.array(x[k][s][2])-y[k][s][2]) for s in 'RL')
            if (d>1.3 or h>2.2) and (seen(A[a]['cam'],x[k]['F']['Head'][:3]) or seen(A[b]['cam'],y[k]['F']['Head'][:3])): out.setdefault(A[b]['shot'],[]).append((b,k,round(d,1),round(h,1)))
        else:
            q=x.get(k) or y.get(k); c=A[a if k in x else b]['cam']; c2=A[b if k in x else a]['cam']
            if seen(c,q['F']['Head'][:3]) and seen(c2,q['F']['Head'][:3]): out.setdefault(A[b]['shot'],[]).append((b,k,'gone' if k in x else 'new'))
for s,v in out.items(): print('jump shot',s,len(v),v[:5])
P
python3 /tmp/chk/arm.py .72 /tmp/f17/chg.json | grep -oE "^clip [0-9]+|[A-Za-z0-9]+ [A-Za-z]+\|[A-Za-z0-9]+ [A-Za-z]+ (0\.[4-9][0-9]|1\.[0-9]+)@[0-9]+" | awk '/^clip/{c=$0;next}{print c": "$0}'
