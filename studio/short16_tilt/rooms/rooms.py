from base import *
XW,ZB,YC,ZF=13.,26.,16.5,-14.
WALL={'back':T(0,0,ZB)@Ry(180),'left':T(XW,0,0)@Ry(-90),'right':T(-XW,0,0)@Ry(90)}
CORN=[(0,-1.0),(.12,-1.0),(.12,-.84),(.26,-.78),(.30,-.62),(.55,-.40),(.80,-.28),(.86,-.24),(.86,-.12),(1.0,-.08),(1.0,0)]
class Room:
    # window (x0,x1,y0,y1) on the back wall, local x = -X
    def __init__(s,p,paper,win,dado=3.4,panel='board'):
        s.p=p; s.paper=paper; s.dado=dado; s.win=win
        # local length of the walls: back -13..13 ; left: local x = z ; right: local x = -z
        for w,a,c in (('back',-XW-1,XW+1),('left',ZF,ZB+0),('right',-ZB,-ZF)):
            hole=win if w=='back' else None
            segs=[(a,c,dado,YC+1)] if not hole else [(a,hole[0],dado,YC+1),(hole[1],c,dado,YC+1),(hole[0],hole[1],hole[3],YC+1)]+([(hole[0],hole[1],dado,hole[2])] if hole[2]>dado+.3 else [])
            for q in segs: s.pap(w,*q)
            lo=[(a,c)] if not hole or hole[2]>=dado else [(a,hole[0]),(hole[1],c)]
            for x0,x1 in lo:
                s.w(w,x0,x1,0,dado,-1,.08,0); s.w(w,x0,x1,0,.8,.08,.28); s.w(w,x0,x1,dado,dado+.16,-.2,.36,.05); s.w(w,x0,x1,dado-.24,dado,.0,.20,.05)
                if panel=='board':
                    n=int((x1-x0)/.92); 
                    for k in range(1,n): x=x0+k*(x1-x0)/n; s.w(w,x-.05,x+.05,.8,dado-.24,.06,.14,.03)
                else:
                    n=max(1,round((x1-x0)/3.6)); d=(x1-x0)/n
                    for k in range(n):
                        A,B=x0+k*d+.36,x0+(k+1)*d-.36; y0,y1=1.25,dado-.6
                        for q in ((A,B,y0,y0+.14),(A,B,y1-.14,y1),(A,A+.14,y0,y1),(B-.14,B,y0,y1)): s.w(w,*q,.06,.18,.04)
            M=g(p+'_'+w+'_wh','sh_white'); extr(M,[(q[0],YC+q[1]) for q in CORN],c-a,WALL[w]@T(a,0,0)@np.array([[0,0,1,0],[0,1,0,0],[1,0,0,0],[0,0,0,1.]]))
        x0,x1,y0,y1=win
        for A,B,C,D,d0,d1 in ((x0-.8,x0,y0,y1+.05,-1,.26),(x1,x1+.8,y0,y1+.05,-1,.26),(x0-.8,x1+.8,y1,y1+.8,-1,.26),(x0-1.0,x1+1.0,y1+.8,y1+1.0,-.2,.5),(x0-.95,x1+.95,y0-.3,y0,-.7,.85),(x0-.7,x1+.7,y0-.6,y0-.3,.0,.45)): s.w('back',A,B,C,D,d0,d1,.06)
        M=g(p+'_back_wh','sh_white'); W=WALL['back']; cx,cy=(x0+x1)/2,(y0+y1)/2
        for (X,Y,ww,hh) in ((cx,y0+.2,x1-x0,.4),(cx,y1-.2,x1-x0,.4),(x0+.2,cy,.4,y1-y0),(x1-.2,cy,.4,y1-y0),(cx,cy,.3,y1-y0-.7),(cx,cy+.1,x1-x0-.7,.24)): box(M,(ww,hh,.34 if ww>.35 and hh>.35 else .24),W@T(X,Y,-.5),.125,.04,grain=1 if hh>ww else 0)
        # floor boards and ceiling
        M=g(p+'_floor','sh_wood')
        r=np.random.default_rng(5)
        for k in range(26):
            X0=-XW+k; z=ZF; 
            while z<ZB:
                l=min(r.uniform(7,13),ZB-z); u0,v0=r.uniform(0,1,2); quad(M,[(X0+.03,0,z+.03),(X0+.97,0,z+.03),(X0+.97,0,z+l-.03),(X0+.03,0,z+l-.03)],(0,1,0),[(v0,u0),(v0,u0+1/6),(v0+l/6,u0+1/6),(v0+l/6,u0)]); z+=l
        b(g(p+'_pal'),0,-.09,(ZF+ZB)/2,26,.12,ZB-ZF,'woodd',0)
        M=g(p+'_ceil','sh_plaster'); quad(M,[(-XW-1,YC,ZF),(XW+1,YC,ZF),(XW+1,YC,ZB+1),(-XW-1,YC,ZB+1)],(0,-1,0),[(-1.1,-1.1),(1.1,-1.1),(1.1,2.2),(-1.1,2.2)])
    def pap(s,w,x0,x1,y0,y1): u=1/7.2; box(g(s.p+'_'+w+'_pap',s.paper),(x1-x0,y1-y0,1),WALL[w]@T((x0+x1)/2,(y0+y1)/2,-.5),u,0,uvoff=((x0+x1)/2*u,(y0+y1)/2*u))
    def w(s,w,x0,x1,y0,y1,d0,d1,bev=.04): r=np.random.default_rng(int(abs(x0*31+y0*17+d1*7)*10)+1); box(g(s.p+'_'+w+'_wh','sh_white'),(x1-x0,y1-y0,d1-d0),WALL[w]@T((x0+x1)/2,(y0+y1)/2,(d0+d1)/2),.125,bev,grain=1 if y1-y0>x1-x0 else 0,uvoff=tuple(r.random(2)))
    def curtain(s,x0,x1,sgn,yt=None,yb=.3,yk=6.0,tex='sh_cloth'): # x in room X. sgn -1: gathers to -X side
        yt=yt or s.win[3]+1.1; M=g(s.p+'_back_curt',tex); z0=ZB-1.05
        def f(u,v):
            y=yt+(yb-yt)*v; tk=np.exp(-((y-yk)/2.0)**2)*.6; w=(x1-x0)*(1-tk); X=x0+w*u if sgn<0 else x1-w*u
            a=u*2*pi*4.5; amp=.30*(1-.45*tk)*(1+.15*sin(y*.9)); return (X+.08*sin(a*2+y*.3),y,z0-amp*sin(a+.35*sin(y*.55))-.1*v)
        surf(M,f,48,28,None,(1.8,3.6)); surf(M,lambda u,v:np.array(f(u,v))+[0,0,.06],48,28,None,(1.8,3.6),flip=True)
        q=g(s.p+'_back_pal'); wk=(x1-x0)*.4; cx=(x0+wk/2) if sgn<0 else (x1-wk/2); tube(q,[(cx+(wk/2+.12)*cos(t),yk+.08*sin(2*t),z0+.52*sin(t)) for t in np.linspace(0,2*pi,21)],.10,8,None,(1,1),sw('rope'))
    def rod(s,x0,x1): y=s.win[3]+1.3; q=g(s.p+'_back_pal'); pipe(q,(x0,y,ZB-1.05),(x1,y,ZB-1.05),.13,'brass',10); [ball(q,x,y,ZB-1.05,.26,'brass',12) for x in (x0,x1)]; [b(q,x,y,ZB-.55,.16,.16,1.1,'brass') for x in (x0+.4,x1-.4)]
FR=[]
def frame(p,side,x,y,w,h,pic,c=None):
    M=g(p+'_'+side+'_wd','sh_wood') if c is None else g(p+'_'+side+'_pal'); k=dict(uv=1/6) if c is None else dict(sw=sw(c)); q=.18
    for (cx,cy,ww,hh,gr) in ((0,h/2+q/2,w+2*q,q,0),(0,-h/2-q/2,w+2*q,q,0),(-w/2-q/2,0,q,h,1),(w/2+q/2,0,q,h,1)): box(M,(ww,hh,.16),WALL[side]@T(x+cx,y+cy,.08),bev=.04,grain=gr,**k)
    FR.append((p,side,WALL[side]@T(x,y,.05),w,h,pic))
def books(M,x,y,z,L,seed,axis=0,h=1.35):
    r=np.random.default_rng(seed); t=0; C=['redd','navy','green','plum','brassd','teal','paper','orange','grey','woodd']
    while t<L:
        w=r.uniform(.16,.34); H=h*r.uniform(.75,1); d=r.uniform(.8,1.0); c=C[r.integers(len(C))]
        if axis==0: b(M,x+t+w/2,y+H/2,z,w-.02,H,d,c,.02)
        else: b(M,x,y+H/2,z+t+w/2,d,H,w-.02,c,.02)
        t+=w
def shelf(p,side,x0,x1,z,depth,levels): pass
def rug(n,R,cx,cz,rings): # flat round rug, thickness .12, rings = [(radius, colour)]
    M=g(n); L_(M,[(R,.0),(R+.04,.05),(R,.12)],64,T(cx,0,cz),rings[0][1]); rr=[r for r,_ in rings]+[0]
    for k,(r,c) in enumerate(rings): L_(M,[(r,.12),(rr[k+1],.12)],64,T(cx,0,cz),c)
def star5(M,m,r,t,c):
    P=[(r*(1 if k%2==0 else .45)*sin(k*pi/5),r*(1 if k%2==0 else .45)*cos(k*pi/5)) for k in range(10)]
    for z,n in ((t/2,1),(-t/2,-1)): M.add([(0,0,z+n*t*.5)]+[(x,y,z) for x,y in P],[(0,0,n)]*11,[sw(c)]*11,[(0,1+(k+1)%10,1+k) if n>0 else (0,1+k,1+(k+1)%10) for k in range(10)],m)
def rocket(M,m,s=1.,c1='white',c2='rockr'):
    m=m@np.diag([s,s,s,1.]); L_(M,[(.18,0),(.34,.05),(.46,.6),(.50,1.1),(.42,1.7)],18,m,c1); L_(M,[(.42,1.7),(.30,2.1),(.12,2.45),(0,2.6)],18,m,c2); L_(M,[(.505,1.0),(.515,1.08),(.505,1.16)],18,m,c2); L_(M,[(.16,-.22),(.26,-.18),(.18,0)],14,m,'greyd')
    for a in (0,120,240): 
        q=m@Ry(a); P=[(.40,.0),(.95,-.35),(.95,.15),(.46,.95)]; 
        for z,n in ((.05,1),(-.05,-1)): M.add([(x,y,z) for x,y in P],[(0,0,n)]*4,[sw(c2)]*4,[(0,1,2),(0,2,3)] if n>0 else [(0,2,1),(0,3,2)],q)
        for i in range(4): A,B=P[i],P[(i+1)%4]; n=np.array([B[1]-A[1],A[0]-B[0],0]); M.add([(A[0],A[1],-.05),(B[0],B[1],-.05),(B[0],B[1],.05),(A[0],A[1],.05)],[n]*4,[sw(c2)]*4,[(0,1,2),(0,2,3)],q)
    L_(M,[(.0,.03),(.15,.03),(.20,0),(.20,-.03)],16,m@T(0,1.35,-.475)@Rx(-90),'glass'); L_(M,[(.20,.0),(.25,.03),(.25,-.05)],16,m@T(0,1.35,-.475)@Rx(-90),'greyd')
def table_lamp(p,x,y,z,c,shade):
    q=g(p+'_pal'); L_(q,[(0,0),(.40,0),(.40,.08),(.18,.18),(.40,.6),(.46,.9),(.34,1.25),(.10,1.5),(.05,1.6),(.05,2.0)],18,T(x,y,z),c); lathe(g(p+'_shade','sh_cloth'),[(.95,0),(.97,.05),(.62,1.4),(.60,1.4),(.92,.02)],22,T(x,y+1.65,z),(4,1))
def leafy(M,x,y,z,n,L,seed):
    r=np.random.default_rng(seed)
    for k in range(n):
        a=r.uniform(0,2*pi); el=r.uniform(.3,1.25); l=L*r.uniform(.6,1); w=l*.17; dr=r.uniform(.5,1.1); d=np.array([cos(a),0,sin(a)]); sd=np.array([-sin(a),0,cos(a)])
        def f(u,v): q=v*l; h=q*sin(el)-dr*q*q/l*.55; o=q*cos(el*.8); wdt=w*sin(pi*min(1,.06+v*.94))**.8; return np.array([x,y+h,z])+d*o+sd*(2*u-1)*wdt
        for fl in (False,True): surf(M,f,2,6,None,sw=sw(('green','greend','leafd')[k%3]),flip=fl)
def pot(M,x,y,z,s,c): L_(M,[(0,0),(.5*s,0),(.72*s,.85*s),(.82*s,.9*s),(.82*s,1.08*s),(.68*s,1.08*s),(.66*s,.94*s),(0,.94*s)],18,T(x,y,z),c)
# ==================================================== Sam's bedroom: BA
R=Room('BA','sr_stars',(-4.4,4.4,4.6,13.0),3.4,'board'); R.curtain(4.1,7.3,1); R.curtain(-7.3,-4.1,-1); R.rod(-7.8,7.8)
P=g('BA_pal'); W=g('BA_wd','sh_wood')
# loft bed at the left wall (+X), desk below
for z in (12.2,24.6):
    for x in (6.9,12.6): wd(W,x,5.6,z,.5,11.2,.5,1,.06)
wd(W,9.75,8.0,18.4,6.2,.4,12.8,2); wd(W,6.95,10.2,18.4,.3,.5,12.2,2); wd(W,6.95,9.2,18.4,.24,.4,12.2,2); [wd(W,9.75,y,12.2,5.4,.5,.3,0) for y in (9.2,10.2)]
b(P,9.75,8.65,18.4,5.5,.9,12.0,'sheet',.25); b(P,9.6,9.1,16.6,5.7,.7,7.6,'blanket',.28); b(P,9.8,9.45,23.0,4.2,.7,1.9,'pillow',.3)
for k in range(8): wd(W,6.6,.9+k*1.05,13.4,.3,.22,1.9,2)
for z in (12.45,14.35): wd(W,6.6,4.4,z,.3,8.8,.26,1)
wd(W,10.6,4.2,18.6,4.0,.26,10.4,2); wd(W,10.9,2.1,23.6,3.2,4.0,.3,1); wd(W,10.9,2.1,14.2,3.2,4.0,.3,1); books(P,11.8,4.33,18.4,3.6,4,2); b(P,11.0,4.46,16.4,1.5,.10,1.1,'paper',.02,None); L_(P,[(0,0),(.3,0),(.34,.7),(.28,.7),(.26,.08),(0,.08)],14,T(10.0,4.33,15.2),'orange')
for k in range(5): pipe(P,(10.0+.05*cos(k*1.3),4.5,15.2+.05*sin(k*1.3)),(10.0+.22*cos(k*1.3),5.5,15.2+.22*sin(k*1.3)),.045,('yellow','red','blue','green','pink')[k])
# right wall (-X): shelf with toys, night light, books
for x in (-12.7,-10.5):
    for z in (9.4,20.6): wd(W,x,3.6,z,.2,7.2,.2,1,.03)
for y in (.5,2.8,5.1,7.2): wd(W,-11.6,y,15,2.5,.2,11.6,2,.03)
wd(W,-12.75,3.8,15,.12,7.2,11.4,2,.02); wd(W,-11.6,3.8,15,2.3,6.6,.2,1,.03)
books(P,-11.7,.6,9.7,4.6,2,1,1.6); books(P,-11.7,2.9,15.4,4.7,8,1,1.6); books(P,-11.7,5.2,9.8,2.6,12,1,1.4)
rocket(P,T(-11.4,3.12,11.4),.72,'white','rockr'); b(P,-11.4,3.35,13.4,1.5,.9,1.5,'teal',.1); b(P,-11.4,3.95,13.5,1.1,.4,1.0,'yellow',.08); ball(P,-11.3,1.15,16.8,.55,'orange'); b(P,-11.4,1.1,18.9,1.6,1.0,2.4,'bagB',.15)
ball(P,-11.5,5.75,14.0,.48,'saturn'); torus(P,.78,.06,T(-11.5,5.75,14.0)@Rx(70)@Ry(10),'ring',24,6); L_(P,[(0,0),(.4,0),(.35,.1),(.06,.16),(.06,.3)],12,T(-11.5,5.2,14),'greyd')
b(P,-11.4,5.65,17.0,1.3,.9,1.0,'red',.08); [L_(P,[(.0,-.06),(.24,-.06),(.24,.06),(0,.06)],12,T(-11.4+a*.68,5.42,17.0+c*.3)@Rz(90),'black') for a in (-1,1) for c in (-1,1)]
rocket(P,T(-11.5,7.32,18.4),1.0,'cream','blue'); b(P,-11.6,7.75,15.6,1.6,.9,2.2,'wood',.08); ball(P,-11.5,7.95,11.6,.62,'earth',18); 
# night light: a moon on a foot (glows, own part in the code at -11.4, 6.0, 19.4)
L_(P,[(0,0),(.5,0),(.5,.12),(.15,.2),(.12,.4)],14,T(-11.3,5.2,19.4),'white')
# things on the floor along the walls: school bag, ball, toy box, plant
b(P,-9.4,1.0,23.4,2.2,1.8,1.2,'bagA',.3); b(P,-9.4,.75,22.6,1.6,1.0,.5,'bagAl',.18); wd(W,-5.6,1.0,24.4,3.6,2.0,1.8,0,.08); wd(W,-5.6,2.1,24.4,3.8,.24,2.0,0,.08); b(P,-5.6,1.2,23.45,.5,.4,.1,'brass',.03)
pot(P,5.3,0,24.2,.95,'teal'); leafy(P,5.3,1.0,24.2,26,2.6,3); ball(P,8.9,.7,9.6,.7,'red',20); L_(P,[(.702,-.1),(.712,0),(.702,.1)],20,T(8.9,.7,9.6)@Rz(20),'white')
# hanging: planets and rockets on strings
for x,y,z,r,c in ((-6.6,12.2,17.5,.72,'mars'),(-3.0,13.6,20.0,.5,'moon'),(3.2,13.9,19.0,.62,'earth'),(-8.4,13.7,11.8,.95,'saturn')): ball(P,x,y,z,r,c,20); pipe(P,(x,y+r,z),(x,YC,z),.018,'paper',5)
torus(P,1.55,.10,T(-8.4,13.7,11.8)@Rx(68)@Ry(14),'ring',32,6)
rocket(P,T(.1,11.6,16.6)@Rz(-38)@Rx(10),.95,'white','rockr'); pipe(P,(.8,12.7,16.6),(.8,YC,16.6),.018,'paper',5)
for k in range(9): a=k*40; star5(P,T(1.0+3.4*cos(rad(a))*(1+.3*(k%2)),YC-.06,14+3.4*sin(rad(a))*(1+.25*(k%3)))@Rx(90),.34,.05,'greenl')
frame('BA','right',-5.5,10.4,3.0,3.8,'photo3'); frame('BA','left',4.5,9.6,3.2,2.4,'photo1'); frame('BA','back',-9.6,10.6,2.6,3.4,'photo0','bagAl')
rug('BA_rug',6.6,0,13.4,[(6.6,'navy'),(6.1,'yellow'),(5.95,'navy'),(4.6,'blue'),(3.0,'navy'),(2.86,'yellow'),(2.7,'blue')])
r=np.random.default_rng(9)
for k in range(16): a=k*22.5; star5(g('BA_rug'),T(5.3*cos(rad(a)),.125,13.4+5.3*sin(rad(a)))@Rx(-90)@Rz(a*3),.30 if k%2 else .18,.012,'yellow')
# alarm clock on a small crate between the bags; origin = middle of its foot, face to -Z
M=g('BA_own_clock'); L_(M,[(0,0),(.1,0)],8,T(),'black'); b(M,0,.62,0,2.5,1.24,1.0,'black',.16); b(M,0,.64,-.48,2.2,.86,.08,'greyd',.03); [L_(M,[(0,0),(.2,0),(.2,.12),(0,.14)],12,T(x,1.24,0),'red' if x==0 else 'grey') for x in (-.7,0,.7)]
M=g('BA_own_crate','sh_wood'); [wd(M,0,y,z,2.9,.42,.12,0,.03) for y in (.25,.78,1.31) for z in (-.95,.95)]; [wd(M,x,y,0,.12,.42,1.78,2,.03) for y in (.25,.78,1.31) for x in (-1.38,1.38)]; [wd(M,0,1.58,-.8+k*.4,2.9,.1,.36,0,.02) for k in range(5)]
# sleeping bag: origin = its floor middle at the opening, foot end towards -Z, quilted, open at the top. A blue, B green
def bag(n,c1,c2):
    M=g(n); Lb=5.0; hw,ht=1.62,.86
    def shell(off,flip,c,v0=0,v1=1):
        def f(u,v):
            vv=v0+(v1-v0)*v; z=.55-Lb*vv; e=min(1,(1-vv)*4.2)**.42; q=.05*abs(sin(vv*pi*9)) if off>0 else 0; a=2*pi*u; w=(hw-.14*vv)*max(e,.02)+off*.5+q; h=(ht-.10*vv)*max(e,.02)+off*.5+q
            cx,sy=cos(a),sin(a); x=w*np.sign(cx)*abs(cx)**.72; y=h*np.sign(sy)*abs(sy)**.8; return (x,max(.03,ht+.02+y),z)
        surf(M,f,40,60,None,sw=sw(c),closeu=True,flip=flip)
    shell(.12,True,c1); shell(-.02,False,'lining')
    tube(M,[((hw+.05)*np.sign(cos(a))*abs(cos(a))**.72,max(.10,ht+.02+(ht+.03)*np.sign(sin(a))*abs(sin(a))**.8),.55) for a in np.linspace(0,2*pi,41)],.10,8,None,(1,1),sw(c2))
    for k in range(1,9): pass
    b(M,1.66,.95,-1.6,.07,.09,3.6,'brass',.02)
bag('BA_own_bagA','bagA','bagAl'); bag('BA_own_bagB','bagB','bagBl')
M=g('BA_own_pillow'); 
def pil(u,v): a=2*pi*u; t=(v-.5)*pi; return (1.75*np.sign(cos(t)*cos(a))*abs(cos(t)*cos(a))**.6,.42+.42*np.sign(sin(t))*abs(sin(t))**.9,1.0*np.sign(cos(t)*sin(a))*abs(cos(t)*sin(a))**.6)
surf(M,pil,32,16,None,sw=sw('pillow'),closeu=True,flip=True)
# flashlight: along +Y, hand at the origin, lamp end up
M=g('BA_own_torch'); L_(M,[(0,-.62),(.17,-.6),(.19,-.5),(.17,.35),(.20,.5),(.31,.75),(.33,1.05),(.27,1.05),(.2,.8)],16,T(),'red'); L_(M,[(.335,.86),(.35,.92),(.335,.98)],16,T(),'black'); b(M,0,.1,-.19,.12,.3,.08,'black',.02)
# ==================================================== the hero's living room: BL
R=Room('BL','sr_stripe',(3.0,10.4,4.4,13.0),3.4,'panel'); R.curtain(-2.9,-.1,1,tex='sh_cloth'); R.curtain(-12.7,-10.2,-1); R.rod(-13,.4)
P=g('BL_pal'); W=g('BL_wd','sh_wood')
# fireplace left behind, sofa right, side table with lamp, shelf, plants
for x in (3.4,8.6): wh(g('BL_wh','sh_white'),x,3.1,25.2,.9,6.2,1.6,1,.08)
wh(g('BL_wh','sh_white'),6.0,5.9,25.2,6.1,1.0,1.6,0,.08); wh(g('BL_wh','sh_white'),6.0,6.55,25.0,7.0,.3,2.2,0,.06)
b(P,6.0,2.7,25.9,4.4,5.4,.2,'black',0); [b(P,3.95+.35*(k%2)+0*k,.3+k*.62,25.1,.3,.55,1.4,'brick',.05) for k in range(8)]; [b(P,8.05-.35*(k%2),.3+k*.62,25.1,.3,.55,1.4,'brick',.05) for k in range(8)]; b(P,6.0,.12,24.0,6.6,.24,2.6,'stoned',.06)
for k in range(4): L_(P,[(0,-1.3),(.26,-1.3),(.28,0),(.26,1.3),(0,1.3)],10,T(6.0+.1*k,.5+.45*(k//2)+.0,25.0+(k%2)*.5)@Rz(90)@Rx(k*8),'bark')
for x,c,h in ((3.3,'teal',1.4),(4.3,'brass',.9),(7.6,'plum',1.1),(8.8,'cream',1.5)): L_(P,[(0,0),(.3*h,0),(.42*h,.35*h),(.2*h,.8*h),(.26*h,h),(.18*h,h),(0,.7*h)],14,T(x,6.7,25.0),c)
b(P,5.9,7.4,25.0,1.4,1.4,.5,'wood',.1); L_(P,[(0,0),(.5,0),(.5,.06),(0,.07)],20,T(5.9,7.45,24.74)@Rx(-90),'paper'); b(P,5.9,7.62,24.65,.05,.36,.03,'black',.0); b(P,6.03,7.45,24.65,.28,.05,.03,'black',.0)
def sofa(x,z,L):
    b(P,x,1.0,z,3.4,1.2,L,'sofa',.22); b(P,x-1.4,2.7,z,1.0,3.0,L,'sofa',.35); [b(P,x+.1,2.2,z+s*(L/2-.6),3.4,1.8,1.2,'sofa',.35) for s in (-1,1)]; n=2; [b(P,x+.3,1.85,z+(k-.5)*(L-2.5)/2,2.8,.8,(L-2.6)/2,'sofal',.25) for k in range(n)]; b(P,x-.55,2.9,z-1.6,.6,1.5,1.5,'yellow',.3,None); b(P,x-.55,2.9,z+1.7,.6,1.5,1.5,'teal',.3)
sofa(-11.2,15.5,9.5)
wd(W,-11.4,1.3,22.4,2.4,2.6,2.4,0,.08); table_lamp('BL',-11.4,2.6,22.4,'teal',1)
for y in (.3,2.9,5.5,8.1,10.6): wd(W,11.8,y,17.5,2.2,.22,7.0,2,.03)
for z in (14.0,21.0): wd(W,11.8,5.4,z,2.2,10.8,.24,1,.04)
wd(W,12.8,5.4,17.5,.12,10.6,7.0,2,.02); books(P,11.9,.42,14.3,3.6,21,1,1.9); books(P,11.9,3.02,16.6,4.0,22,1,1.9); books(P,11.9,5.62,14.3,3.2,23,1,1.9); books(P,11.9,8.22,17.4,3.2,24,1,1.8)
pot(P,11.7,3.0,15.3,.6,'orange'); leafy(P,11.7,3.6,15.3,14,1.3,5); ball(P,11.7,6.2,19.2,.6,'earth'); b(P,11.7,1.0,19.6,1.4,1.2,1.8,'redd',.08); L_(P,[(0,0),(.4,0),(.55,.6),(.3,1.2),(.36,1.4),(0,1.3)],14,T(11.7,8.2,15.4),'plum'); b(P,11.6,11.3,17.5,1.6,1.2,2.6,'bagAl',.1)
pot(P,-1.5,0,24.3,1.1,'orange'); leafy(P,-1.5,1.1,24.3,30,3.2,6)
frame('BL','back',-6.0,11.6,4.2,3.0,'photo1'); frame('BL','left',12.6,12.0,0.9,1.2,'photo2'); frame('BL','right',-20.5,10.6,2.2,2.8,'photo0'); frame('BL','right',-15.5,11.0,4.0,2.8,'photo3'); frame('BL','right',-10.5,10.6,2.2,2.8,'photo2'); frame('BL','left',5.5,10.2,3.0,3.8,'photo0')
quadM=g('BL_rug','sh_carpet'); x0,x1,z0,z1=-7,7,5,21; quad(quadM,[(x0,.12,z0),(x1,.12,z0),(x1,.12,z1),(x0,.12,z1)],(0,1,0),[(0,0),(1,0),(1,1),(0,1)]); [quad(quadM,q,n,[(.01,.01)]*4) for q,n in (([(x0,.12,z0),(x1,.12,z0),(x1,0,z0),(x0,0,z0)],(0,0,-1)),([(x0,.12,z0),(x0,.12,z1),(x0,0,z1),(x0,0,z0)],(-1,0,0)),([(x1,.12,z0),(x1,.12,z1),(x1,0,z1),(x1,0,z0)],(1,0,0)))]
# birthday table: 9 wide, 4.6 deep, top at 3.3, with a cloth that hangs in folds
TZ=12.5; M=g('BL_cloth','sh_cloth')
def edge(u): 
    s=u*4; k=int(min(s,3.9999)); t=s-k; a,c=4.6,2.35; Pn=[(-a,-c),(a,-c),(a,c),(-a,c),(-a,-c)]; p=np.array(Pn[k])*(1-t)+np.array(Pn[k+1])*t; n=[(0,-1),(1,0),(0,1),(-1,0)][k]; return p,np.array(n)
def cl(u,v): p,n=edge(u); y=3.32-1.55*v; o=.05+(.16*sin(u*2*pi*17)+.10)*v; return (p[0]+n[0]*o,y,TZ+p[1]+n[1]*o)
surf(M,cl,160,8,None,(9,.6),flip=False,closeu=True); surf(M,cl,160,8,None,(9,.6),flip=True,closeu=True); quad(M,[(-4.65,3.32,TZ-2.4),(4.65,3.32,TZ-2.4),(4.65,3.32,TZ+2.4),(-4.65,3.32,TZ+2.4)],(0,1,0),[(0,0),(3,0),(3,1.6),(0,1.6)])
for x in (-4.0,4.0):
    for z in (-1.8,1.8): wd(W,x,1.6,TZ+z,.4,3.1,.4,1,.05)
wd(W,0,3.12,TZ,8.9,.3,4.4,0,.03)
# cake left, plates, cups, juice, hats
cx,cz,cy=3.2,TZ-.2,3.33; L_(P,[(0,0),(.4,0),(.3,.1),(.14,.3),(.14,.6),(1.15,.72),(1.2,.8),(0,.8)],26,T(cx,cy,cz),'white'); L_(P,[(1.0,.8),(1.02,.85),(1.02,1.55),(.96,1.62),(0,1.62)],30,T(cx,cy,cz),'cake'); L_(P,[(1.03,.8),(1.09,.86),(1.03,.94)],30,T(cx,cy,cz),'choc'); L_(P,[(1.03,1.3),(1.06,1.45),(1.03,1.63),(.9,1.68),(0,1.68)],30,T(cx,cy,cz),'choc')
for k in range(12): a=k*30; ball(P,cx+.82*cos(rad(a)),cy+1.72,cz+.82*sin(rad(a)),.11,'pink' if k%2 else 'cream',8)
for k in range(5): a=k*72+20; L_(P,[(.045,0),(.045,.55),(0,.56)],8,T(cx+.42*cos(rad(a)),cy+1.68,cz+.42*sin(rad(a))),('ball1','ball2','ball3','ball4','pink')[k])
for x,z in ((-3.4,-1.3),(1.6,-1.6),(-3.3,1.4),(3.8,1.5)): L_(P,[(0,0),(.4,0),(.62,.07),(.60,.09),(.38,.03),(0,.03)],20,T(x,3.33,TZ+z),'ball3' if x<0 else 'ball2')
for x,z,c in ((-2.4,-1.7,'ball1'),(.95,-1.95,'ball4'),(-2.2,1.5,'ball2')): L_(P,[(0,0),(.17,0),(.23,.55),(.21,.55),(.16,.05),(0,.05)],14,T(x,3.33,TZ+z),c)
for x,z,c in ((-3.7,.2,'ball2'),(4.0,-1.4,'ball1')): L_(P,[(.42,0),(0,1.15)],18,T(x,3.33,TZ+z),c); ball(P,x,3.33+1.18,TZ+z,.13,'white',8); [L_(P,[(.42*(1-h)+.012,h*1.15-.03),(.42*(1-h)-.01+.02,h*1.15+.03)],18,T(x,3.33,TZ+z),'white') for h in (.12,.45)]
# balloons in two bunches, strings to the chair back / shelf
for x,z,s in ((7.6,18.6,1),(-7.4,19.4,2)):
    for k,(dx,dy,dz,c) in enumerate(((-.9,0,0,'ball1'),(.8,.5,.2,'ball2'),(0,1.7,-.2,'ball3'),(.1,.2,-1.0,'ball4'))): 
        X,Y,Z=x+dx,10.6+dy,z+dz; L_(P,[(1.0*sin(t)*(1-.10*cos(t)*-1),-1.2*cos(t)) for t in np.linspace(.12,pi,14)],20,T(X,Y,Z),c); L_(P,[(.12,-1.32),(.06,-1.2)],8,T(X,Y,Z),c); tube(P,[(X,Y-1.25,Z),((X+x)/2+.1,7.0,(Z+z)/2),(x,4.0,z)],.02,5,None,(1,1),sw('paper'))
    L_(P,[(0,0),(.4,0),(.35,.4),(.1,.5)],12,T(x,0,z),'brass'); pipe(P,(x,.4,z),(x,4.0,z),.02,'paper',5)
# the big present: box, ribbon, bow, lid corner that is lifted. origin = middle of its bottom, front to -Z. 3.4 wide, 2.7 high, 2.6 deep
M=g('BL_own_gift','sr_gift'); box(M,(3.4,2.7,2.6),T(0,1.35,0),.22,.06)
M=g('BL_own_ribbon'); [b(M,0,1.35,s*1.315,.42,2.72,.03,'ribbon',.0) for s in (-1,1)]; [b(M,s*1.715,1.35,0,.03,2.72,.42,'ribbon',.0) for s in (-1,1)]; b(M,0,2.715,0,.42,.03,2.64,'ribbon',0); b(M,0,2.72,0,3.44,.03,.42,'ribbon',0)
for s in (-1,1):
    def loop(u,v): t=u*2*pi; r=.62*(1-cos(t))/2; return (s*(r*1.55+.05),2.80+.52*sin(t)*(.35+r),(v-.5)*.46*(1+.2*r))
    for fl in (False,True): surf(M,loop,20,2,T()@Ry(12*s),sw=sw('ribbon'),flip=fl)
    def tail(u,v): return (s*(.1+1.05*v),2.80+.10*sin(v*5)-.02*v,.18+.55*v+(u-.5)*.38)
    for fl in (False,True): surf(M,tail,2,8,None,sw=sw('ribbon'),flip=fl)
ball(M,0,2.86,0,.22,'ribbon',12)
# ==================================================== hero's bedroom at night: BH
R=Room('BH','sr_leaf',(3.6,10.4,4.8,13.2),3.4,'panel'); R.curtain(-3.6,-1.0,1); R.curtain(-12.8,-10.2,-1); R.rod(-13,-.6)
P=g('BH_pal'); W=g('BH_wd','sh_wood')
# bed: head at the back wall, x 2.4. mattress top 2.75
BX=2.2
wd(W,BX,3.4,25.6,7.0,6.8,.5,1,.1); wd(W,BX,6.95,25.55,7.4,.4,.8,0,.1); [wd(W,BX+s*3.25,3.7,25.5,.6,7.4,.8,1,.1) for s in (-1,1)]
wd(W,BX,2.0,11.9,7.0,3.2,.5,0,.1); wd(W,BX,3.7,11.9,7.4,.34,.7,0,.08); [wd(W,BX+s*3.25,2.0,11.9,.6,4.0,.7,1,.1) for s in (-1,1)]; [wd(W,BX+s*3.3,1.5,18.7,.3,1.0,13.2,2,.06) for s in (-1,1)]
b(P,BX,2.1,18.8,6.2,1.3,13.0,'sheet',.3); 
def blk(u,v): # the blanket: soft mound over the body, hangs at the sides. u across, v from the chin (z 20.6) to the feet (z 12.4)
    x=(u-.5)*2; z=19.35-6.95*v; e=abs(x); top=2.80+1.50*np.exp(-(x*3.3/2.15)**6)*(1-.82*(lambda q:q*q*(3-2*q))(min(1,max(0,(v-.50)/.3)))); fold=.05*sin(x*9+v*7)+.04*sin(v*23+x*4)
    X=x*3.3; y=top+fold
    if e>.93: y=2.8-(e-.93)/.07*1.5; X=np.sign(x)*(3.3+.05+.06*sin(v*40))
    return (BX+X,y,z)
M=g('BH_blanket','sh_cloth'); surf(M,blk,56,44,None,(2.4,3.0),flip=True); surf(M,blk,56,44,None,(2.4,3.0),flip=False)
def roll(u,v): a=2*pi*u; x=(v-.5)*2; top=2.86+1.46*np.exp(-(x*3.2/2.15)**6); return (BX+x*3.28,top+.06+.13*sin(a),19.45+.26*cos(a))
surf(P,roll,12,40,None,sw=sw('sheet'),closeu=True); surf(P,roll,12,40,None,sw=sw('sheet'),closeu=True,flip=True)
def pil2(u,v): a=2*pi*u; t=(v-.5)*pi; return (BX+2.15*np.sign(cos(t)*cos(a))*abs(cos(t)*cos(a))**.6,3.35+.62*np.sign(sin(t))*abs(sin(t))**.9+.35*(np.sign(cos(t)*sin(a))*abs(cos(t)*sin(a))**.6),23.7+1.35*np.sign(cos(t)*sin(a))*abs(cos(t)*sin(a))**.6)
surf(P,pil2,36,18,None,sw=sw('pillow'),closeu=True,flip=True)
# bedside table with lamp (off), glass, book; desk right of the window; shelf left wall; rug; slippers
wd(W,7.6,1.5,23.6,2.8,3.0,2.8,0,.08); wd(W,7.6,3.1,23.6,3.1,.2,3.1,0,.05); b(P,7.6,2.0,22.15,.6,.14,.12,'brass',.03); table_lamp('BH',8.0,3.2,24.0,'orange',1); L_(P,[(0,0),(.22,0),(.26,.7),(.23,.7),(.2,.06),(0,.06)],14,T(6.8,3.2,22.9),'glass'); b(P,7.9,3.32,22.6,1.0,.2,.75,'redd',.03)
wd(W,-10.6,4.0,18.4,4.2,.28,9.0,2,.05); wd(W,-10.8,1.9,22.6,3.8,3.8,.3,1); wd(W,-10.8,1.9,14.2,3.8,3.8,.3,1); books(P,-12.0,4.15,18.6,3.6,31,1,1.5); b(P,-10.2,4.24,16.4,1.4,.16,1.0,'navy',.02); L_(P,[(0,0),(.5,0),(.5,.1),(.08,.16),(.08,.2)],14,T(-11.4,4.14,15.0),'black'); tube(P,[(-11.4,4.3,15.0),(-11.6,5.6,15.0),(-11.0,6.5,15.2),(-10.2,6.4,15.4)],.07,8,None,(1,1),sw('black')); L_(P,[(.12,.3),(.2,.2),(.5,-.3),(.46,-.3),(.1,.2)],16,T(-10.1,6.3,15.4)@Rz(-20),'black')
b(P,-8.0,1.7,18.2,2.2,.3,2.2,'blanket',.12); [pipe(P,(-8.0+a*.9,0,18.2+c*.9),(-8.0+a*.8,1.6,18.2+c*.8),.11,'woodd') for a in (-1,1) for c in (-1,1)]; b(P,-6.95,3.2,18.2,.25,2.4,2.0,'woodd',.1)
for y in (7.4,): wd(W,12.0,y,16.5,1.8,.22,7.4,2,.04); books(P,12.0,y+.12,13.0,3.0,41,1,1.4); rocket(P,T(12.0,y+.45,17.4),.7,'cream','rockr'); ball(P,12.0,y+.65,19.2,.52,'mars')
pot(P,-1.2,0,24.3,1.0,'teal'); leafy(P,-1.2,1.0,24.3,26,2.8,8); b(P,-4.6,1.0,24.2,2.2,1.8,1.2,'greend',.3); b(P,-4.6,.75,23.4,1.6,1.0,.5,'green',.18)
frame('BH','left',21.5,10.6,2.4,3.0,'photo0'); frame('BH','left',9.5,10.6,3.0,3.8,'photo3'); frame('BH','back',-2.2,11.6,4.0,2.8,'photo1'); frame('BH','right',-18.5,10.6,4.0,3.0,'photo2'); 
rug('BH_rug',4.6,-4.2,14.6,[(4.6,'blanket'),(4.3,'cream'),(4.1,'blanket'),(3.0,'blanketl'),(1.8,'blanket'),(1.6,'cream'),(1.4,'blanketl')])
write('BR','rooms.json'); json.dump([(p,s,m.tolist(),w,h,k) for p,s,m,w,h,k in FR],open('rframes.json','w'))
