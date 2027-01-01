# (*17*) The flying American main street. Unit H = hero height. x right, y up, deck y=0, back rail z=0, bow at +z (viewer looks along +z).
import numpy as np,sys
from math import sin,cos,pi
R=np.random.default_rng(17); P={}   # part -> material -> lists
CUR=['hull']
C=dict(green=(44,84,58),dgreen=(34,66,48),cream=(236,222,186),iron=(62,64,68),wood=(150,98,62),dwood=(112,68,42),deck=(200,158,118),stone=(176,174,168),grass=(104,150,66),white=(240,238,230),sage=(150,166,130),shing=(92,92,98),shingb=(142,112,88),trim=(244,238,222),glass=(255,214,140),black=(38,38,42),red=(196,52,44),blue=(52,84,150),sail=(240,228,200),rope=(196,160,104),bread=(206,146,76),brown=(96,62,42),leaf=(74,124,52),brick=(156,86,66),gold=(214,164,62),tan=(210,186,146),grey=(146,140,132),orange=(226,120,48),yellow=(236,190,72),teal=(60,132,140),glassd=(70,92,104),door=(132,78,46))
# five colour sets: 11 house colours (barber, bakery, bakery2, church, 8 homes), shutters/doors, roofs, hull, hull band
PALS={
1:dict(n='Soft pastel',H=[(248,226,150),(246,186,160),(166,214,190),(250,246,236),(154,200,226),(250,214,128),(244,170,146),(178,216,170),(252,232,190),(140,190,214),(246,196,120),(196,222,176)],S=[(92,150,160),(214,110,86),(240,240,232),(110,150,96)],R=[(120,122,132),(176,120,96),(136,150,150)],hull=(70,142,138),band=(250,240,214)),
2:dict(n='Bold storybook',H=[(226,176,58),(190,58,44),(58,104,160),(250,246,236),(56,122,84),(224,108,48),(244,232,204),(200,66,50),(66,128,176),(236,186,72),(74,140,96),(214,120,56)],S=[(40,70,110),(250,240,214),(44,92,60),(150,44,36)],R=[(82,84,94),(134,80,58),(70,92,108)],hull=(156,44,38),band=(246,232,200)),
3:dict(n='Warm autumn',H=[(222,170,84),(186,96,62),(136,142,84),(248,240,222),(206,132,78),(240,218,166),(160,82,58),(172,166,106),(232,190,110),(120,128,78),(214,150,96),(244,226,190)],S=[(92,58,40),(70,92,64),(246,232,200),(150,62,42)],R=[(108,82,66),(140,92,66),(88,78,74)],hull=(62,92,60),band=(240,222,180)),
4:dict(n='Blue seaside',H=[(250,248,240),(120,172,206),(46,84,132),(252,250,244),(168,204,220),(246,218,140),(78,130,172),(238,236,226),(130,184,186),(60,100,146),(248,228,170),(190,212,214)],S=[(40,70,112),(250,250,246),(214,84,66),(60,120,130)],R=[(98,108,122),(150,140,128),(76,88,104)],hull=(36,70,118),band=(250,246,234)),
5:dict(n='Rainbow street',H=[(250,206,70),(232,92,70),(64,170,164),(252,248,240),(82,146,214),(250,150,60),(120,190,92),(238,110,88),(72,178,190),(252,216,96),(96,160,224),(146,200,100)],S=[(36,92,120),(255,248,230),(200,60,50),(40,110,80)],R=[(96,100,116),(168,96,70),(70,116,126)],hull=(44,120,78),band=(252,236,190))}
import os
PAL=PALS[int(os.environ.get('PAL','1'))]
for i_,c_ in enumerate(PAL['H']): C['h%d'%i_]=c_
for i_,c_ in enumerate(PAL['S']): C['s%d'%i_]=c_
for i_,c_ in enumerate(PAL['R']): C['r%d'%i_]=c_
C['hull']=PAL['hull']; C['band']=PAL['band']; C['hulld']=tuple(int(x*.8) for x in PAL['hull'])
def add(mat,col,p,n,uv,t,em=0):
    k=P.setdefault(CUR[0],{}).setdefault((mat,em),[[],[],[],[],[],0]); p=np.asarray(p,float)
    k[0].append(p); k[1].append(np.asarray(n,float)); k[2].append(np.asarray(uv,float)); k[3].append(np.tile(np.array(C[col] if isinstance(col,str) else col)/255.,(len(p),1))); k[4].append(np.asarray(t,int).reshape(-1,3)+k[5]); k[5]+=len(p)
def T(x=0,y=0,z=0,ry=0,rx=0,rz=0):
    def r(a,i,j): m=np.eye(4); c,s=cos(np.radians(a)),sin(np.radians(a)); m[i,i]=c;m[i,j]=-s;m[j,i]=s;m[j,j]=c; return m
    m=np.eye(4); m[:3,3]=(x,y,z); return m@r(ry,2,0)@r(rx,1,2)@r(rz,0,1)
I=np.eye(4)
def poly(mat,col,pts,m=I,uv=.25,em=0,rot=False):   # flat polygon, both windings decided by order (counter clockwise seen from outside)
    q=np.array(pts,float); n=np.cross(q[1]-q[0],q[2]-q[0]); n/=np.linalg.norm(n)+1e-12; a=np.argmax(np.abs(n)); u,v={0:(2,1),1:(0,2),2:(0,1)}[a]
    U=q[:,[v,u]] if rot else q[:,[u,v]]; add(mat,col,q@m[:3,:3].T+m[:3,3],np.tile(m[:3,:3]@n,(len(q),1)),U*uv,[(0,i,i+1) for i in range(1,len(q)-1)],em)
def box(mat,col,x,y,z,w,h,d,m=I,uv=.25,em=0,rot=False,skip=''):
    a,b,c=w/2,h/2,d/2; V=lambda *s:(x+s[0]*a,y+s[1]*b,z+s[2]*c)
    F=dict(r=[(1,-1,-1),(1,1,-1),(1,1,1),(1,-1,1)],l=[(-1,-1,1),(-1,1,1),(-1,1,-1),(-1,-1,-1)],t=[(-1,1,-1),(-1,1,1),(1,1,1),(1,1,-1)],b=[(-1,-1,1),(-1,-1,-1),(1,-1,-1),(1,-1,1)],f=[(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)],k=[(1,-1,-1),(-1,-1,-1),(-1,1,-1),(1,1,-1)])
    for k,f in F.items():
        if k not in skip: poly(mat,col,[V(*s) for s in f],m,uv,em,rot)
def tube(mat,col,pts,r,seg=8,m=I,r2=None):
    p=np.array(pts,float)@m[:3,:3].T+m[:3,3]; n=len(p); rr=np.linspace(r,r if r2 is None else r2,n); Q=[];N=[];U=[];t=[]; L=0
    ax=np.gradient(p,axis=0); ax/=np.linalg.norm(ax,axis=1,keepdims=True)+1e-12; mm=np.abs(ax).max(0); ref=np.eye(3)[int(np.argmin(mm))]
    for i in range(n):
        u=np.cross(ax[i],ref); u/=np.linalg.norm(u); v=np.cross(ax[i],u); L+=np.linalg.norm(p[i]-p[i-1]) if i else 0
        for j in range(seg+1): a=2*pi*j/seg; d=u*cos(a)+v*sin(a); Q.append(p[i]+d*rr[i]);N.append(d);U.append((j/seg*max(1,round(rr[i]*4)),L*.25))
    for i in range(n-1):
        for j in range(seg): a=i*(seg+1)+j; b=a+seg+1; t+=[(a,a+1,b),(a+1,b+1,b)]
    for e,s in((0,-1),(n-1,1)):
        k=len(Q); Q.append(p[e]); N.append(ax[e]*s); U.append((0,0))
        for j in range(seg+1): a=2*pi*j/seg; Q.append(Q[e*(seg+1)+j]); N.append(ax[e]*s); U.append((.1*cos(a),.1*sin(a)))
        t+=[(k,k+1+j,k+2+j) if s<0 else (k,k+2+j,k+1+j) for j in range(seg)]
    t=np.array(t); QA=np.array(Q); NA=np.array(N); f=np.cross(QA[t[:,1]]-QA[t[:,0]],QA[t[:,2]]-QA[t[:,0]]); bad=(f*NA[t[:,0]]).sum(1)<0; t[bad]=t[bad][:,::-1]; add(mat,col,QA,NA,U,t)
def ball(mat,col,x,y,z,r,m=I,sy=1.,seg=10,em=0):
    th=np.linspace(0,pi,seg//2+2); ph=np.linspace(0,2*pi,seg+1); q=np.array([(sin(a)*cos(b),cos(a)*sy,sin(a)*sin(b)) for a in th for b in ph]); t=[]; w=seg+1
    for i in range(len(th)-1):
        for j in range(seg): a=i*w+j; t+=[(a,a+1,a+w),(a+1,a+w+1,a+w)]
    p=q*r+(x,y,z); add(mat,col,p@m[:3,:3].T+m[:3,3],q@m[:3,:3].T,q[:,:2]*r*.6,t,em)
def bush(x,y,z,r,m=I,c='leaf'):
    for k in range(6): ball('grass',c if k%2 else (92,146,62),x+R.uniform(-.6,.6)*r,y+R.uniform(.0,.5)*r,z+R.uniform(-.6,.6)*r,r*R.uniform(.45,.65),m,.9,8)
# ---------------------------------------------------------------- hull
W0,L=17.,90
def hw(z): # half width of the deck
    if z<9: return 8.+(W0-8.)*sin(pi/2*max(z,0)/9)**.75
    if z>60: return max(.25,W0*(1-((z-60)/(L-60))**2.1))
    return W0
SW,WK=5.4,8.2
ZS=np.concatenate([np.linspace(0,9,13)**1.0,np.linspace(12,58,12),np.linspace(60,L,16)])
def ring(z,s): # cross section, s 0 top .. 1 keel ; right side
    w=hw(z); dep=12.*(1-.55*max(0,(z-56)/(L-56))**1.6)*(1-.18*max(0,1-z/8)); a=s*pi/2; return np.array([w*cos(a)**.62 if s<1 else 0,-dep*sin(a)**1.15,z+(-1.0*s*(1-s)*2 if z<9 else 0)])
def hull():
    CUR[0]='hull'
    for sd in(1,-1):
        for s0,s1,mat,col,k in((0,.16,'hullwood','band',2),(.16,1,'plate','hull',12)):
            S=np.linspace(s0,s1,k+1)
            for i in range(len(ZS)-1):
                for j in range(k):
                    q=[ring(ZS[i],S[j]),ring(ZS[i+1],S[j]),ring(ZS[i+1],S[j+1]),ring(ZS[i],S[j+1])]; q=[(v[0]*sd,v[1],v[2]) for v in q]
                    poly(mat,col,q if sd<0 else q[::-1],uv=.22) if False else quad(mat,col,q,(sd,-.2,0),ZS[i],ZS[i+1],S[j]*10,S[j+1]*10)
        for s,c,r in((0.165,'cream',.22),(.42,'iron',.16),(.68,'iron',.16)): tube('iron' if c=='iron' else 'paint',c,[tuple(ring(z,s)*(sd,1,1)) for z in ZS],r,6)
        for z in list(np.arange(3,85,6.)): tube('iron','iron',[tuple(ring(z,s)*(sd,1,1)) for s in np.linspace(.17,1,12)],.15,6); tube('paint','cream',[tuple(ring(z,s)*(sd,1,1)) for s in(0,.08,.165)],.19,6)
        for z in np.arange(1.5,85,1.5):
            for s in(.165,.42): v=ring(z,s)*(sd,1,1)*(1.012,1,1); ball('iron','cream' if s<.2 else 'iron',v[0]+sd*.12,v[1],v[2],.09,seg=6)
    # flat back
    for s0,s1,mat,col in((0,.16,'hullwood','band'),(.16,1,'plate','hull')):
        S=np.linspace(s0,s1,3 if s0==0 else 13)
        for j in range(len(S)-1): a,b=ring(0,S[j]),ring(0,S[j+1]); quad(mat,col,[(-a[0],a[1],a[2]),(a[0],a[1],a[2]),(b[0],b[1],b[2]),(-b[0],b[1],b[2])],(0,0,-1),0,a[0]*2,-a[1],-b[1])
    for x in(-3.6,0,3.6): S=[s for s in np.linspace(0,1,14) if ring(0,s)[0]>=abs(x)]; tube('paint','cream',[(x,ring(0,s)[1],ring(0,s)[2]-.05) for s in S],.24,6)
    a=ring(0,.165); tube('paint','cream',[(-a[0],a[1],a[2]),(a[0],a[1],a[2])],.24,6); a=ring(0,.5); tube('iron','iron',[(-a[0],a[1],a[2]),(a[0],a[1],a[2])],.18,6)
    # deck
    CUR[0]='deck'; Z=np.unique(np.concatenate([ZS,np.arange(13,61,4.)]))
    def strip(mat,col,f0,f1,y,z0,z1,uv=.42,rot=True):
        zz=[z for z in Z if z0<z<z1]; zz=[z0]+zz+[z1]
        for a,b in zip(zz,zz[1:]):
            q=[(f0(a),y,a),(f0(b),y,b),(f1(b),y,b),(f1(a),y,a)]
            if min(q[3][0]-q[0][0],q[2][0]-q[1][0])>.01: poly(mat,col,q,uv=uv,rot=rot)
    e=lambda z:hw(z)-.1
    strip('plank','deck',lambda z:-e(z),e,0,0,13.5); strip('plank','deck',lambda z:-SW,lambda z:SW,0,13.5,60); strip('plank','deck',lambda z:-e(z),e,0,60,L-.3)
    for s in(-1,1):
        f=lambda a:(lambda z:s*a)
        (strip('stone','stone',f(SW),f(WK),.12,13.5,60,.33,False) if s>0 else strip('stone','stone',f(WK),f(SW),.12,13.5,60,.33,False))
        box('stone','stone',s*SW,.03,36.75,.3,.3,46.5); box('stone','stone',s*(SW+WK)/2,.05,13.45,WK-SW,.24,.2)
        g=lambda z:s*(hw(z)-.1)
        (strip('grass','grass',f(WK),g,.10,13.5,60,.3) if s>0 else strip('grass','grass',g,f(WK),.10,13.5,60,.3))
        box('hullwood','dwood',s*(WK+W0)/2,.08,13.5,W0-WK,.3,.22)
    # rail
    CUR[0]='rail'
    side=[(hw(z),z) for z in np.linspace(0,L-1,70)]
    for s in(1,-1): tube('bark','dwood',[(s*x,.12,z) for x,z in side],.26,8)
    tube('bark','dwood',[(-hw(0)-.1,.12,0),(hw(0)+.1,.12,0)],.28,8)
    posts=[(-hw(0)*(1-2*k/6),0) for k in range(7)]; z=0
    pr=[(hw(z),z) for z in(2.,4.2,6.6)+tuple(np.arange(9.5,L-4,3.0))]
    def rope(a,b,y=.62,sag=.12): tube('cloth','rope',[(a[0]+(b[0]-a[0])*t,y-sag*4*t*(1-t),a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,8)],.055,6)
    for x,z in posts: post(x,z)
    for a,b in zip(posts,posts[1:]): rope(a,b); rope(a,b,.40,.10)
    for s in(1,-1):
        q=[(s*hw(0),0)]+[(s*x*.985,z) for x,z in pr]
        for a in q[1:]: post(*a)
        for a,b in zip(q,q[1:]): rope(a,b); rope(a,b,.40,.10)
def post(x,z): tube('bark','dwood',[(x,0,z),(x,.74,z)],.13,8); tube('cloth','rope',[(x,.58,z),(x,.67,z)],.155,8); tube('bark','wood',[(x,.74,z),(x,.80,z)],.155,8)
def quad(mat,col,q,out,u0,u1,v0,v1):
    q=np.array(q,float); n=np.cross(q[1]-q[0],q[2]-q[0]); 
    if np.linalg.norm(n)<1e-9: n=np.cross(q[2]-q[0],q[3]-q[0])
    n/=np.linalg.norm(n)+1e-12; t=[(0,1,2),(0,2,3)]
    if n@np.array(out,float)<0: n=-n; t=[(0,2,1),(0,3,2)]
    add(mat,col,q,np.tile(n,(4,1)),np.array([(u0,v0),(u1,v0),(u1,v1),(u0,v1)])*.22,t)

def lathe(mat,col,x,y,z,pr,m=I,seg=18):
    p=[];t=[]
    for a,b in pr:
        for j in range(seg+1): q=2*pi*j/seg; p.append((x+a*cos(q),y+b,z+a*sin(q)))
    p=np.array(p); w=seg+1; t=[f for i in range(len(pr)-1) for j in range(seg) for f in((i*w+j,i*w+j+1,(i+1)*w+j),(i*w+j+1,(i+1)*w+j+1,(i+1)*w+j))]
    f=np.cross(p[np.array(t)[:,1]]-p[np.array(t)[:,0]],p[np.array(t)[:,2]]-p[np.array(t)[:,0]]); n=np.zeros_like(p); [np.add.at(n,np.array(t)[:,i],f) for i in range(3)]; n=n.reshape(len(pr),w,3); n[:,0]=n[:,-1]=n[:,0]+n[:,-1]; n=n.reshape(-1,3); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    add(mat,col,p@m[:3,:3].T+m[:3,3],n@m[:3,:3].T,[(j/seg*4,i*.4) for i in range(len(pr)) for j in range(w)],t)
def sign(name,m,x,y,z,w,h,o=1):   # picture on a flat board, o=1 looks to +z, -1 to -z
    p=[(x-o*w/2,y-h/2,z),(x+o*w/2,y-h/2,z),(x+o*w/2,y+h/2,z),(x-o*w/2,y+h/2,z)]; add('sg_'+name,(255,255,255),np.array(p)@m[:3,:3].T+m[:3,3],np.tile(m[:3,:3]@(0,0,o),(4,1)),[(0,0),(1,0),(1,1),(0,1)],[(0,1,2),(0,2,3)])
def bench(m):
    for k in range(3): box('plank','wood',0,.5,-.2+k*.2,1.7,.06,.17,m,.6)
    for k in range(3): box('plank','wood',0,.68+k*.18,-.34-k*.03,1.7,.14,.06,m,.6)
    for s in(-1,1): box('iron','black',s*.72,.24,-.02,.07,.48,.5,m); box('iron','black',s*.72,.75,-.40,.07,.6,.05,m); box('iron','black',s*.72,.78,-.05,.07,.06,.6,m)
def watertower(x,z):
    for a in(-1,1):
        for b in(-1,1): tube('iron','hulld',[(x+a*1.5,.1,z+b*1.5),(x+a*1.1,8.6,z+b*1.1)],.13,8)
    for y in(3.,6.):
        k=1.5-.4*y/8.5
        for q in range(4): n=T(x,0,z,q*90); tube('iron','dgreen',[(-k,y,k),(k,y,k)],.07,6,n); tube('iron','dgreen',[(-k,y-2.7,k*1.05),(k,y,k)],.045,6,n); tube('iron','dgreen',[(k,y-2.7,k*1.05),(-k,y,k)],.045,6,n)
    lathe('hullwood','hull',x,8.6,z,[(.02,0),(1.95,0),(1.95,.16),(1.6,.16),(1.6,3.3),(1.8,3.3),(1.85,3.42),(.12,4.7),(.0,4.95)],seg=22)
    for y in(9.6,10.7,11.6): lathe('iron','iron',x,y,z,[(1.6,0),(1.66,0),(1.66,.1),(1.6,.1)],seg=22)
    for k in range(14): a=2*pi*k/14; tube('iron','hulld',[(x+1.88*cos(a),8.7,z+1.88*sin(a)),(x+1.88*cos(a),9.4,z+1.88*sin(a))],.035,5)
    tube('iron','hulld',[(x+1.88*cos(a),9.4,z+1.88*sin(a)) for a in np.linspace(0,2*pi,25)],.045,6)
def prow():   # high curved front of the ship: green plates with cream ribs
    CUR[0]='prow'; zz=np.linspace(74,L-.6,15); H=lambda z:max(0,(z-74)/(L-.6-74))**1.5*7.5
    for s in(1,-1):
        for a,b in zip(zz,zz[1:]):
            for q in range(4):
                P_=lambda z,k:(s*(hw(z)+.02+H(z)*k/4*.10),H(z)*k/4,z+H(z)*k/4*.12); f=[P_(a,q),P_(b,q),P_(b,q+1),P_(a,q+1)]
                quad('plate' if q<3 else 'paint','hull' if q<3 else 'band',f,(s,0,.4),a,b,q,q+1); quad('plate' if q<3 else 'paint','hull' if q<3 else 'band',[(x-s*.22,y,z-.15) for x,y,z in f],(-s,0,-.4),a,b,q,q+1)
        tube('bark','dwood',[(s*(hw(z)+H(z)*.1),H(z)+.08,z+H(z)*.12) for z in zz],.3,8)
        for z in zz[3::3]: tube('paint','cream',[(s*(hw(z)+H(z)*k*.1-.2*0),H(z)*k,z+H(z)*k*.12) for k in(0,.33,.66,1)],.2,6); tube('paint','cream',[(s*(hw(z)+H(z)*k*.1-.26),H(z)*k,z+H(z)*k*.12-.18) for k in(0,.33,.66,1)],.16,6)
    z=L-.7; tube('paint','cream',[(0,-5.5,z-3.6),(0,-3,z-1.2),(0,0,z),(0,4,z+.5),(0,8.4,z+1.3)],.5,10); ball('iron','gold',0,9.0,z+1.4,.62)
def barberdeck():
    # wooden porch deck with stairs and handrail in front of the barber shop, like the picked picture
    m=T(WK+.15,.1,18.2,-90)
    box('plank','deck',0,.22,.95,5.8,.40,1.9,m,.42); [box('plank','deck',.9,.11+.0,2.0+.0,1.7,.2,.4,m,.42)]
    for a,b in((-2.8,.0),(1.85,2.8)):
        for x in(a,b): box('hullwood','wood',x,.95,1.8,.14,1.1,.14,m)
        for y in(1.42,.95): box('hullwood','wood',(a+b)/2,y,1.8,b-a,.1,.1,m)
        for x in np.arange(a+.25,b-.1,.28): box('hullwood','wood',x,.95,1.8,.06,.9,.06,m)
    bench(m@T(-1.6,.42,1.1))
def rowboat(x,z):
    for q in(-1.5,1.5): tube('bark','dwood',[(x-1.6,.1,z+q),(x-1.6,1.0,z+q)],.13,8); tube('bark','dwood',[(x+1.6,.1,z+q),(x+1.6,1.0,z+q)],.13,8); tube('bark','dwood',[(x-1.7,.95,z+q),(x+1.7,.95,z+q)],.11,8)
    w=lambda t:1.15*(1-abs(t)**2.6)+.05; S=np.linspace(-1,1,15); V=np.linspace(0,1,6)
    f=lambda t,v,o:(x+o*w(t)*cos(v*pi/2)**.7,1.95-.85*sin(v*pi/2)*(1-.35*abs(t)**3)+.25*abs(t)**3,z+t*2.7)
    for o in(1,-1):
        for a,b in zip(S,S[1:]):
            for i in range(5):
                g=[f(a,V[i],o),f(b,V[i],o),f(b,V[i+1],o),f(a,V[i+1],o)]; c='cream' if i==0 else 'red'; quad('hullwood',c,g,(o,-.5,0),a*3,b*3,V[i]*2,V[i+1]*2); quad('hullwood','wood',[(p-o*.05,q+.05,r_) for p,q,r_ in g],(-o,.5,0),a*3,b*3,V[i]*2,V[i+1]*2)
        tube('bark','dwood',[f(t,0,o) for t in S],.08,6)
    for t in(-.35,.3): box('plank','wood',x,1.8,z+t*2.7,1.9,.07,.4)

def bulbs(p,q,n,sag=.9,h=5.2):   # warm little lamps on a dark cable
    f=lambda t:(p[0]+(q[0]-p[0])*t,h-sag*4*t*(1-t),p[1]+(q[1]-p[1])*t); tube('iron','black',[f(t) for t in np.linspace(0,1,14)],.022,5)
    for k in range(n): x,y,z=f((k+.5)/n); tube('iron','black',[(x,y,z),(x,y-.09,z)],.04,5); ball('plain','glass',x,y-.17,z,.095,sy=1.2,seg=7,em=1)
def ivy(m,x0,x1,y0,y1,z,n,seed=1):   # climbing leaves on a wall
    q=np.random.default_rng(seed); p=[]
    for k in range(4):
        x=q.uniform(x0,x1); y=y0
        while y<y1*q.uniform(.7,1.) : p.append((x,y)); x+=q.uniform(-.13,.13); y+=.10
    for x,y in p:
        for _ in range(3):
            a=q.uniform(0,6.3); s=q.uniform(.07,.13); cx,cy=x+q.uniform(-.17,.17),y+q.uniform(-.1,.1); zz=z+q.uniform(.03,.10); c=[(58,108,44),(84,136,56),(108,156,70)][q.integers(3)]; P_=[(cx+s*cos(a+b)*l,cy+s*sin(a+b)*l,zz+(.05 if b==0 else 0)) for b,l in((0,1.5),(2.2,.9),(3.14,.5),(-2.2,.9))]; poly('plain',c,P_,m)
def flowerbox(m,x,y,z,w,fl):
    box('plank','wood',x,y,z+.18,w,.24,.32,m,.8)
    for k in range(int(w/.13)):
        a=x-w/2+.08+k*.13; ball('grass',(92,146,62),a,y+.17+R.uniform(0,.05),z+.18+R.uniform(-.06,.08),.10,m,seg=6); 
        if k%2==0: ball('plain',fl,a+.03,y+.27+R.uniform(0,.06),z+.24+R.uniform(-.06,.06),.05,m,seg=6)
def bunting(p,q,h,n,sag=.6):
    f=lambda t:np.array([p[0]+(q[0]-p[0])*t,h-sag*4*t*(1-t),p[1]+(q[1]-p[1])*t]); tube('cloth','rope',[tuple(f(t)) for t in np.linspace(0,1,12)],.03,5); cs_=['red','cream','teal','yellow','sage','orange']
    for k in range(n): a,b=f((k+.1)/n),f((k+.9)/n); c=(a+b)/2-[0,.55,0]; poly('cloth',cs_[k%6],[a,c,b],uv=1); poly('cloth',cs_[k%6],[b,c,a],uv=1)
def tuft(x,z,n=9):
    for _ in range(n): a=R.uniform(0,6.3); h=R.uniform(.22,.48); dx,dz=.05*cos(a),.05*sin(a); x1,z1=x+R.uniform(-.22,.22),z+R.uniform(-.22,.22); c=[(96,140,62),(120,164,74),(76,120,52)][R.integers(3)]; t=(x1+dz*3,.1+h,z1-dx*3); poly('plain',c,[(x1-dx,.1,z1-dz),(x1+dx,.1,z1+dz),t]); poly('plain',c,[(x1+dx,.1,z1+dz),(x1-dx,.1,z1-dz),t])
def poles():
    for z in(34.6,51.3):
        for s in(-1,1): tube('bark','dwood',[(s*8.3,.1,z),(s*8.3,7.2,z)],.11,8)
# ---------------------------------------------------------------- houses: local frame, front looks to +z', origin middle of the front at ground
def window(m,x,y,z,w=.8,h=1.15,lit=True):
    box('plain','glass' if lit else 'glassd',x,y,z+.02,w,h,.04,m,em=1 if lit else 0); t=.11
    for s in(-1,1): box('paint','trim',x+s*(w/2+t/2),y,z+.07,t,h+2*t,.14,m); box('paint','trim',x,y+s*(h/2+t/2),z+.07,w,t,.14,m)
    box('paint','trim',x,y,z+.06,.05,h,.06,m); box('paint','trim',x,y+.12,z+.06,w,.05,.07,m); box('paint','trim',x,y-h/2-t-.03,z+.12,w+.4,.08,.26,m)
    for s in(-1,1): poly('cloth','white',[(x+s*w/2,y-h/2,z+.045),(x+s*w/2-s*w*.16,y-h/2,z+.045),(x+s*w/2-s*w*.34,y+h/2,z+.045),(x+s*w/2,y+h/2,z+.045)][::-s],m)
def gable(m,w,h0,rh,d,col,ov=.35,z0=0.):  # ridge along the depth
    a=w/2+ov; f=z0+ov; b=z0-d-ov; k=rh/(w/2); th=.16
    for s in(-1,1):
        q=[(s*a,h0-ov*k,f),(0,h0+rh,f),(0,h0+rh,b),(s*a,h0-ov*k,b)]; q=q if s>0 else q[::-1]
        L_=np.hypot(a,a*k); n=np.array([s*k,1,0])/np.hypot(k,1); p=np.array(q); add('shingle',col,(p+(0,th,0))@m[:3,:3].T+m[:3,3],np.tile(m[:3,:3]@n,(4,1)),[(v[2]*.3,-abs(v[0])/a*L_*.3) for v in q],[(0,2,1),(0,3,2)])
        add('paint','trim',p@m[:3,:3].T+m[:3,3],np.tile(m[:3,:3]@-n,(4,1)),[(0,0)]*4,[(0,1,2),(0,2,3)])
        for zz,o in((f,1),(b,-1)):
            e=[(s*a,h0-ov*k,zz),(0,h0+rh,zz),(0,h0+rh+th,zz),(s*a,h0-ov*k+th,zz)]; poly('paint','trim',e if s*o>0 else e[::-1],m)
            if o>0: box('paint','trim',0,0,0,np.hypot(a,a*k)*1.0,.2,.1,m@T(s*a/2,h0+rh/2-ov*k/2-.03,zz-.02,0,0,-s*np.degrees(np.arctan(k))))
        e=[(s*a,h0-ov*k,f),(s*a,h0-ov*k,b),(s*a,h0-ov*k+th,b),(s*a,h0-ov*k+th,f)]; poly('paint','trim',e if s>0 else e[::-1],m)
def body(m,w,h,d,col,rh=0,z0=0.):
    box('clap',col,0,h/2,z0-d/2,w,h,d,m,.3,skip='tb')
    if rh:
        for zz,o in((z0,1),(z0-d,-1)): e=[(-w/2,h,zz),(w/2,h,zz),(0,h+rh,zz)]; poly('clap',col,e if o>0 else e[::-1],m,.3)
    for s in(-1,1):
        for zz in(z0,z0-d): box('paint','trim',s*w/2,h/2,zz,.22,h,.22,m)
    box('stone','grey',0,.12,z0-d/2,w+.2,.5,d+.2,m)
def door(m,x,z,y0=.36,col='door',w=.86,h=1.45):
    box('hullwood',col,x,y0+h/2,z+.06,w,h,.14,m,.5,rot=True); box('plain','glass',x,y0+h*.70,z+.13,w*.6,h*.32,.03,m,em=1); ball('iron','gold',x+w*.36,y0+h*.45,z+.15,.06,m,seg=6)
    for s in(-1,1): box('paint','trim',x+s*(w/2+.09),y0+h/2+.05,z+.08,.18,h+.1,.18,m)
    box('paint','trim',x,y0+h+.12,z+.08,w+.4,.2,.2,m)
def porch(m,w,z,dep=1.7,h=2.5,col='shing',gap=0.):
    box('plank','deck',0,.2,z+dep/2,w,.36,dep,m)
    k=5
    for i in range(k):
        x=-w/2+.15+(w-.3)*i/(k-1)
        if abs(x-gap)<.45: continue
        box('paint','trim',x,.36+h/2-.1,z+dep-.15,.17,h-.2,.17,m); box('paint','trim',x,.36+h-.3,z+dep-.15,.3,.14,.3,m)
    for s in(-1,1):
        x0,x1=sorted((s*(w/2-.15),gap+s*.7)); box('paint','trim',(x0+x1)/2,1.12,z+dep-.15,x1-x0,.09,.12,m); box('paint','trim',(x0+x1)/2,.52,z+dep-.15,x1-x0,.07,.10,m)
        for x in np.arange(x0+.12,x1,.2): box('paint','trim',x,.82,z+dep-.15,.06,.55,.06,m)
    q=[(-w/2-.2,.36+h+.0,z+dep+.2),(w/2+.2,.36+h,z+dep+.2),(w/2+.2,.36+h+.75,z),(-w/2-.2,.36+h+.75,z)]; poly('shingle',col,[(a,b+.14,c) for a,b,c in q],m,.3); poly('paint','trim',q[::-1],m); box('paint','trim',0,.36+h+.06,z+dep+.2,w+.42,.2,.08,m)
    for s in(-1,1): e=[(s*(w/2+.2),.36+h,z+dep+.2),(s*(w/2+.2),.36+h,z),(s*(w/2+.2),.36+h+.89,z),(s*(w/2+.2),.36+h+.14,z+dep+.2)]; poly('paint','trim',e if s>0 else e[::-1],m)
    for i in range(1): box('plank','deck',gap,.09+.0*i,z+dep+.18+.0,1.3,.2,.4,m)
def awning(m,w,y,z,c1,dep=1.3):
    n=int(w/.36); s=w/n
    for i in range(n):
        x=-w/2+i*s; c=c1 if i%2 else 'white'; poly('cloth',c,[(x,y-.55,z+dep),(x+s,y-.55,z+dep),(x+s,y+.15,z),(x,y+.15,z)],m); poly('cloth',c,[(x,y-.60,z+dep),(x,y+.10,z),(x+s,y+.10,z),(x+s,y-.60,z+dep)],m); poly('cloth',c,[(x,y-.80,z+dep+.01),(x+s,y-.80,z+dep+.01),(x+s,y-.55,z+dep+.01),(x,y-.55,z+dep+.01)],m); poly('cloth',c,[(x+s,y-.80,z+dep-.03),(x,y-.80,z+dep-.03),(x,y-.55,z+dep-.03),(x+s,y-.55,z+dep-.03)],m)
def chimney(m,x,y,z): box('brick','brick',x,y+.7,z,.7,1.9,.7,m,.8); box('stone','grey',x,y+1.68,z,.86,.16,.86,m); tube('iron','brick',[(x,y+1.7,z),(x,y+2.1,z)],.17,8,m)
def planter(m,x,z,fl='red'):
    box('plank','wood',x,.32,z,1.1,.42,.6,m); bush(x,.55,z,.36,m)
    for k in range(5): ball('plain',fl,x+R.uniform(-.4,.4),.86+R.uniform(0,.1),z+R.uniform(-.2,.2),.07,m,seg=6)
def home(m,w,col,roof,h=4.6,d=4.6,rh=1.9,gap=0.,po='shing',sh='dgreen'):
    body(m,w,h,d,col,rh); gable(m,w,h,rh,d,roof); porch(m,w-.3,0,gap=gap,col=po); door(m,gap,0,col=sh)
    for s in(-1,1):
        window(m,s*w*.28 if gap==0 else -np.sign(gap)*w*.22,1.75,0) if s==1 or gap==0 else None
        window(m,s*w*.25,3.95,0)
        for zz in(-1.3,-3.3): window(m@T(s*w/2,0,zz,s*90),0,3.6,0); window(m@T(s*w/2,0,zz,s*90),0,1.6,0)
    for x_ in(-w*.25,w*.25):
        for q_ in(-1,1):
            box('hullwood',sh,x_+q_*.72,3.95,.05,.32,1.3,.08,m,1.2)
        flowerbox(m,x_,3.2,.0,1.1,['red','yellow','white'][int(w*10+h*10)%3])
    ivy(m,-w/2+.1,-w/2+.8,.4,h*.95,.02,0,int(w*100+h*10+d))
    window(m,0,h+rh*.36,0,.6,.75); box('paint','trim',0,h-.02,.05,w,.2,.12,m); chimney(m,w*.28,h+rh*.35,-d*.7); planter(m,-w*.32,2.15,'red')
def shop(m,w,col,trimc,aw,kind,h=5.0,d=4.6):
    body(m,w,h,d,col); box('shingle','shing',0,h+.02,-d/2,w-.08,.1,d-.08,m)
    box('clap',col,0,h+.45,-.12,w,1.0,.28,m,.3); box('paint',trimc,0,h+1.0,-.08,w+.4,.22,.5,m); box('paint',trimc,0,h-.05,.05,w+.2,.2,.3,m)
    q=[(w*.32*cos(a),h+1.1+.75*sin(a)) for a in np.linspace(0,pi,13)]; poly('paint',col,[(x,y,.06) for x,y in q],m); poly('paint',col,[(x,y,-.2) for x,y in q][::-1],m); tube('paint',trimc,[(x,y,-.07) for x,y in q],.16,6,m)
    box('paint',trimc,0,2.95,.10,w-.2,.62,.2,m); sign(kind,m,0,2.95,.212,w*.72,.5)
    for s in(-1,1): window(m,s*w*.27,4.0,0,.8,1.05)
    box('plain','glass',w*.17,1.5,.03,w*.48,1.7,.05,m,em=1)
    for x in(w*.17-w*.25,w*.17,w*.17+w*.25): box('paint',trimc,x,1.5,.08,.12,1.9,.16,m)
    box('paint',trimc,w*.17,.55,.1,w*.56,.24,.24,m); box('paint',trimc,w*.17,2.42,.08,w*.56,.16,.16,m); door(m,-w*.30,0,.3,trimc)
    if aw: awning(m,w-.2,2.75,.2,aw)
    for s in(-1,1):
        for zz in(-1.3,-3.3): window(m@T(s*w/2,0,zz,s*90),0,3.7,0)
    chimney(m,-w*.3,h,-d*.7)
    if kind=='barber':
        for k in range(14):
            for j in range(12): a0,a1=[2*pi*(j+q)/12 for q in(0,1)]; c=['red','white','blue','white'][((j+k)//3)%4]; y=1.15+k*.1; r=.17; X=-w*.5-.02; Z=.32; poly('plain',c,[(X+r*cos(a1),y,Z+r*sin(a1)),(X+r*cos(a0),y,Z+r*sin(a0)),(X+r*cos(a0),y+.1,Z+r*sin(a0)),(X+r*cos(a1),y+.1,Z+r*sin(a1))][::-1],m)
        for y in(1.06,2.63): tube('iron','gold',[(-w*.5-.02,y-.07,.32),(-w*.5-.02,y+.07,.32)],.23,10,m)
        box('hullwood','wood',w*.52,3.5,.75,.08,.9,.9,m); tube('iron','black',[(w*.52,4.02,0),(w*.52,4.02,1.3)],.04,6,m); sign('scissors',m@T(w*.52+.045,3.5,.75,90),0,0,0,.8,.8); sign('scissors',m@T(w*.52-.045,3.5,.75,-90),0,0,0,.8,.8)
    if kind=='bakery':
        for i in range(3):
            box('plank','wood',-w*.05+i*1.25,.55,1.55,1.1,.5,.8,m)
            for k in range(6): ball('paint','bread',-w*.05+i*1.25+(k%3-1)*.32,.87,1.38+(k//3)*.34,.19,m,.7,8)
    planter(m,w*.42,2.1,'yellow')
def church(m):
    w,h,d,rh=4.4,3.9,5.4,2.7; body(m,w,h,d,'white',rh); gable(m,w,h,rh,d,'shing',.3)
    def arch(x,y,z,a,b,col,em=1,fr='grey'): q=[(x-a,y,z),(x+a,y,z),(x+a,y+b,z)]+[(x+a*cos(t),y+b+a*1.35*sin(t),z) for t in np.linspace(.25,pi-.25,9)]+[(x-a,y+b,z)]; poly('plain' if em else 'hullwood',col,q,m,.5,em,True); tube('paint',fr,[(p[0],p[1],p[2]) for p in q[1:]+q[:1]],.07,6,m)
    arch(0,.36,.04,.62,1.35,'door',0); [arch(s*1.45,1.2,.04,.28,1.1,'glass') for s in(-1,1)]; arch(0,3.4,.04,.35,.6,'glass')
    for i in range(3): box('stone','stone',0,.10+.0,.35+i*.3,1.9-.0*i,.42-i*.12,.4,m)
    for s in(-1,1):
        for zz in(-1.3,-3.,-4.6): window(m@T(s*w/2,0,zz,s*90),0,2.1,0,.6,1.6)
    y=h+rh-.7; box('clap','white',0,y+1.1,-1.3,1.5,2.4,1.5,m,.3); box('paint','trim',0,y+2.35,-1.3,1.8,.18,1.8,m)
    for a in range(4):
        n=m@T(0,0,-1.3)@T(ry=a*90); box('plain','brown',0,y+1.4,.77,.62,1.2,.05,n)
        for k in range(5): box('paint','grey',0,y+.95+k*.22,.8,.6,.07,.08,n)
        poly('shingle','shing',[(-1.05,y+2.44,1.05),(1.05,y+2.44,1.05),(0,y+5.4,0)],n,.4)
    tube('iron','gold',[(0,y+5.2,-1.3),(0,y+6.2,-1.3)],.05,6,m); tube('iron','gold',[(-.3,y+5.85,-1.3),(.3,y+5.85,-1.3)],.05,6,m)
def lamp(x,z):
    tube('iron','black',[(x,.1,z),(x,.35,z)],.2,8); tube('iron','black',[(x,.3,z),(x,2.5,z)],.065,8); box('iron','black',x,2.55,z,.42,.08,.42); box('plain','glass',x,2.82,z,.28,.46,.28,em=1)
    for a in(-1,1):
        for b in(-1,1): box('iron','black',x+a*.16,2.82,z+b*.16,.04,.5,.04)
    for a in range(4): n=T(x,0,z,a*90); poly('iron','black',[(-.27,3.06,.27),(.27,3.06,.27),(0,3.38,0)],n)
    ball('iron','black',x,3.4,z,.06,seg=6)
def mailbox(x,z): box('hullwood','wood',x,.55,z,.14,1.0,.14); tube('iron','grey',[(x,1.15,z-.32),(x,1.15,z+.32)],.21,12); box('iron','red',x+.23,1.3,z,.04,.3,.1)
def socks(p,q,y0,y1,n,seed=1,rad=.05,sag=.35):
    r=np.random.default_rng(seed); f=lambda t:np.array([p[0]+(q[0]-p[0])*t,y0+(y1-y0)*t-sag*4*t*(1-t),p[1]+(q[1]-p[1])*t]); tube('cloth','rope',[tuple(f(t)) for t in np.linspace(0,1,14)],rad,8)
    for k in range(n):
        t=(k+.8)/(n+.6); c=f(t); a=f(t+.01)-c; ang=np.degrees(np.arctan2(-a[2],a[0])); m=T(*c,ang); col=['red','blue','cream','teal','yellow','orange','sage','white'][r.integers(8)]; s=r.uniform(.8,1.1); y=-rad
        for zz,o in((.035,1),(-.035,-1)):
            q_=[(-.13,y,zz),(-.13,y-.62*s,zz),(.02,y-.74*s,zz),(.26,y-.74*s,zz),(.32,y-.6*s,zz),(.13,y-.46*s,zz),(.13,y,zz)]; add('cloth',col,np.array(q_)@m[:3,:3].T+m[:3,3],np.tile(m[:3,:3]@(0,0,o),(7,1)),[(v[0],v[1]) for v in q_],[(0,1,6),(1,5,6),(1,2,5),(2,3,5),(3,4,5)] if o>0 else [(0,6,1),(1,6,5),(1,5,2),(2,5,3),(3,5,4)])
        box('cloth','white',0,y-.06,0,.28,.10,.09,m); box('hullwood','wood',0,y+.05,0,.05,.2,.1,m)
def sailmesh(cx,z,w0,w1,y0,y1,belly,col='sail',mat='cloth',nu=24,nv=22):
    G=np.array([[(cx+(w0+(w1-w0)*v)*(u-.5),y0+(y1-y0)*v+(1-v)*1.5*(1-(2*u-1)**2)-(1-v)*.0*(1),z+belly*(1-(2*u-1)**2)*sin(pi*min(1,v*.9+.12))) for u in np.linspace(0,1,nu+1)] for v in np.linspace(0,1,nv+1)]).reshape(-1,3); t=[];k=nu+1
    for i in range(nv):
        for j in range(nu): a=i*k+j; t+=[(a,a+1,a+k),(a+1,a+k+1,a+k)]
    t=np.array(t); f=np.cross(G[t[:,1]]-G[t[:,0]],G[t[:,2]]-G[t[:,0]]); n=np.zeros_like(G); [np.add.at(n,t[:,i],f) for i in range(3)]; n/=np.linalg.norm(n,axis=1,keepdims=True)
    K=1 if mat=='sail' else 5; uv=[(j/nu*K,i/nv*K) for i in range(nv+1) for j in range(nu+1)]; add(mat,col,G+n*.03,n,uv,t); add(mat,col,G-n*.03,-n,uv,t[:,::-1])
def mast(x,z,h,yw,ybar,r,nest,side=0):
    tube('bark','wood',[(x,0,z),(x,h*.6,z),(x,h,z)],r,12,r2=r*.6)
    for y in(1.2,h*.35,h*.6): tube('iron','iron',[(x,y,z),(x,y+.35,z)],r*1.08,12)
    tube('bark','dwood',[(x-yw/2,ybar,z+r),(x,ybar,z+r),(x+yw/2,ybar,z+r)],.2,8); ball('iron','iron',x,h,z,r*.75)
    tube('hullwood','dwood',[(x,nest,z),(x,nest+.55,z)],r+.55,12)
    for s in(-1,1):
        tube('cloth','rope',[(x,h-.3,z),(x+s*yw/2*.97,ybar+.2,z+r)],.05,5)
        for q in(-1,1):  # rope ladders to the ship side
            pass
        ex=s*(hw(z)-.35) if not side else x+s*2.1; A=[np.array([x+s*r*.5,min(nest,h*.7)-.1,z+q*.25]) for q in(-1,1)]; B=[np.array([ex,.2,z+q*1.3]) for q in(-1,1)]
        for a,b in zip(A,B): tube('cloth','rope',[tuple(a),tuple(b)],.05,5)
        for t in np.linspace(.04,.96,int(min(nest,h*.7)/.6)): tube('cloth','rope',[tuple(A[0]+(B[0]-A[0])*t),tuple(A[1]+(B[1]-A[1])*t)],.03,4)
def town():
    cols=[('L',-1),('R',1)]
    m=lambda q,z,back=0:(lambda s:T(s*WK+s*(1.9 if back else .15),.1,z,-s*90))(-q)
    CUR[0]='shops'; shop(m(-1,18.2),5.8,'h0','s0',None,'barber'); barberdeck(); shop(m(-1,24.9),5.6,'h1','s1','s3','bakery',4.7); shop(m(1,25.2),5.8,'h2','s2','s1','bakery',4.8)
    CUR[0]='church'; church(m(-1,31.6,1))
    CUR[0]='homes'
    for k_,(s,z,w,g,h,rh) in enumerate(((1,18.4,5.8,1.4,4.9,2.4),(1,31.8,5.6,0,4.3,1.8),(1,48.2,5.6,-1.3,4.8,2.3),(1,54.6,5.4,0,4.4,1.9),(-1,37.6,4.8,1.1,4.9,2.2),(-1,48.0,5.6,0,4.3,1.8),(-1,54.4,5.4,1.2,4.9,2.4),(1,37.8,4.8,0,4.9,2.3))): home(m(s,z,1),w,'h%d'%(k_+4),'r%d'%(k_%3),h=h,rh=rh,gap=g,d=4.8,po='r%d'%((k_+1)%3),sh='s%d'%(k_%4))
    CUR[0]='street'
    for z in np.arange(16.5,60,8.): lamp(-SW-.55,z); lamp(SW+.55,z+3.6)
    for x,z in((6.2,14.9),(-6.2,15.2),(6.1,35),(-6.1,51)): mailbox(x,z)
    for x,z in((7.4,14.4),(-7.4,14.4),(6.1,21.6),(-6.1,28.6),(6.1,30),(-6.1,34.6),(6.1,44),(-6.1,44),(6.1,52)): planter(T(x,0.1,z,90),0,0,'yellow')
    for x,z in((12,14.6),(-12.4,14.6),(9.,41.6),(-9.4,41.4),(15,28),(-15,21.6),(13.4,41.4),(-9.0,28.4),(9.2,28.2),(-9.4,34.8),(9.4,51.2),(-9.4,51.4)): bush(x,.2,z,.9)
    for x,z in((-9.2,21.8),(-10,21.6),(-2.1,45.6),(2.6,45.8),(1.8,45.9),(-13.6,14.9)): tube('hullwood','wood',[(x,.1,z),(x,.55,z),(x,1.05,z)],.40,12); [tube('iron','iron',[(x,y,z),(x,y+.07,z)],.42,12) for y in(.25,.85)]; tube('iron','iron',[(x,1.0,z),(x,1.07,z)],.36,12)
    for x,z,a in((7.6,28.3,-90),(-7.6,22.,90),(7.6,45.2,-90),(-7.6,45.2,90)): bench(T(x,.12,z,a))
    for x,z in((6.2,25.6),(-6.2,22.2),(-6.2,41)): tube('iron','iron',[(x,.12,z),(x,.95,z)],.27,12); tube('iron','black',[(x,.95,z),(x,1.06,z)],.31,12)
    for z in(26.3,): 
        for s in(1,): tube('hullwood','wood',[(s*7.,.74,z),(s*7.,.82,z)],.55,14); tube('hullwood','dwood',[(s*7.,.12,z),(s*7.,.74,z)],.08,8)
    # market square: bell and rule sign at the middle mast
    x,z=-3.4,39.4; [box('hullwood','dwood',x+q*.95,1.4,z,.24,2.6,.24) for q in(-1,1)]; box('hullwood','dwood',x,2.75,z,2.5,.26,.32); lathe('iron','gold',x,2.62,z,[(.05,0),(.18,-.02),(.28,-.12),(.33,-.35),(.38,-.65),(.5,-.88),(.56,-.98),(.50,-1.0),(.3,-.7),(.05,-.4)]); ball('iron','black',x,1.62,z,.11)
    box('hullwood','dwood',0,3.4,40.02,4.5,1.75,.14); sign('rule',I,0,3.4,39.94,4.2,1.5,-1)
    watertower(-13.6,41.4); prow()
    CUR[0]='masts'; mast(0,41,36,22,30.6,.72,33.2); mast(-14.6,34.6,23,9.4,18.6,.42,20.4,1); mast(14.4,44.9,24.5,9.4,20,.42,21.8,1); mast(0,58,21,9.4,17.4,.46,18.9); mast(0,68,22,11,18.6,.48,20)
    CUR[0]='bigsail'; sailmesh(0,41.95,21,19.6,10.4,30.4,3.4,mat='sail')
    for s in(-1,1): tube('cloth','rope',[(s*10.4,10.5,42.1),(s*(W0-.6),1.1,43)],.06,6)
    CUR[0]='sail2'; sailmesh(0,68.7,10.6,9.6,7.6,18.4,1.9)
    # water tower
    CUR[0]='street'; x,z=9.8,41; 
    # back deck
    CUR[0]='back'; tube('iron','iron',[(0,0,.9),(0,.36,.9)],.42,12); tube('iron','iron',[(.42*cos(a),.75+.42*sin(a),.9) for a in np.linspace(0,2*pi,17)],.09,8)
    rowboat(-12,7.4)
    box('plank','wood',16.6,-.085,6.,6.0,.2,2.8,uv=.42,rot=True)   # fishing plank over the left side
    for z in(4.8,7.2): tube('bark','dwood',[(18.9,-.34,z),(15.,-3.0,z)],.15,8)
    for x,z in((19.4,7.2),(16.35,7.2)): post(x,z)   # rope only behind the people, front is free
    for z in(7.2,): tube('cloth','rope',[(19.4-3.05*t,0.62-.1*4*t*(1-t),z) for t in np.linspace(0,1,7)],.05,6)
    for x,z,s in((-7.6,2.2,1.),(-8.9,2.4,.9),(-8.2,2.3,.7)): box('plank','wood',x,(.5*s if s!=.7 else 1.35),z,1.*s,1.*s,1.*s)
    CUR[0]='lights'
    for z_,h_ in((16.4,5.2),(22.,5.2),(28.2,5.2),(46.6,5.2),(55.4,5.2)): bulbs((-8.1,z_),(8.1,z_+1.6),17,1.0,5.0)
    for s in(-1,1):
        for z_ in(16.4,18.0,22.,23.6,28.2,29.8,46.6,48.2,55.4,57.): tube('iron','black',[(s*8.1,.1,z_),(s*8.1,5.05,z_)],.055,6) if (s<0)==(z_ in(16.4,22.,28.2,46.6,55.4)) else None
    bunting((-9.5,14.1),(9.5,14.1),4.6,22); [tube('bark','dwood',[(s*9.5,.1,14.1),(s*9.5,4.7,14.1)],.10,8) for s in(-1,1)]
    CUR[0]='tufts'
    for _ in range(420):
        s=R.choice([-1,1]); x_=R.uniform(WK+.15,W0-.7); z_=R.uniform(13.9,59.5); tuft(s*x_,z_) if (x_>15.6 or z_<14.9 or 40.8<z_<44.6) else None
    CUR[0]='lines'; socks((-8.3,34.6),(8.3,34.6),7.0,7.0,15,5,.04,.8); socks((-8.3,51.3),(8.3,51.3),7.0,7.0,15,8,.04,.8); poles()
hull(); town()
if __name__=='__main__':
    out=sys.argv[1]; o={}; tot=0
    for part,g in P.items():
        n=0
        for (mat,em),k in g.items():
            a=[np.concatenate(k[i]) for i in range(5)]; key=f'{part}|{mat}|{em}'; n+=len(a[4])
            for q,v in zip('pnuct',a): o[key+'|'+q]=v.astype('f4' if q!='t' else 'i4')
        tot+=n; print(part,n)
    print('all',tot); np.savez_compressed(out,**o)
