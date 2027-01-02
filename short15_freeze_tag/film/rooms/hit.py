import json,numpy as np,collections
B=dict(bakery=dict(table=(-11.7,-8.55,2.75,2.97,4,12),leg=(-9.1,-8.7,0,2.7,4.3,11.7),shelf=(10.5,12,0,9,5.9,14.5),wall=(12,12.6,0,14,3.7,17),wall2=(12,12.6,0,14,-12,-3.4),back=(4.5,12,0,14,17,17.6),sack=(8.1,9.9,0,2,14.4,16),sack2=(-11.6,-9.9,0,1.9,.8,2.4),floor=(-12,12,-1,-.03,-12,17)),living=dict(sofaseat=(-5,5.6,.42,1.85,.95,4.3),sofaback=(-5,5.6,.42,4.2,4.75,5.4),armL=(5.7,6.75,.42,2.95,1,5.35),armR=(-6.15,-5.05,.42,2.95,1,5.35),table=(6.75,8.75,2.52,2.68,.5,2.3),lampfoot=(-7.6,-7.4,0,5,4.1,4.3),sideboard=(2.2,10.6,.5,3.4,5.8,7.25),shelf=(11.5,12.8,0,9.4,-3.2,3.2),floor=(-13,13,-1,-.03,-14,7.5),wallN=(-13,13,0,13,7.5,9)),
 kitchen=dict(table=(-3.35,2.25,2.12,2.73,-2.3,.24),legs1=(-3,-2.7,0,2.3,-2,0),legs2=(1.9,2.2,0,2.3,-2,0),chair=(-1.4,.6,1.74,1.92,.9,2.6),back=(-1.4,.6,2.7,4.45,2.66,2.8),counter=(-5.2,9,.35,3.3,7.05,9),floor=(-9,9,-1,-.03,-12,9)),
 barber=dict(seat=(-1.1,1.1,1.55,2.0,3.4,5.5),back=(-.8,.8,2,3.95,5.8,6.1),head=(-.55,.55,4.65,5.35,5.66,6),armA=(1.35,1.65,2.65,2.85,3.55,5.65),armB=(-1.65,-1.35,2.65,2.85,3.55,5.65),foot=(-.9,.9,.34,.45,2.35,2.95),base=(-.3,.3,0,1.5,4.2,4.8),shelf=(-9,8.4,3.1,3.7,9.7,11),chair2=(4.9,7,1.6,4.5,5.6,8),floor=(-10,9,-1,-.03,-12,11)),
 diner=dict(table=(-1.45,1.45,2.72,2.96,-1.15,1.15),leg=(-.17,.17,0,2.7,-.17,.17),s1=(2.7,4.1,1.62,1.9,-.3,1.1),s2=(-4.1,-2.7,1.62,1.9,-.3,1.1),s3=(-.55,.55,1.3,1.6,2.85,3.95),stool=(1.3,2.5,0,2.5,4.4,5.6),counter=(-11,4.2,0,3.5,6,7.7),floor=(-12,12,-1,-.03,-12,9)),
 alley=dict(bin=(-1.55,1.55,.4,3.45,-.75,1.2),cr=(-7.5,-5.7,0,3.4,4.5,6.3),cr2=(6.4,8.4,0,3.4,4.4,6.4),sack=(4.2,6.3,0,1.5,4,6.3),floor=(-22,22,-1,-.03,-26,7)),
 windows=dict(sill=(-20,20,0,2.35,1.12,1.32),p1=(-3.18,-2.32,0,14,1.12,1.32),p2=(2.32,3.18,0,14,1.12,1.32),box=(-7.5,7.5,1.4,2.2,.3,.86)),field=dict(floor=(-90,90,-1,-.03,-60,90)))
o=json.load(open('/tmp/f15/full.json')); a=next(iter(o[1500]['act'].values())); print({k:np.shape(v) for k,v in a['F'].items()},a['z'],{k:v for k,v in a.items() if k!='F'}.keys())
import pickle
S=dict(Torso=(2,2,1),Head=(1.2,1.2,1.2))
R=collections.defaultdict(list)
g=np.array([(x,y,z) for x in(-1,-.5,0,.5,1) for y in(-1,-.6,-.2,.2,.6,1) for z in(-1,-.3,.3,1)])*.5
for i,x in enumerate(o):
    r=x['place'][0]
    if r not in B: continue
    for n,a in x['act'].items():
        for p,c in a['F'].items():
            if len(c)<12: continue
            c=np.array(c,float); M=c[3:12].reshape(3,3); s=np.array(S.get(p,(1,2,1) if 'Arm' in p or 'Leg' in p else (1,1,1)))*a['z']; q=(g*s*.86)@M.T+c[:3]
            for k,b in B[r].items():
                d=np.minimum(q-np.array(b[::2]),np.array(b[1::2])-q).min(1).max()
                if d>.09: R[(r,n,p,k)].append((i,d))

out=[]
for k,v in R.items():
    st=0
    for j in range(1,len(v)+1):
        if j==len(v) or v[j][0]-v[j-1][0]>3: seg=v[st:j]; out.append((k,o[seg[0][0]]['tag'],o[seg[-1][0]]['tag'],len(seg),max(e for _,e in seg))); st=j
for t in sorted(out,key=lambda t:int(t[1].split('_')[-1].replace('hook','9')) if t[1][-1].isdigit() else 0): print(*t[0],t[1],t[2],t[3],round(t[4],2))
