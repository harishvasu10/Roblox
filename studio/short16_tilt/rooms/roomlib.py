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
