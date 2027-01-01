# last step of chkg.sh: camera tilts down a little so that the main face stays above the captions (face under 58.5 %); soft over 14 pictures
import json,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; V=lambda x:np.array(x,float); un=lambda v:v/np.linalg.norm(v)
J=[('Hero',45,139,58.5),('Hero',1407,1453,58.5)] # person, first, end, wanted %
def yy(c,p): m=V(c['cf']);M=m[3:].reshape(3,3);l=(p-m[:3])@M;return 50-50*l[1]/(-l[2]*np.tan(np.radians(c['fov']/2)))
def tilt(m,u):
    fw=-m[3:].reshape(3,3)[:,2]; t=np.radians(-u); r=un(np.cross(fw,[0,1,0])); w=fw*np.cos(t)+np.cross(r,fw)*np.sin(t); z=-w; x=un(np.cross([0,1,0],z)); return w,np.stack([x,np.cross(z,x),z],1).reshape(-1)
ix={q['f']:i for i,q in enumerate(Q)}
# clips 16-18: the arc round the mayor stays over the street (|x| < 25), not through lamp and flower basket
for f in range(594,650):
    c=Q[ix[f]]['cam']
    if c['cf'][0]<-12:
        m=V(c['cf']); x=-12-13*np.tanh((-m[0]-12)/13); m[0]=x; w=un(V(c['P'])-m[:3]); z=-w; xx=un(np.cross([0,1,0],z)); c['cf']=[round(float(v),4) for v in list(m[:3])+list(np.stack([xx,np.cross(z,xx),z],1).reshape(-1))]; c['C']=[round(float(v),3) for v in m[:3]]
for a,s,e,y in J:
    n=np.zeros(4801)
    for f in range(s,e):
        q=Q[ix[f]]; m=V(q['cam']['cf']); h=V(q['act'][a]['F']['Head'][:3])
        if yy(q['cam'],h)>75: continue
        for u in np.arange(0,9,.2):
            if yy(dict(q['cam'],cf=list(m[:3])+list(tilt(m,u)[1])),h)<=y: break
        n[f]=u
    k=14; g=np.array([max(n[j]*(1-abs(i-j)/k) for j in range(max(0,i-k),min(4801,i+k+1))) for i in range(4801)]); g=np.convolve(np.pad(g,4,'edge'),np.ones(9)/9,'valid')
    for f in np.nonzero(g>.03)[0]:
        q=Q[ix[f]]; m=V(q['cam']['cf']); w,R=tilt(m,g[f]); d=np.linalg.norm(V(q['cam']['P'])-m[:3]); q['cam']['cf']=[round(float(v),4) for v in list(m[:3])+list(R)]; q['cam']['P']=[round(float(v),3) for v in m[:3]+w*d]
    print(a,s,e,'most',round(g.max(),1),'pictures',int(np.nonzero(g>.03)[0].min()),int(np.nonzero(g>.03)[0].max()))
# old line that the glide kept: out, as soon as the rod has its own line
for q in Q:
    if 1550<=q['f']<1710 or 2950<=q['f']<3005: q['rope'].pop('ln',None) if 'rdl' in q['rope'] else None
open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n')
