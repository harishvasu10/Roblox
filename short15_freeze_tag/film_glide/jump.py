"""jumps in the finished data: camera, people, him, things that come or go in view"""
import json,sys,math,numpy as np
d=[x for x in json.load(open(sys.argv[1])) if x['tag'].isdigit()]
def iv(x,p,r):
    c=x['cam']['cf'];M=np.array(c[3:]).reshape(3,3);v=(np.array(p)-c[:3])@M
    if v[2]>-.5: return False
    h=-v[2]*math.tan(math.radians(x['cam']['fov']/2)); return abs(v[0])<h*9/16+r and abs(v[1])<h+r
last={}
def say(i,t):
    k=t.split('|')[0]
    if i-last.get(k,-99)>3: print(i,d[i]['shot'],t.replace('|',' '))
    last[k]=i
TC={3633,3700,4142}
for i in range(1,len(d)):
    a,b=d[i-1],d[i]
    if a['place'][:2]!=b['place'][:2] or i in TC: continue
    A,B=np.array(a['cam']['cf']),np.array(b['cam']['cf']); v=np.linalg.norm(A[:3]-B[:3]); z=[c.reshape(4,3)[1:].reshape(3,3)[:,2] for c in(A,B)]; an=math.degrees(math.acos(min(1,z[0]@z[1])))
    if v>2.3 or an>4.5: say(i,f'cam|{v:.1f} {an:.1f}')
    if abs(math.log(math.tan(math.radians(a['cam']['fov']/2))/math.tan(math.radians(b['cam']['fov']/2))))>.09: say(i,'zoom|')
    for n in set(a['act'])|set(b['act']):
        p=n in a['act'] and a['act'][n]['F']['Torso'][:3]; q=n in b['act'] and b['act'][n]['F']['Torso'][:3]
        if p and q:
            m=math.dist(p,q)
            if m>1.1 and (iv(a,p,1.8) or iv(b,q,1.8)): say(i,f'{n} moves|{m:.1f}')
            if (iv(a,p,1.5) and iv(b,q,1.5)) and ('ice' in (a['act'][n].get('o') or {}))!=('ice' in (b['act'][n].get('o') or {})): say(i,f'{n} ice switch|')
        elif iv(a if p else b,p or q,1.5): say(i,f'{n} {"gone" if p else "NEW"}|')
    p=a.get('rc') and a['rc']['root'][:3]; q=b.get('rc') and b['rc']['root'][:3]
    if p and q:
        if math.dist(p,q)>.8: say(i,f'RC moves|{math.dist(p,q):.1f}')
        for h in 'LR':
            u,w=a['rc'].get(h),b['rc'].get(h)
            if u and w and u.get('at') and w.get('at') and math.dist(u['at'],w['at'])>2: say(i,f'RC hand {h}|{math.dist(u["at"],w["at"]):.1f}')
    elif (p or q) and iv(a if p else b,[(p or q)[0],5,(p or q)[2]],4): say(i,f'RC {"gone" if p else "NEW"}|')
    for n in set(a['prop'])|set(b['prop']):
        g=lambda x:x['prop'].get(n) and isinstance(x['prop'][n][0],list) and x['prop'][n][0][:3]
        p,q=g(a),g(b)
        if p and q:
            if math.dist(p,q)>1.5 and iv(b,q,1): say(i,f'{n} moves|{math.dist(p,q):.1f}')
        elif (p or q) and iv(a if p else b,p or q,1): say(i,f'{n} {"gone" if p else "NEW"}|')
    if set(a.get('stream') or {})!=set(b.get('stream') or {}): say(i,'stream|')
