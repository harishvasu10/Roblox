import sys,json,math,subprocess,struct,numpy as np,collections
sys.path.insert(0,'/tmp/rm')
import os
if not os.path.exists('town.bin'):
    import town as T
    S=T.scene(); tr=[]
    for k,(p,n,f) in S.items(): tr.append(p[f])
    t=np.concatenate(tr).astype('f4'); t=t[(t[:,:,1].max(1)>.9)&(np.abs(t[:,:,2]).min(1)<115)]
    open('town.bin','wb').write(struct.pack('i',len(t))+t.tobytes()); print('tris',len(t))
src=sys.argv[1] if len(sys.argv)>1 else 'full.json'; step=int(sys.argv[2]) if len(sys.argv)>2 else 3
o=[x for i,x in enumerate(json.load(open(src))) if x['place'][0]=='street' and i%step==0]; TT=len(sys.argv)>3; SC=collections.Counter()
B_='occ_%d.bin'%__import__('os').getpid(); fo=open(B_,'wb'); fo.write(struct.pack('i',len(o))); meta=[]
gx,gy=np.meshgrid((np.arange(12)+.5)/12-.5,(np.arange(21)+.5)/21-.5); 
def fr(x,p):
    c=x['cam']['cf']; M=np.array(c[3:12]).reshape(3,3); v=(np.array(p)-c[:3])@M; h=2*-v[2]*math.tan(math.radians(x['cam']['fov']/2)); return v[0]/h/(9/16),v[1]/h,-v[2]
for x in o:
    c=np.array(x['cam']['cf']); M=c[3:12].reshape(3,3); P=x['cam'].get('P'); d=np.linalg.norm(np.array(P)-c[:3]); th=2*math.tan(math.radians(x['cam']['fov']/2))
    g=np.stack([gx*th*9/16,gy*th,-np.ones_like(gx)],-1).reshape(-1,3)*d*.8
    rays=[v for v in g@M.T]; names=[]
    for n,a in x['act'].items():
        for b in('Head','Torso'):
            p=np.array(a['F'][b][:3]); u,v,z=fr(x,p)
            if abs(u)<.5 and abs(v)<.5 and z>0: names.append(n+'.'+b); rays.append((p-c[:3])*.97)
    r=x.get('rc')
    if r and 'face' in r:
        p=np.array(r['face'][:3]); u,v,z=fr(x,p)
        if abs(u)<.5 and z>0: names.append('RC'); rays.append((p-c[:3])*.95)
    fo.write(c[:3].astype('f4').tobytes()+struct.pack('i',len(rays))+np.array(rays,'f4').tobytes()); meta.append(names)
fo.close(); L=subprocess.run(['./occ','town.bin',B_],capture_output=True,text=True).stdout.splitlines()
G=collections.OrderedDict(); C=collections.OrderedDict()
KIND=('CAMWALL','CAMPOLE','EDGE','LOWFACE','RCHIGH','HIGH','RCLOW','POLE')
key=lambda x:(x['shot'] if x['tag'].isdigit() else x['tag'][:5])
for x,n,l in zip(o,meta,L):
    d=np.array(l.split(),float); g=d[:252]; frac=(g<.999).mean(); hid=[m for m,e in zip(n,d[252:]) if e<.999]
    if TT: SC[x['tag'].split('_')[0]]+=(frac>.04)*(1+frac*10)+3*len(hid)+sum(w.split(':')[0] in KIND for w in x['w'])
    if frac>.07 or hid: G.setdefault(key(x),[]).append((x['f'],round(frac*100),hid))
    r=x.get('rc')
    if r and 'B' in r:
        us=[]
        root=np.array(r['root']); bM=root[3:12].reshape(3,3)
        for px,py,pz in((4.7,5.4,0),(-4.7,5.4,0),(3,1,0),(-3,1,0),(3.2,4.6,4),(-3.2,4.6,4)): u,v,z=fr(x,root[:3]+bM@np.array([px,py*(1-r.get('fold',0)*.35),pz])); us.append(u)
        for s in [s for s in 'RL' if s in r]: us.append(fr(x,r[s]['at'])[0])
        cut=max(max(us)-.5,-.5-min(us))
        if TT and cut>-.01: SC[x['tag'].split('_')[0]]+=min(5,.4+cut*25)
        if cut>.005: C.setdefault(key(x),[]).append((x['f'],round(cut*100)))
os.remove(B_)
if TT:
    for k in {x['tag'].split('_')[0] for x in o}: print(k,round(SC[k],2))
    sys.exit()
print('BLOCKED (picture, % of picture, hidden)')
for k,v in G.items(): print(k,len(v),v[0][0],v[-1][0],'max %',max(e[1] for e in v),'hidden',dict(collections.Counter(h for e in v for h in e[2]).most_common(5)),[e[0] for e in v if e[1]>7][:1],[e[0] for e in v if e[1]>7][-1:])
print('MONSTER CUT AT SIDE')
for k,v in C.items(): print(k,len(v),v[0][0],v[-1][0],'max',max(e[1] for e in v))
