# (*16*) Tilt: things on the street that the acting needs. Studs, H = 5.6. Origin of each = middle of its foot unless said.
import base
import re
exec(re.search(r'^for n,c in dict\(tealp.*$',open('tilt_rooms.py').read(),re.M).group(0),{'dict':dict,'base':base,'len':len,'__builtins__':__builtins__})
for n,c in dict(bark=(104,74,52),barkd=(66,46,34),barkl=(150,114,80),nail=(226,204,160),asph=(92,92,98),asphd=(58,56,62),cheese=(242,190,84),crust=(188,124,66),sauce=(186,44,34),fire=(196,30,32),fired=(130,18,22),lampb=(70,130,240),tar=(26,24,28)).items(): base.PAL[n]=(len(base.PAL),c)
from roomlib import *
def wheel(M,x,y,z,r,w):
    s=1 if x>0 else -1; m=T(x,y,z)@Rz(-90*s)
    L_(M,[(0,-w/2),(r*.8,-w/2),(r,-w/3),(r,w/3),(r*.8,w/2),(r*.62,w/2),(r*.55,w/2-.08),(0,w/2-.08)],24,m,'black'); L_(M,[(0,w/2-.07),(r*.5,w/2-.07),(r*.42,w/2+.03),(r*.16,w/2+.06),(r*.14,w/2+.14),(0,w/2+.14)],18,m,'steel')
# fire truck: 6.4 wide, 17 long (front to -Z), 8 high, four wheels are part of it; ladder on top, two blue lamps own mesh
M=g('TS_truck'); b(M,0,3.6,-5.9,6.2,5.0,4.6,'fire',.45); b(M,0,5.0,-5.95,6.26,1.9,3.2,'glass',.2); b(M,0,4.95,-8.18,5.3,1.9,.12,'glass',.05); b(M,0,6.2,-5.9,6.0,.5,4.4,'white',.2)
b(M,0,3.7,2.3,6.3,5.0,11.2,'fire',.25); b(M,0,1.35,-.0,6.4,.5,16.6,'white',.08); b(M,0,6.3,2.3,6.1,.3,11.0,'steel',.06)
for s in (-1,1):
    for z in (-1.4,2.1,5.6): b(M,s*3.17,3.9,z,.08,2.7,3.0,'bagAl',.05); [b(M,s*3.22,2.85+k*.42,z,.06,.10,2.7,'grey',.01) for k in range(6)]; b(M,s*3.26,2.7,z,.06,.14,.9,'steel',.02)
    b(M,s*3.2,1.95,0,.06,.34,16.2,'yellow',.01); b(M,s*2.2,2.0,-8.28,1.0,.7,.16,'glass',.1); b(M,s*3.5,5.2,-7.7,.5,1.0,.2,'black',.08)
b(M,0,1.5,-8.5,6.4,.8,.7,'steel',.15); [b(M,(k-3)*.42,2.7,-8.24,.2,1.1,.12,'steel',.03) for k in range(7)]
for s in (-1,1): pipe(M,(s*.85,7.3,-7.6),(s*.85,7.7,8.2),.13,'steel',8)
[pipe(M,(-.85,7.32+k*.032,-7.2+k*1.15),(.85,7.32+k*.032,-7.2+k*1.15),.08,'steel',6) for k in range(13)]; L_(M,[(0,0),(1.2,0),(1.2,.4),(.7,.7),(.6,1.0),(0,1.0)],20,T(0,6.4,6.4),'steel')
L_(M,[(0,-1.0),(1.15,-1.0),(1.15,-.8),(.7,-.75),(.7,.75),(1.15,.8),(1.15,1.0),(0,1.0)],22,T(0,3.6,8.15)@Rz(90),'fired'); L_(M,[(.72,-.72),(1.02,-.7),(1.02,.7),(.72,.72)],22,T(0,3.6,8.15)@Rz(90),'cream')
[wheel(M,x*2.75,1.3,z,1.3,1.1) for x in (-1,1) for z in (-5.6,4.4)]
M=g('TS_trucklamp'); [L_(M,[(0,0),(.42,0),(.42,.45),(.3,.62),(0,.66)],16,T(x,6.45,-5.6),'lampb') for x in (-1.8,1.8)]
# giant root finger. origin = hole in the road, grows up and bends to -Z (downhill) with a nail. 9 long over the road, r 1.9
def finger(n,bend):
    M=g(n); pts=[];
    for k in range(15):
        t=k/14; a=bend*max(0,t-.18)**1.1; pts.append((.0,0,0) if k==0 else (pts[-1][0]+.0,pts[-1][1]+.72*cos(a),pts[-1][2]-.72*sin(a)))
    pts=[(x,y-3.6,z) for x,y,z in pts]
    P=np.array(pts); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True)
    def rr(t,a): knob=.22*np.exp(-((t-.33)/.06)**2)+.20*np.exp(-((t-.66)/.06)**2); return (1.95-.55*t+knob)*(1 if t<.86 else sqrt_(max(0,1-((t-.86)/.145)**2))*.98+.02)+.10*sin(a*7+t*9)*(1-t*.4)+.06*sin(a*13+t*21)
    def f(u,v):
        a=2*pi*u; x=v*14; i=min(13,int(x)); q=x-i; p=P[i]*(1-q)+P[i+1]*q; d=D[i]*(1-q)+D[i+1]*q; d=d/np.linalg.norm(d); up=np.cross(np.array([1.,0,0]),d); r=rr(v,a); return tuple(p+np.array([1.,0,0])*cos(a)*r+up*sin(a)*r)
    surf(M,f,40,44,None,sw=sw('bark'),closeu=True); surf(M,f,40,44,None,sw=sw('bark'),closeu=True,flip=True)
    for k in range(9): a=2*pi*k/9+.3; tube(M,[f((a/(2*pi)+.02*sin(j*1.3+k))%1,.04+.80*j/12) for j in range(13)],.13,6,None,(1,1),sw('barkd' if k%2 else 'barkl'))
    for v in (.31,.35,.64,.68): tube(M,[np.array(f(j/24,v))*1. for j in range(25)],.11,6,None,(1,1),sw('barkd'))
    e=P[-1]; d=D[-1]; up=np.cross(np.array([1.,0,0]),d); up=up if up[1]>0 or up[2]<0 else -up; m=np.eye(4); m[:3,0]=(1,0,0); m[:3,1]=d; m[:3,2]=np.cross((1,0,0),d); m[:3,3]=e-d*1.4
    def nail(u,v): a=(u-.5)*pi*.86; w=.98*(1-.55*v**3); return tuple((m@np.array([w*sin(a),-.5+2.9*v,-(1.02+.10-.35*v*v)*cos(a)*(1-.2*v),1]))[:3])
    surf(M,nail,14,12,None,sw=sw('nail')); surf(M,nail,14,12,None,sw=sw('nail'),flip=True)
def sqrt_(x): return x**.5
finger('TS_finger',2.35)
# pizza box 3.4 x 3.4 x .42 (origin middle of underside), red print; open one: base, lid; slice
M=g('TS_box'); b(M,0,.21,0,3.4,.42,3.4,'cream',.05); L_(M,[(1.05,0),(1.25,0),(1.25,.012),(1.05,.012)],28,T(0,.42,0),'sauce'); L_(M,[(0,0),(.8,0),(.8,.012),(0,.012)],24,T(0,.42,0),'sauce'); [b(M,x*.26,.44,z*.26,.2,.02,.2,'cheese',0) for x,z in ((-1,0),(1,1),(0,-1.2),(.6,-.3))]; [b(M,0,.21,s*1.71,2.4,.14,.02,'sauce',0) for s in (-1,1)]; [b(M,s*1.71,.21,0,.02,.14,2.4,'sauce',0) for s in (-1,1)]
M=g('TS_slice'); P=[(0,0),(-.62,1.5),(.62,1.5)]
for y,c,n in ((.10,'cheese',1),(0,'crust',-1)): M.add([(x,y,z) for x,z in P],[(0,n,0)]*3,[sw(c)]*3,[(0,1,2),(0,2,1)])
tube(M,[(-.68,.06,1.5),(0,.10,1.62),(.68,.06,1.5)],.13,8,None,(1,1),sw('crust')); [L_(M,[(0,0),(.17,0),(.17,.05),(0,.06)],12,T(x,.10,z),'sauce') for x,z in ((-.2,1.15),(.22,1.0),(0,.62))]; [M.add([(P[i][0],0,P[i][1]),(P[j][0],0,P[j][1]),(P[j][0],.1,P[j][1]),(P[i][0],.1,P[i][1])],[(0,0,1)]*4,[sw('cheese')]*4,[(0,1,2),(0,2,3),(0,2,1),(0,3,2)]) for i,j in ((0,1),(0,2))]
M=g('TS_bucket'); L_(M,[(0,0),(.62,0),(.85,1.5),(.92,1.5),(.92,1.58),(.78,1.58),(.60,.2)],24,T(),'steel'); L_(M,[(0,1.25),(.79,1.25)],24,T(),'tar'); tube(M,[(.88*cos(a),1.5+1.0*sin(a),0) for a in np.linspace(0,pi,13)],.05,6,None,(1,1),sw('iron'))
M=g('TS_shovel'); pipe(M,(0,0,0),(0,4.0,0),.10,'woodl'); b(M,0,4.05,0,.8,.18,.18,'woodl',.05); b(M,0,-.55,0,.95,1.2,.08,'steel',.03); # origin = lower end of the stick
M=g('TS_shoes')
for s in (-1,1): b(M,s*.54,.10,-.08,1.08,.20,1.34,'black',.05); b(M,s*.54,.36,-.36,1.0,.42,.72,'black',.18); b(M,s*.54,.52,.30,1.02,.72,.52,'black',.12); b(M,s*.54,.89,.26,.72,.02,.34,'greyd',0); b(M,s*.54,.62,-.30,.6,.05,.3,'greyd',.01)
M=g('TS_cup'); L_(M,[(0,0),(.55,0),(.6,.05),(.2,.1),(0,.1)],20,T(),'white'); L_(M,[(.0,.1),(.2,.1),(.36,.55),(.32,.55),(.17,.15),(0,.15)],18,T(),'white'); torus(M,.14,.035,T(.40,.34,0),'white',14,6); L_(M,[(0,.45),(.3,.45)],16,T(),'crust')
M=g('TS_sign'); b(M,0,0,0,2.5,1.9,.12,'navy',.10); b(M,0,0,-.065,2.2,1.6,.02,'white',.05); b(M,-.15,0,-.08,1.0,.30,.02,'navy',0); M.add([(.35,.5,-.092),(.35,-.5,-.092),(.95,0,-.092)],[(0,0,-1)]*3,[sw('navy')]*3,[(0,1,2),(0,2,1)]); b(M,0,0,.08,.5,.5,.06,'steel',.02)
M=g('TS_signpost'); L_(M,[(0,0),(.45,0),(.45,.12),(.14,.2),(.12,7.6),(0,7.7)],14,T(),'steel')
M=g('TS_bag'); L_(M,[(0,0),(.85,.05),(1.15,.6),(1.10,1.3),(.65,1.95),(.22,2.2),(.30,2.55),(.0,2.45)],18,T(),'greyd'); [tube(M,[(1.0*cos(a),.5,1.0*sin(a)),(1.02*cos(a+.15),1.2,1.02*sin(a+.15)),(.3*cos(a+.2),2.1,.3*sin(a+.2))],.05,5,None,(1,1),sw('black')) for a in np.linspace(0,2*pi,8)[:-1]]; torus(M,.23,.06,T(0,2.22,0)@Rx(90),'red',14,6)
# slab of road 4.6 x 4.2, uneven edge, .55 thick
def slab(n,seed):
    M=g(n); r=np.random.default_rng(seed); N=18; R=[((2.3 if abs(cos(a))>.72 else 2.2)*(1+.12*(abs(sin(2*a))))*(1+r.uniform(-.09,.09)),a) for a in np.linspace(0,2*pi,N+1)[:-1]]; P=[(q*cos(a),q*sin(a)) for q,a in R]
    for y,c,n_ in ((.02,'asph',1),(-.55,'asphd',-1)): M.add([(0,y,0)]+[(x*(1 if n_>0 else .93),y,z*(1 if n_>0 else .93)) for x,z in P],[(0,n_,0)]*(N+1),[sw(c)]*(N+1),[(0,i+1,(i+1)%N+1) for i in range(N)]+[(0,(i+1)%N+1,i+1) for i in range(N)])
    for i in range(N): j=(i+1)%N; a,c_=P[i],P[j]; nn=np.array([a[0]+c_[0],0,a[1]+c_[1]]); nn/=np.linalg.norm(nn); M.add([(a[0],.02,a[1]),(c_[0],.02,c_[1]),(c_[0]*.93,-.55,c_[1]*.93),(a[0]*.93,-.55,a[1]*.93)],[tuple(nn)]*4,[sw('asphd')]*4,[(0,1,2),(0,2,3),(0,2,1),(0,3,2)])
slab('TS_slab1',1); slab('TS_slab2',5)
M=g('TS_board'); b(M,0,0,0,3.4,2.6,.14,'greenl' if 'greenl' in PAL else 'green',.06); b(M,0,0,-.05,3.1,2.3,.08,'black',.03)
for r_ in range(4):
    for k in range(5): tube(M,[(1.25-k*.6,.72-r_*.5,-.10),(1.18-k*.6,.60-r_*.5,-.10),(.98-k*.6,.86-r_*.5,-.10)],.035,5,None,(1,1),sw('white'))
M=g('TS_sock'); tube(M,[(0,1.5,0),(0,.55,0),(0,.2,-.12),(0,.12,-.75)],.36,12,None,(1,1),sw('red')); [torus(M,.375,.06,T(0,y,0)@Rx(90),'white',16,6) for y in (.6,.9,1.2,1.5)]; ball(M,0,.12,-.78,.36,'white',12)
M=g('TS_leaf'); surf(M,lambda u,v:((u-.5)*8*(sin(v*pi)**.7),2.6*sin(v*2.4),-13*v),10,14,None,sw=sw('greenl'),closeu=False); surf(M,lambda u,v:((u-.5)*8*(sin(v*pi)**.7),2.6*sin(v*2.4),-13*v),10,14,None,sw=sw('greenl'),flip=True)
write('TS','tthings.json'); luau(['tthings.json'],'/tmp/pv/new/TiltThings.luau.txt')
