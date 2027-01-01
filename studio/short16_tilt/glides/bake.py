# bake.py: glides over every joint inside one place -> new/TiltGlide.luau.txt
import numpy as np,sys
exec(open('/tmp/gl/bridge.py').read().split("if __name__=='__main__'")[0])
Q={}
for l in open('/tmp/gl/all.txt'):
    p=l.split()
    if p[0]=='Q': a=np.array(eval(p[2]));Q[int(p[1])]=(a,np.array(eval(p[3]))-a)
CFG=eval(open('/tmp/gl/cfg.py').read()) # joint (first clip of the second shot): dict(pre,post,arc,skip,turn)
def yp(d): d=d/np.linalg.norm(d); return np.degrees(np.arctan2(d[0],d[2])),np.degrees(np.arcsin(d[1]))
road=lambda i: key(i) in('street','air')
def nat(i,f): # own camera of shot i at picture f, runs on slowly after its end
    a,b=sh[i-1][0],sh[i-1][1]; src=lambda g:(K[g][0],K[g][1]) if road(i) else Q[g]
    g=min(max(f,a),b-1); c,d=src(g); y,p=yp(d); v=np.array([*c,y,p,K[g][2],K[g][3]])
    if f!=g:
        g2=a+3 if f<a else b-4; c2,d2=src(g2); y2,p2=yp(d2); v2=np.array([*c2,y2,p2,K[g2][2],K[g2][3]]); w=v-v2; w[3]=(w[3]+180)%360-180
        n=abs(f-g); sp=w/3; m=np.linalg.norm(sp[:3]); sp*=min(1,.5/max(m,1e-6)); v=v+sp*(n if n<8 else 8+ (n-8)*.4)
    return v
OUT={}
XW={}
for l in open('/tmp/gl/all.txt'):
    p=l.split()
    if p[0]=='X': XW.setdefault(int(p[1]),{})[p[2]]=(np.array(eval(p[3])),np.array(eval(p[4])))
def people(f,rd): # name -> points head, middle, feet; road or world coordinates
    M=frame(f) if rd else np.eye(3); o={}
    for k,(q,w) in XW.get(f,{}).items(): u=q-w; o[k]=[M@(q+u*.95),M@q,M@(q-u*.95)]
    return o
def box(x,y,z,l): return [np.array([x,y+h,z+d]) for h in (-2,2) for d in np.linspace(-l,l,5)]
EXT={1901:{'truck':box(-7,4,145,10)},2036:{'t%d'%i:box(7.2,4,272+i*19.5-8,10) for i in range(3)},2648:{'c%d'%i:box(-9+i*3.4,2,60-i*14,1) for i in range(1,6)}}
def frame(f): # world -> road rotation (tilt about x)
    a=K[f][1]; b=Q[f][1]; t=np.arctan2(a[1],a[2])-np.arctan2(b[1],b[2]); c,s=np.cos(t),np.sin(t)
    return np.array([[1,0,0],[0,c,s],[0,-s,c]])
def inpic(v,pts,m=1.06): # is any part of the person in the picture
    y,p=np.radians(v[3]),np.radians(v[4]); F=np.array([np.sin(y)*np.cos(p),np.sin(p),np.cos(y)*np.cos(p)]); R=np.cross(F,[0,1,0]); R/=np.linalg.norm(R); U=np.cross(R,F); ty=np.tan(np.radians(v[5])/2)
    for q in pts:
        d=q-v[:3]; z=d@F
        if z<=.3: continue
        r=1.4/(z*ty)
        if r<.008: continue
        if abs(d@R/z/ty)*16/9<m+r*16/9 and abs(d@U/z/ty)<m+r: return True
    return False
def pops(i,f,v,v0): # people who jump at picture f and are seen by camera v
    rd=road(i); A,Bp=people(f-1,rd),people(f,rd); A.update(EXT.get(f-1,{})); n=[]
    for k in set(A)|set(Bp):
        if k in A and k in Bp and max(np.linalg.norm(x-y) for x,y in zip(A[k],Bp[k]))<1.3: continue
        if (k in A and inpic(v0,A[k])) or (k in Bp and inpic(v,Bp[k])): n.append(k)
    return n
for i,f,d,ang,_,_ in J:
    c=sh[i][2]; o=CFG.get(c,{})
    if o.get('skip'): continue
    NEW={}
    la=sh[i-1][1]-sh[i-1][0]; lb=sh[i][1]-sh[i][0]; W=np.clip(24+.22*min(d,150)+.12*ang,26,62)
    pre=int(o.get('pre',min(.48*la,W/2))); post=int(o.get('post',min(.55*lb,W-pre))); arc=o.get('arc',min(14,.10*d))
    a0,b0=OUT.get(f,nat(i,f)),nat(i+1,f); DR=(b0[3]-a0[3]+180)%360-180 # one turning direction for the whole glide
    def path(g):
        s=float(smooth((g-(f-pre))/(pre+post))); A,Bv=OUT.get(g,nat(i,g)),nat(i+1,g); dy=DR+((Bv[3]-A[3]-DR+180)%360-180)
        if o.get('turn'): dy+=360*o['turn']
        v=A+(Bv-A)*s; v[3]=A[3]+dy*s
        if road(i): v[1]+=arc*np.sin(np.pi*s)**2
        for px,key_ in ((0,'dx'),(1,'dy'),(2,'dz')): v[px]+=o.get(key_,0)*np.sin(np.pi*s)**2
        if not road(i): v[0]=np.clip(v[0],-12,12); v[1]=np.clip(v[1],.8,15.2)
        return v
    by,bp=o.get('look',(None,None)); vj=path(f); v0=path(f-1); p0=pops(i,f,vj,v0)
    if by is None:
        by=bp=0
        if p0 and not o.get('nobump'):
            best=None
            for r in range(3,61,3):
                for a in range(0,360,15):
                    ey,ep=r*np.cos(np.radians(a)),r*np.sin(np.radians(a)); e_=np.array([0,0,0,ey,ep,0,0]); w=vj+e_
                    if not -65<w[4]<60: continue
                    if not pops(i,f,w,v0+e_):
                        cost=r*(1.0 if not (road(i) and w[4]>25) else 1.6)
                        if best is None or cost<best[0]: best=(cost,ey,ep)
                if best and best[0]<=r: break
            if best: by,bp=best[1:]
    if np.hypot(by,bp)>18 and 'pre' not in o: x_=int(np.hypot(by,bp)/5); pre=int(min(pre+x_,.6*la)); post=int(min(post+x_,.62*lb))
    e_=np.array([0,0,0,by,bp,0,0]); rest=pops(i,f,vj+e_,v0+e_); print('clip',c,'dist %.0f'%d,'win',pre,post,'pops',p0,'look %.0f %.0f'%(by,bp),'STILL '+str(rest) if rest else '')
    for g in range(f-pre,f+post+1):
        v=path(g); w=float(smooth(1-max(0,(f-1-g)/max(pre-1,1),(g-f)/max(post,1)))); v[3]+=by*w; v[4]+=bp*w
        NEW[g]=v
    OUT.update(NEW); continue
    for g in range(0):
        s=smooth((g-(f-pre))/(pre+post)); s=float(.75*s+.25*np.clip((g-(f-pre))/(pre+post),0,1)) if o.get('lin') else float(s)
        A,Bv=nat(i,g),nat(i+1,g)
        if g in OUT: # two glides meet: start from the first one
            A=OUT[g]
        dy=(Bv[3]-A[3]+180)%360-180
        if o.get('turn'): dy=dy+360*o['turn']
        if abs(dy)>179: pass
        v=A+(Bv-A)*s; v[3]=A[3]+dy*s; v[1]+=arc*np.sin(np.pi*s)**2 if road(i) else 0
        for px,key_ in ((0,'dx'),(2,'dz')): v[px]+=o.get(key_,0)*np.sin(np.pi*s)**2
        if not road(i): v[0]=np.clip(v[0],-12,12); v[1]=np.clip(v[1],.8,15.2)
        OUT[g]=v
# 42: quick look straight at the picture on the wall, then back to the normal place
JA,JB=next(i for i,f,*_ in J if f==1416),0
def lerp(a,b,s): return a+(b-a)*s
PIC=np.array([-8,10.6,20.9,0,0,58,0.]); g0,g1,g2,g3=1410,1423,1431,1446
for g in range(g0,g3+1):
    a=nat(JA,min(g,1415)) if g<1420 else nat(JA,1415); b=nat(JA+1,max(g,1416)); p=PIC+np.array([0,0,.02*(g-g1),0,0,0,0])
    a=a.copy(); b=b.copy(); a[3]=(a[3]+180)%360-180; b[3]=(b[3]+180)%360-180
    OUT[g]=lerp(a,p,float(smooth((g-g0)/(g1-g0)))) if g<=g1 else p if g<=g2 else lerp(p,b,float(smooth((g-g2)/(g3-g2))))
for g in [g for g in OUT if 1398<=g<1452 and not g0<=g<=g3]: del OUT[g]
# 91 + 92: the camera stands still while the lamp post comes off
i92=next(i for i,f,*_ in J if f==3205); v=nat(i92+1,3231)
for g in range(3157,3233): OUT[g]=v.copy()
np.save('/tmp/gl/out.npy',OUT,allow_pickle=True)
import re
OLD={int(m[1]):l for l in open('/tmp/pv/new_before_hp2/TiltGlide.luau.txt') for m in [re.match(r'\[(\d+)\]=',l)] if m}
fs_=[s_[0] for s_ in sh]+[1e9]
L=['-- (*16*) camera pictures of the glides (one place = one camera, owner 31 Dec 2026). {place x y z, yaw, pitch, lens, roll}; road = in road coordinates','return {']
sho=lambda f: next(k for k,x in enumerate(sh,1) if x[0]<=f<x[1])
for g in sorted(set(OUT)|set(OLD)):
    if not (1743<=g<3567 or 1398<=g<1452 or 4128<=g<4198 or 4273<=g<4367):
        if g in OLD: L.append(OLD[g].rstrip('\n'))
        continue
    if g not in OUT: continue
    v=OUT[g]; L.append('[%d]={%s,%s},'%(g,','.join('%.3f'%x for x in v),'true' if road(sho(g)) else 'false'))
L.append('}'); open('/tmp/pv/new/TiltGlide.luau.txt','w').write('\n'.join(L)); print(len(OUT),'pictures')
