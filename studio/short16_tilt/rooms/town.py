# (*16*) Tilt: the clock tower (clip 47, real size) and the small town for the far pictures (87, 88, 115, 116). Only colours that are already in sr_pal_c.png.
import base,re,json,sys
exec(re.search(r'^for n,c in dict\(tealp.*$',open('tilt_rooms.py').read(),re.M).group(0),{'dict':dict,'base':base,'len':len,'__builtins__':__builtins__})
src=open('tilt_things.py').read(); exec(re.search(r'^for n,c in dict\(bark.*$',src,re.M).group(0))
from roomlib import *
R=np.random.default_rng(16)
def gable(M,x,y,z,w,h,d,c,ov=.4): # roof, ridge along z
    a=w/2+ov; e=d/2+ov; P=[(-a,0),(0,h),(a,0)]
    for s in (-1,1):
        n=np.array([s*h,a,0.]); n/=np.linalg.norm(n); q=[(s*a,0,-e),(s*a,0,e),(0,h,e),(0,h,-e)]
        for sg,dy in ((1,.0),(-1,-.35)):
            p=[(x+u,y+v+dy,z+t) for u,v,t in q]; I=[(0,1,2),(0,2,3)]; nn=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]))
            if np.dot(nn,n*sg)<0: I=[t[::-1] for t in I]
            M.add(p,[n*sg]*4,[sw(c)]*4,I)
        for zz,nz in ((-e,-1),(e,1)):
            p=[(x+s*a,y,z+zz),(x,y+h,z+zz),(x,y+h-.35,z+zz),(x+s*a,y-.35,z+zz)]; I=[(0,1,2),(0,2,3)]; nn=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]))
            if nn[2]*nz<0: I=[t[::-1] for t in I]
            M.add(p,[(0,0,nz)]*4,[sw(c)]*4,I)
        p=[(x+s*a,y,z-e),(x+s*a,y,z+e),(x+s*a,y-.35,z+e),(x+s*a,y-.35,z-e)]; I=[(0,1,2),(0,2,3)]; nn=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0]))
        if nn[0]*s<0: I=[t[::-1] for t in I]
        M.add(p,[(s,0,0)]*4,[sw(c)]*4,I)
def wall(M,x,y,z,w,h,d,rh,c): # body with gable ends
    b(M,x,y+h/2,z,w,h,d,c,.05)
    for s in (-1,1): M.add([(x-w/2,y+h,z+s*d/2),(x+w/2,y+h,z+s*d/2),(x,y+h+rh*.96,z+s*d/2)],[(0,0,s)]*3,[sw(c)]*3,[(0,2,1)] if s>0 and False else ([(0,1,2)] if s>0 else [(0,2,1)]))
def pyr(M,x,y,z,w,h,c):
    a=w/2; Q=[(-a,-a),(a,-a),(a,a),(-a,a)]
    for i in range(4):
        p,q=Q[i],Q[(i+1)%4]; P=[(x+p[0],y,z+p[1]),(x+q[0],y,z+q[1]),(x,y+h,z)]; n=np.array([(p[0]+q[0])/2*h/a,a,(p[1]+q[1])/2*h/a]); n/=np.linalg.norm(n); I=[(0,1,2)]
        if np.dot(np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0])),n)<0: I=[(0,2,1)]
        M.add(P,[n]*3,[sw(c)]*3,I)
    M.add([(x+p,y,z+q) for p,q in Q],[(0,-1,0)]*4,[sw(c)]*4,[(0,1,2),(0,2,3)])
# ------------------------------------------------ clock tower. origin = middle of its foot, face to -Z, middle of the face y 44, 14 wide
M=g('TT_tower'); W=14
b(M,0,18,0,W,36,W,'brick' if 'brick' in PAL else 'red',.12)
for y in (1.2,12,24,35.6): b(M,0,y,0,W+1.2,1.1 if y>2 else 2.4,W+1.2,'cream',.12)
for sx in (-1,1):
    for sz in (-1,1):
        for k in range(9): b(M,sx*(W/2-.6),3.6+k*3.7,sz*(W/2-.6),2.0,1.7,2.0,'cream',.08)
b(M,0,44,0,W,16,W,'cream',.12); b(M,0,52.4,0,W+1.6,1.0,W+1.6,'cream',.12)
for s in (-1,1):
    for a in (0,90):
        m=Ry(a); 
        if a==0 and s==-1: continue
        L_(M,[(5.0,0),(5.0,.25),(0,.25)],36,m@T(0,44,s*W/2)@Rx(90*s),'white'); torus(M,5.1,.32,m@T(0,44,s*(W/2+.1)),'brass',40,8)
# the face the camera sees
F=T(0,44,-W/2)@Rx(-90); L_(M,[(5.4,0),(5.4,.30),(5.0,.30)],48,F,'brass'); L_(M,[(5.02,.12),(0,.12)],48,F,'white'); torus(M,5.2,.30,T(0,44,-W/2-.28),'brass',48,8); torus(M,4.55,.07,T(0,44,-W/2-.13),'navy',48,6)
for k in range(12):
    m=T(0,44,-W/2-.17)@Rz(k*30); b(M,0,3.75,0,.46 if k%3==0 else .26,1.3 if k%3==0 else .85,.12,'navy',.02,m)
    for j in range(1,5): b(M,0,4.28,0,.09,.34,.06,'navy',0,m@Rz(j*6))
# belfry: four corner posts, arches, bell beam, roof
for sx in (-1,1):
    for sz in (-1,1): b(M,sx*5.6,58.4,sz*5.6,2.0,11,2.0,'cream',.1)
b(M,0,52.95,0,12.6,.3,12.6,'greyd',.03); b(M,0,63.4,0,.7,.7,11.0,'wood' if 'wood' in PAL else 'woodd',.06); b(M,0,64.4,0,W+1.6,1.2,W+1.6,'cream',.12)
for a in (0,90,180,270):
    m=Ry(a)
    for s in (-1,1): tube(M,[tuple((np.array([4.5*cos(t)*s,58.6+4.6*sin(t),-5.6]))) for t in np.linspace(0,pi/2,9)],.35,7,m,(1,1),sw('cream'))
    b(M,0,54.2,-5.7,9.2,.35,.35,'iron',.05,m); [pipe(M,tuple((m@np.array([x,53,-5.7,1]))[:3]),tuple((m@np.array([x,54.2,-5.7,1]))[:3]),.09,'iron',6) for x in np.linspace(-4,4,9)]
pyr(M,0,65.0,0,W+2.6,15,'tealp' if False else 'teal'); pipe(M,(0,79.4,0),(0,84.5,0),.16,'brass',8); ball(M,0,82,0,.6,'brass',14)
M=g('TT_hour'); b(M,0,1.15,0,.52,2.9,.14,'black',.05); M.add([(-.55,2.5,-.07),(.55,2.5,-.07),(0,3.5,-.07)],[(0,0,-1)]*3,[sw('black')]*3,[(0,2,1)]); M.add([(-.55,2.5,.07),(.55,2.5,.07),(0,3.5,.07)],[(0,0,1)]*3,[sw('black')]*3,[(0,1,2)])
M=g('TT_min'); b(M,0,1.75,0,.32,4.7,.12,'black',.04); L_(M,[(.45,-.1),(.45,.1),(0,.14)],18,Rx(-90),'brass')
M=g('TT_bell'); L_(M,[(0,0),(.7,-.1),(1.15,-.7),(1.35,-2.2),(1.75,-3.3),(2.35,-4.0),(2.35,-4.25),(2.05,-4.25),(1.5,-3.2),(1.1,-2.0),(0,-.7)][::-1],30,T(),'brass'); pipe(M,(0,.2,0),(0,-4.4,0),.12,'iron',8); ball(M,0,-4.5,0,.42,'iron',14); b(M,0,.25,0,.5,.6,2.0,'woodd',.05)
# ------------------------------------------------ the small town: slab x -38..38, z 0..120, top y 0, rock down to about -15
M=g('TT_ground'); N=44
def edge(a): # rounded box outline
    c,s=cos(a),sin(a); r=1/((abs(c)/38)**6+(abs(s)/60)**6)**(1/6); return r*c,60+r*s
O=[edge(2*pi*i/N) for i in range(N)]
M.add([(0,0,60)]+[(x,0,z) for x,z in O],[(0,1,0)]*(N+1),[sw('green')]*(N+1),[(0,(i+1)%N+1,i+1) for i in range(N)])
lv=[(0,1.0,'greend'),(-1.4,1.0,'barkl'),(-5,.97,'bark'),(-9.5,.86,'barkd'),(-13,.66,'greyd'),(-15,.40,'greyd')]; jit=[[1+R.uniform(-.045,.045) for _ in range(N)] for _ in lv]; jit[0]=jit[1]=[1]*N
ring=[[(O[i][0]*k*jit[j][i],y+(0 if j<2 else R.uniform(-.8,.8)),60+(O[i][1]-60)*(k+(1-k)*.35)*jit[j][i]) for i in range(N)] for j,(y,k,c) in enumerate(lv)]
for j in range(len(lv)-1):
    for i in range(N):
        q=(i+1)%N; P=[ring[j][i],ring[j][q],ring[j+1][q],ring[j+1][i]]; n=np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0])); o=np.array([P[0][0],0,P[0][2]-60.])
        I=[(0,1,2),(0,2,3)]
        if np.dot(n,o)<0: n=-n; I=[t[::-1] for t in I]
        n=n/np.linalg.norm(n); M.add(P,[n]*4,[sw(lv[j+1][2])]*4,I)
P=ring[-1]; M.add([(0,-15.4,60)]+P,[(0,-1,0)]*(N+1),[sw('greyd')]*(N+1),[(0,i+1,(i+1)%N+1) for i in range(N)])
b(M,0,.12,60.5,9,.3,116,'asph',.02); [b(M,0,.30,6+k*6,.35,.1,3,'yellow',0) for k in range(19)]; [b(M,s*5.6,.22,60.5,2.0,.5,116,'grey',.03) for s in (-1,1)]
for z in (34,78): [b(M,s*22,.08,z,29,.2,4.6,'asph',.02) for s in (-1,1)]
H1,H2,LT,ST_=g('TT_houseA'),g('TT_houseB'),g('TT_lit'),g('TT_straps')
WC=['cream','sand' if 'sand' in PAL else 'barkl','red','white','barkl','brick' if 'brick' in PAL else 'fired','cream','grey']; RC=['navy','fired','greyd','bark','teal']; lastw=None; n=0
for s in (-1,1):
    for col,x0 in enumerate((11.6,22.2,32.2)):
        z=5.0 if col<2 else 9.0
        while z<112 - (0 if col<2 else 5):
            w=R.uniform(7.6,9.2) if col<2 else R.uniform(6.4,7.4); dz=R.uniform(7.4,9.2)
            if any(abs(z+dz/2-q)<dz/2+3.0 for q in (34,78)): z+=1.0; continue
            if s<0 and col==1 and 88<z+dz/2<106: z+=1.0; continue # room for the clock tower
            h=R.uniform(8.5,13) if col==0 else R.uniform(6,10); rh=R.uniform(3.2,4.6); c=WC[n%len(WC)] if R.random()>.0 else 0; rc=RC[int(R.integers(0,5))]; M=(H1,H2)[n%2]; zc=z+dz/2
            wall(M,s*x0,0,zc,w,h,dz,rh,c); gable(M,s*x0,h,zc,w,rh,dz,rc); b(M,s*(x0+w*.22),h+rh*.75,zc+dz*.2,1.0,2.6,1.0,'fired',.03)
            for fl in range(int(h//3.6)):
                for f in (-1,1):
                    y=2.3+fl*3.5; b(LT if R.random()<.62 else M,s*x0+f*(w/2+.04),y,zc-dz*.23,.10,1.7,1.25,'cream' if False else 'yellow' if M is None else 'glass',0); b(LT if R.random()<.62 else M,s*x0+f*(w/2+.04),y,zc+dz*.23,.10,1.7,1.25,'glass',0)
                b(LT if R.random()<.6 else M,s*x0,2.3+fl*3.5,zc-dz/2-.04,1.3,1.7,.10,'glass',0); b(LT if R.random()<.6 else M,s*x0,2.3+fl*3.5,zc+dz/2+.04,1.3,1.7,.10,'glass',0)
            if n%2==0: # strap over the roof
                a=w/2+.4; L=[(-a-.12,0),(-a-.12,h+.05),(0,h+rh+.14),(a+.12,h+.05),(a+.12,0)]; zz=zc+dz*.02
                for (xa,ya),(xb,yb) in zip(L[:-1],L[1:]): d=np.array([xb-xa,yb-ya]); l=np.hypot(*d); m=T(s*x0+(xa+xb)/2,(ya+yb)/2,zz)@Rz(np.degrees(np.arctan2(d[1],d[0]))); b(ST_,0,0,0,l,.14,.8,'orange',0,m)
            z+=dz+R.uniform(.5,1.3); n+=1
# trees along the edge and beside the street
M=g('TT_trees')
for k in range(34):
    s=1 if k%2 else -1; x,z=(s*R.uniform(16.4,17.2),R.uniform(4,116)) if k<14 else (s*R.uniform(36.2,36.8),R.uniform(16,104))
    if any(abs(z-q)<3.6 for q in (34,78)): continue
    if k<14 and False: continue
    q=R.uniform(.7,1.05); pipe(M,(x,0,z),(x,1.8*q,z),.22,'bark',6); ball(M,x,2.7*q,z,.95*q if k<14 else 1.15*q,'greend' if k%3 else 'green',8,1.25)
# tower in the small town (same shape, small)
M=g('TT_tsmall'); x,z=-22.2,97; b(M,x,11,z,6.4,22,6.4,'red',.08); b(M,x,22.3,z,7.2,.8,7.2,'cream',.06); b(M,x,26,z,6.2,7,6.2,'cream',.06); b(M,x,29.8,z,7.4,.8,7.4,'cream',.06); pyr(M,x,30.2,z,8,9,'teal')
for f in (-1,1): L_(M,[(2.5,0),(2.5,.12),(0,.12)],20,T(x+f*3.1,26,z)@Rz(-90*f),'white'); b(M,x+f*3.28,26.7,z,.08,2.0,.3,'black',0); b(M,x+f*3.28,26,z+.6,.08,.3,1.4,'black',0)
# two giant root arms that hold the slab from below, and the stem that stands in the crater (stem does not tip)
def root(M,pts,r0,r1,c,seg=12,twist=0):
    P=np.array(pts,float); k=len(P)-1; 
    def cr(t): i=min(k-1,int(t*k)); u=t*k-i; a=P[max(0,i-1)];b_=P[i];c_=P[i+1];d=P[min(k,i+2)]; return .5*((2*b_)+(-a+c_)*u+(2*a-5*b_+4*c_-d)*u*u+(-a+3*b_-3*c_+d)*u**3)
    tube(M,[cr(t) for t in np.linspace(0,1,34)],r0,seg,None,(1,1),sw(c),rad_f=lambda v:(1-v)+v*r1/r0+.07*sin(v*26+twist))
M=g('TT_roots')
for s in (-1,1):
    root(M,[(s*14,-24,-6),(s*32,-21,8),(s*46.5,-9,24),(s*45.5,3.5,38),(s*38.5,6.2,45)],5.2,2.2,'bark',14)
    for k,(dz,l) in enumerate(((-7,0),(-1,1),(5,1),(11,0))): root(M,[(s*46,-3,30+dz*.25),(s*46.2,3,36+dz*.7),(s*42.5,6.2,38+dz),(s*37,4.6,39+dz*1.12),(s*35.0,1.0,39.5+dz*1.15)],2.5,.9,'barkl' if k%2 else 'bark',10,k)
    root(M,[(s*12,-24,-2),(s*24,-23,22),(s*20,-19,48),(s*8,-17.6,66)],3.6,1.2,'barkd',10)
M=g('TT_hill'); L_(M,[(0,-19),(50,-19),(62,-17.5),(72,-20),(84,-30),(98,-46),(118,-60),(150,-70)][::-1],56,T(0,0,58)@np.diag([1,1,1.12,1]),'greend'); L_(M,[(0,-18.7),(47,-18.7),(50,-18.95)][::-1],48,T(0,0,58)@np.diag([1,1,1.12,1]),'barkd')
for k in range(46):
    a=R.uniform(0,2*pi); r=R.uniform(60,96); y=np.interp(r,[62,72,84,98],[-17.5,-20,-30,-46]); ball(M,r*cos(a),y+.4,58+1.12*r*sin(a),R.uniform(1.6,3.2),'green' if k%2 else 'greenl',8,.8)
M=g('TT_car'); b(M,0,.75,0,1.7,.8,3.7,'white',.15); b(M,0,1.35,.15,1.5,.7,2.0,'white',.15); b(M,0,1.38,.15,1.54,.45,1.7,'glass',.05); [L_(M,[(0,-.17),(.42,-.17),(.42,.17),(0,.17)],14,T(x*.8,.42,z)@Rz(90),'black') for x in (-1,1) for z in (-1.15,1.15)]
tot=0; D={}
for n_,(M,tex) in list(G.items()):
    if n_.startswith('TT_') and M.p: k=save(n_,M,tex); tot+=k; D[n_]=geo.OUT[n_]; print(n_,k,[round(x,1) for x in D[n_][0]])
print('all',tot); json.dump({n_:(v[0].tolist(),v[1].tolist(),v[2]) for n_,v in D.items()},open('ttown.json','w')); luau(['ttown.json'],'/tmp/pv/new/TiltTownProps.luau.txt')
