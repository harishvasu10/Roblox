# after liftfix.py: clip 118: Dad's jump is lower and the camera looks a little higher, so that his head stays under the 25 % line
import json,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; A={q['f']:q for q in Q}; V=lambda x:np.array(x,float); un=lambda v:v/np.linalg.norm(v)
def yy(c,p):
    m=V(c['cf']);M=m[3:].reshape(3,3);l=(p-m[:3])@M;return 50-50*l[1]/(-l[2]*np.tan(np.radians(c['fov']/2)))
F=range(4394,4422); y0={f:A[f]['act']['Dad']['F']['Torso'][1] for f in F}; new=np.interp(F,[4394,4409,4412,4414,4416,4418,4420,4421],[y0[4394],y0[4409],26.6,25.0,21.6,16.4,10.8,y0[4421]])
for f,n in zip(F,new):
    if f<4410: continue
    a=A[f]['act']['Dad']; d=n-y0[f]
    if f==4421: d=0
    for z in a['F'].values(): z[1]=round(z[1]+d,3)
    for h in 'RL':
        for j in range(3): a[h][j][1]=round(a[h][j][1]+d,3)
def look(d): z=-un(d); x=un(np.cross([0,1,0],z)); return np.stack([x,np.cross(z,x),z],1)
hd=lambda f:V(A[f]['act']['Dad']['F']['Head'][:3])+[0,.9*(A[f]['act']['Dad'].get('z') or 1),0]
up=np.zeros(28)
for i,f in enumerate(F):
    c=A[f]['cam']; m=V(c['cf']); fw=-m[3:].reshape(3,3)[:,2]
    for u in np.arange(0,14,.25):
        t=np.radians(u); r=un(np.cross(fw,[0,1,0])); w=fw*np.cos(t)+np.cross(r,fw)*np.sin(t); c2=dict(c,cf=list(m[:3])+list(look(w).reshape(-1)))
        if yy(c2,hd(f))>=27.5: break
    up[i]=u
s=np.array([max(up[j]*np.clip(1-abs(i-j)/9,0,1)**1 for j in range(28)) for i in range(28)]); s=np.convolve(np.pad(s,3,'edge'),np.ones(5)/5,'same')[3:-3]; s=np.maximum(s,0)
for i,f in enumerate(F):
    c=A[f]['cam']; m=V(c['cf']); fw=-m[3:].reshape(3,3)[:,2]; t=np.radians(s[i]); r=un(np.cross(fw,[0,1,0])); w=fw*np.cos(t)+np.cross(r,fw)*np.sin(t)
    if s[i]>.05: c['cf'][3:]=[round(float(x),4) for x in look(w).reshape(-1)]; c['P']=[round(float(x),3) for x in m[:3]+w*np.linalg.norm(V(c['P'])-m[:3])]
    if i%3==0 or i>15: print(f,'up',round(s[i],1),'Dad',round(yy(c,hd(f))),'Hero',round(yy(c,V(A[f]['act']['Hero']['F']['Head'][:3]))))
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n')
