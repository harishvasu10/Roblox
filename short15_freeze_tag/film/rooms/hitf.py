import json,numpy as np,collections,rooms15 as R
o=json.load(open('/tmp/f15/full.json')); g=np.array([(x,y,z) for x in(-1,-.5,0,.5,1) for y in(-1,-.6,-.2,.2,.6,1) for z in(-1,-.3,.3,1)])*.5; H=collections.defaultdict(list)
for i,x in enumerate(o):
    if x['place'][0]!='freezer': continue
    q=x['place'][2] or {}; B={}
    if q.get('open')=='grandpa' and not q.get('nopeas'):
        for z in (9.35,14.65):
            for y in (.72,2.02,3.42): B[f'pea{z}_{y}']=((7.75,y-.1,z-.95),(9.95,y,z+.95))
    B['mini']=((-4.5,.1,28.75),(-1.9,3,31.2)); B['plinthW']=((6.33,0,-25),(11,.58,46)); B['plinthE']=((-11,0,-25),(-6.33,.58,46)); B['shW']=((10.12,2.5,-25),(11,8,8)) 
    D=R.fdoors(q,x['place'][1])
    for n,a in x['act'].items():
        for p,c in a['F'].items():
            c=np.array(c,float); s=np.array(dict(Torso=(2,2,1),Head=(1.2,1.2,1.2)).get(p,(1,2,1)))*a['z']; w=(g*s*.86)@c[3:].reshape(3,3).T+c[:3]
            for k,(l,h) in B.items():
                d=np.minimum(w-l,np.array(h)-w).min(1).max()
                if d>.04: H[(n,p,k)].append((i,d))
            for j,(nm,X,Z,A,sd) in enumerate(D):
                if abs(Z-c[2])>4: continue
                t=np.radians(A); L=2.36 if nm=='fdoor24' else 1.66; u=np.array([np.sin(t),0,np.cos(t)]); v=w-[X,0,Z]; al=v@u; off=v@np.array([np.cos(t),0,-np.sin(t)]); m=(al>0)&(al<L)
                if m.any() and off[m].min()<-.15 and off[m].max()>.15: H[(n,p,'door%.1f'%Z)].append((i,min(-off[m].min(),off[m].max())))
for k,v in H.items(): print(*k,v[0][0],v[-1][0],len(v),round(max(d for _,d in v),2))
