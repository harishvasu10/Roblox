# (*17*) more props for the flying street (1 Jan, "add more props, more aesthetic"). Units H, same frame as ship.py. Everything stands on the pavements, lawns and rails, where nobody of the film walks.
import numpy as np, ship as S
from ship import *
Q=np.random.default_rng(99)
C.update(pink=(240,130,150),lilac=(176,150,220),mintc=(160,220,190),apple=(206,48,40),lemonc=(252,222,80),orangec=(246,146,40),plum=(120,60,130),brass=(206,160,70),rubber=(34,34,36),chalk=(48,72,62),straw2=(226,192,116))
FL=['red','lemonc','white','pink','lilac','orangec']
def flowers(m,x,y,z,r,n,col=None):
    for k in range(n): a=Q.uniform(0,6.3); d=r*Q.uniform(.1,1)**.6; ball('plain',col or FL[Q.integers(6)],x+d*cos(a),y+Q.uniform(-.03,.07)+.12*(1-d/r),z+d*sin(a),.06,m,seg=4)
def pot(m,x,z,kind=0,s=1.):   # clay pot with round tree / cone tree / flowers
    lathe('paint',['orange','teal','cream','red'][Q.integers(4)],x,.0,z,[(.02,.02),(.22*s,.02),(.31*s,.44*s),(.35*s,.44*s),(.35*s,.52*s),(.27*s,.52*s),(.02,.46*s)],m,14)
    if kind==0: tube('bark','brown',[(x,.4*s,z),(x,1.0*s,z)],.045,6,m); ball('grass','leaf',x,1.28*s,z,.38*s,m,seg=12); [ball('grass',(92,146,62),x+.24*s*cos(a),1.28*s+.2*s*sin(b),z+.24*s*sin(a),.2*s,m,seg=8) for a,b in((0,1),(2,0),(4,1),(1,-1),(5,-1))]; flowers(m,x,1.55*s,z,.3*s,7)
    elif kind==1: lathe('grass','leaf',x,.5*s,z,[(.02,0),(.36*s,.02),(.27*s,.5*s),(.15*s,1.0*s),(.02,1.35*s)],m,14); ball('plain','gold',x,1.9*s,z,.07,m,seg=6)
    else: ball('grass',(92,146,62),x,.6*s,z,.33*s,m,.6,10); flowers(m,x,.76*s,z,.32*s,14)
def chair(m,x,z,a,c):
    n=m@T(x,0,z,a); box('hullwood',c,0,.46,0,.46,.06,.46,n); [box('iron',c,u,.23,v,.05,.46,.05,n) for u in(-.19,.19) for v in(-.19,.19)]; [box('iron',c,u,.75,-.2,.05,.56,.05,n) for u in(-.19,.19)]; [box('hullwood',c,0,y,-.2,.42,.09,.05,n) for y in(.74,.95)]
def cafe(m,c1,c2):    # round table, parasol, two chairs, cups and cake
    tube('hullwood','white',[(0,.70,0),(0,.76,0)],.55,18,m); tube('iron','black',[(0,0,0),(0,2.35,0)],.045,8,m); lathe('iron','black',0,0,0,[(.3,0),(.3,.05),(.04,.1)],m,12)
    n=12; w=1.25
    for k in range(n):
        a,b=2*pi*k/n,2*pi*(k+1)/n; c=c1 if k%2 else c2; q=[(0,2.55,0),(w*cos(b),2.08,w*sin(b)),(w*cos(a),2.08,w*sin(a))]; poly('cloth',c,q,m); poly('cloth',c,[(x,y-.02,z) for x,y,z in q[::-1]],m); e=[(w*cos(a),2.08,w*sin(a)),(w*cos(b),2.08,w*sin(b)),(w*cos(b)*1.01,1.92,w*sin(b)*1.01),(w*cos(a)*1.01,1.92,w*sin(a)*1.01)]; poly('cloth',c2 if k%2 else c1,e,m); poly('cloth',c2 if k%2 else c1,e[::-1],m)
    ball('iron','gold',0,2.6,0,.06,m,seg=6); chair(m,0,-.88,0,c1); chair(m,0,.88,180,c1)
    for x,z in((-.28,-.2),(.26,.22)): lathe('paint','white',x,.76,z,[(.02,.01),(.13,.01),(.15,.03),(.07,.03),(.09,.15),(.075,.15),(.02,.06)],m,10)
    lathe('paint','cream',.22,.76,-.22,[(.02,0),(.17,0),(.17,.02),(.12,.02),(.12,.15),(.02,.15)],m,12); ball('plain','red',.22,.94,-.22,.04,m,seg=6)
def crate(m,x,y,z,w,d,h,fruit,a=0,tilt=0):
    n=m@T(x,y,z,a,tilt); box('hullwood','wood',0,.03,0,w,.06,d,n)
    for u in(-1,1):
        for k in range(2): box('hullwood','straw2',0,.10+k*h*.48,u*d/2,w,h*.36,.04,n,.8); box('hullwood','straw2',u*w/2,.10+k*h*.48,0,.04,h*.36,d,n,.8)
        for v in(-1,1): box('hullwood','wood',u*(w/2-.03),h/2,v*(d/2-.03),.06,h,.06,n)
    if fruit:
        r=.085; nx,nz=int((w-.08)/(2*r)),int((d-.08)/(2*r))
        for i in range(nx):
            for j in range(nz): ball('paint' if fruit!='leaf' else 'grass',fruit,(i-(nx-1)/2)*2*r+Q.uniform(-.015,.015),h*.86+Q.uniform(0,.05),(j-(nz-1)/2)*2*r+Q.uniform(-.015,.015),r*1.08,n,seg=5)
def stall(m,c1,c2):   # market stall 2.6 wide, front to +z
    for x in(-1.25,1.25): box('hullwood','wood',x,1.35,-.45,.1,2.7,.1,m); box('hullwood','wood',x,1.15,.45,.1,2.3,.1,m)
    box('plank','wood',0,.72,.05,2.6,.08,1.1,m,.6); box('cloth',c1,0,.52,.61,2.6,.40,.03,m); [box('cloth',c2,x,.52,.63,.26,.40,.02,m) for x in np.arange(-1.17+.26,1.2,.52)]
    k=10; s=2.9/k
    for i in range(k):
        x=-1.45+i*s; c=c1 if i%2 else c2; f=[(x,2.18,.95),(x+s,2.18,.95),(x+s,2.78,-.6),(x,2.78,-.6)]; poly('cloth',c,f,m); poly('cloth',c,[(a,b-.03,z) for a,b,z in f[::-1]],m); e=[(x,1.98,.955),(x+s,1.98,.955),(x+s,2.18,.955),(x,2.18,.955)]; poly('cloth',c,e,m); poly('cloth',c,[(a,b,z-.03) for a,b,z in e[::-1]],m)
    for x,f in((-.95,'apple'),(-.32,'lemonc'),(.32,'orangec'),(.95,'leaf')): crate(m,x,.78,.12,.58,.62,.26,f,0,14)
    for x,f in((-.7,'plum'),(.6,'apple')): crate(m,x,0,.95,.6,.5,.32,f)
    for x in(-.8,0,.8): tube('cloth','rope',[(x,2.5,-.1),(x,2.1,-.1)],.02,5,m); [ball('paint','lemonc',x+.07*cos(a),2.02-.05*(a%2),-.1+.07*sin(a),.05,m,2.,6) for a in(0,2,4)]
def flowercart(m):
    box('hullwood','teal',0,.62,0,1.7,.34,.85,m); box('hullwood','cream',0,.81,0,1.8,.06,.95,m)
    for x in(-.55,.55):
        for z in(-.5,.5):
            tube('hullwood','red',[(x+.34*cos(a),.36+.34*sin(a),z) for a in np.linspace(0,2*pi,17)],.035,6,m); [tube('hullwood','red',[(x,.36,z),(x+.33*cos(a),.36+.33*sin(a),z)],.02,4,m) for a in np.arange(0,6.2,.785)]
    for i in range(6):
        for j in range(2): x,z=-.72+i*.29,-.22+j*.44; lathe('paint','grey',x,.84,z,[(.09,0),(.12,.24),(.10,.24)],m,8); ball('grass',(92,146,62),x,1.13,z,.14,m,seg=7); flowers(m,x,1.24,z,.13,7,FL[(i+j)%6])
    for s in(-1,1): tube('hullwood','wood',[(.85,.7,s*.3),(1.55,.95,s*.3)],.04,6,m); box('hullwood','wood',s*.8,1.5,0,.06,1.3,.06,m)
    n=6
    for i in range(n): x=-.95+i*1.9/n; f=[(x,2.05,.6),(x+1.9/n,2.05,.6),(x+1.9/n,2.25,-.1),(x,2.25,-.1)]; g=[(x,2.25,-.1),(x+1.9/n,2.25,-.1),(x+1.9/n,2.05,-.7),(x,2.05,-.7)]; c='pink' if i%2 else 'white'; [ (poly('cloth',c,q,m),poly('cloth',c,[(a,b-.02,z) for a,b,z in q[::-1]],m)) for q in(f,g)]
def bike(m,c):
    for x in(-.52,.52): tube('iron','rubber',[(x+.36*cos(a),.38+.36*sin(a),0) for a in np.linspace(0,2*pi,19)],.03,6,m); [tube('iron','grey',[(x-.34*cos(a),.38-.34*sin(a),0),(x+.34*cos(a),.38+.34*sin(a),0)],.008,4,m) for a in np.arange(0,3.1,.52)]
    for a,b in(((-.52,.38),(-.16,.42)),((-.16,.42),(-.28,.92)),((-.52,.38),(-.26,.82)),((-.26,.82),(.34,.86)),((-.16,.42),(.34,.80)),((.34,.80),(.52,.38)),((.34,.80),(.30,1.08))): tube('paint',c,[(a[0],a[1],0),(b[0],b[1],0)],.028,6,m)
    tube('iron','grey',[(.24,1.08,-.26),(.36,1.12,0),(.24,1.08,.26)],.022,6,m); ball('paint','brown',-.29,.95,0,.13,m,.45,8); box('hullwood','straw2',.62,.98,0,.32,.24,.36,m,1.2); ball('grass',(92,146,62),.62,1.1,0,.15,m,.7,7); flowers(m,.62,1.2,0,.14,8)
def aframe(m,name=None,c='chalk'):
    for s in(-1,1):
        n=m@T(0,0,0,0 if s>0 else 180)@T(0,0,.18,0,-14); box('hullwood','wood',0,.55,0,.74,1.1,.04,n); box('paint',c,0,.60,.025,.62,.86,.02,n)
        for k in range(4): box('plain','white',-.02*k,.86-k*.15,.04,.42-.07*(k%2),.035,.01,n)
        ball('plain','lemonc',.2,.32,.045,.05,n,seg=6)
def hydrant(m): lathe('paint','red',0,0,0,[(.2,0),(.2,.08),(.13,.1),(.13,.5),(.18,.52),(.18,.58),(.12,.68),(.02,.74)],m,12); [tube('paint','lemonc',[(s*.1,.38,0),(s*.24,.38,0)],.065,8,m) for s in(-1,1)]
def signpost(m):
    tube('hullwood','white',[(0,0,0),(0,2.6,0)],.06,8,m); ball('iron','gold',0,2.66,0,.09,m,seg=8)
    for y,a,c in((2.3,20,'red'),(1.98,-35,'teal'),(1.66,75,'lemonc')): n=m@T(0,y,0,a); q=[(-.1,-.12,.05),(.8,-.12,.05),(1.0,0,.05),(.8,.12,.05),(-.1,.12,.05)]; poly('hullwood',c,q,n,.8); poly('hullwood',c,[(x,b,-.0) for x,b,z in q[::-1]],n,.8); [box('plain','white',.12+k*.13,0,.056,.07,.08,.008,n) for k in range(5)]
def balloons(m,n=6):
    for k in range(n): a=2*pi*k/n+.3; x,z=.34*cos(a),.34*sin(a); y=2.5+.28*(k%3); c=['red','lemonc','teal','pink','orangec','lilac'][k%6]; ball('paint',c,x,y,z,.25,m,1.18,12); tube('cloth','white',[(x,y-.3,z),(x*.3,1.5,z*.3),(0,.35,0)],.008,4,m)
    box('hullwood','cream',0,.17,0,.42,.34,.42,m)
def ring_(m,x,y,z,r=.42):   # life ring, flat on a wall / rail, axis z
    for k in range(16): a,b=2*pi*k/16,2*pi*(k+1)/16; tube('paint','red' if (k//2)%2 else 'white',[(x+r*cos(a),y+r*sin(a),z),(x+r*cos((a+b)/2),y+r*sin((a+b)/2),z),(x+r*cos(b),y+r*sin(b),z)],.105,8,m)
def coil(m,x,z,r=.45):
    for k in range(4): tube('cloth','rope',[(x+(r-.02*k)*cos(a),.07+k*.12,z+(r-.02*k)*sin(a)) for a in np.linspace(0,2*pi,19)],.065,6,m)
def net(m,x,z):
    lathe('cloth','rope',x,0,z,[(.62,.0),(.6,.12),(.42,.26),(.2,.34),(.02,.36)],m,12); [ball('paint',['red','white','orangec'][k%3],x+.55*cos(k*1.05),.16+.1*(k%2),z+.55*sin(k*1.05),.11,m,seg=8) for k in range(6)]
def pennants(p,q,n,cs=('red','cream','teal','yellow','orange'),sag=1.2,s=.9):
    p,q=np.array(p,float),np.array(q,float); f=lambda t:p+(q-p)*t-np.array([0,sag*4*t*(1-t),0]); tube('cloth','rope',[tuple(f(t)) for t in np.linspace(0,1,16)],.04,5)
    for k in range(n): a,b=f((k+.12)/n),f((k+.88)/n); c=(a+b)/2-[0,s,0]; poly('cloth',cs[k%len(cs)],[a,c,b],uv=1); poly('cloth',cs[k%len(cs)],[b,c,a],uv=1)
def lanterns(p,q,h,n,sag=.8):
    f=lambda t:(p[0]+(q[0]-p[0])*t,h-sag*4*t*(1-t),p[1]+(q[1]-p[1])*t); tube('iron','black',[f(t) for t in np.linspace(0,1,14)],.022,5)
    for k in range(n): x,y,z=f((k+.5)/n); c=[(255,196,120),(255,170,130),(255,226,150),(190,232,214),(250,190,200)][k%5]; tube('iron','black',[(x,y,z),(x,y-.16,z)],.015,4); ball('plain',c,x,y-.42,z,.27,sy=.9,seg=12,em=1); [tube('iron','brass',[(x,y-.42+s*.23,z),(x,y-.42+s*.27,z)],.10,8) for s in(-1,1)]
def basket(m,x,y,z):   # hanging flower basket
    ball('grass',(92,146,62),x,y,z,.23,m,.8,8); flowers(m,x,y+.12,z,.22,10); [tube('iron','black',[(x+.2*cos(a),y+.08,z+.2*sin(a)),(x,y+.46,z)],.01,4,m) for a in(0,2.1,4.2)]
def fence(x0,x1,z,y=.1):
    n=int(abs(x1-x0)/.24)
    for k in range(n+1):
        x=x0+(x1-x0)*k/n; box('paint','white',x,y+.32,z,.13,.64,.05); poly('paint','white',[(x-.065,y+.64,z+.025),(x+.065,y+.64,z+.025),(x,y+.76,z+.025)]); poly('paint','white',[(x,y+.76,z-.025),(x+.065,y+.64,z-.025),(x-.065,y+.64,z-.025)])
    for h in(.2,.48): box('paint','white',(x0+x1)/2,y+h,z-.045,abs(x1-x0),.07,.04)
def make():
    CUR[0]='decor'; g=.12
    P_=lambda s,x,z,a=0:T(s*x,g,z,a)      # on the pavement
    cafe(P_(-1,6.75,25.0),'red','white'); cafe(P_(1,6.75,23.2,20),'teal','white'); cafe(P_(-1,6.75,47.6,15),'lemonc','white'); cafe(P_(1,6.75,50.2),'orangec','white')
    stall(P_(1,7.0,34.4,-90),'red','white'); stall(P_(-1,7.0,38.6,90),'teal','cream'); flowercart(P_(-1,6.85,31.4,90)); flowercart(P_(1,6.85,47.6,-90))
    for s,x,z,a,c in((1,7.75,19.6,82,'red'),(-1,7.75,43.0,98,'teal'),(1,7.8,41.6,80,'lemonc')): bike(P_(s,x,z,a),c)
    for s,z,a in((-1,23.1,90),(1,21.9,-90),(-1,20.3,90),(1,53.6,-90)): aframe(P_(s,5.95,z,a))
    for s,z in((1,16.0),(-1,36.2),(1,42.8)): hydrant(P_(s,5.85,z))
    for s,z in((-1,14.6),(1,45.9)): signpost(P_(s,5.9,z))
    balloons(P_(1,6.0,28.9)); balloons(P_(-1,6.2,53.2)); balloons(P_(1,7.7,15.2))
    for s,x,z,k in((-1,8.0,16.0,1),(-1,8.0,20.6,0),(1,8.0,21.4,1),(1,8.0,24.9,0),(-1,8.0,26.6,1),(-1,8.0,29.9,1),(-1,8.0,33.2,1),(1,8.0,30.4,2),(1,8.0,36.6,0),(-1,8.0,40.4,0),(1,8.0,44.0,1),(-1,8.0,45.9,2),(-1,8.0,50.4,1),(1,8.0,52.0,0),(1,8.0,55.8,1),(-1,8.0,56.4,0),(-1,5.9,17.9,2),(-1,5.9,33.0,2),(1,5.9,38.2,2),(-1,5.9,49.6,2),(1,5.9,56.6,2)): pot(P_(s,x,z),0,0,k)
    for s,z,f in((-1,28.0,'apple'),(1,26.9,'orangec'),(-1,55.0,'lemonc')): m=P_(s,7.55,z,s*8); crate(m,0,0,0,.7,.55,.32,f); crate(m,.05,.34,.02,.7,.55,.32,'leaf' if f!='lemonc' else 'apple',10)
    # flower baskets on every street lamp
    for z in np.arange(16.5,60,8.):
        for x,zz in((-SW-.55,z),(SW+.55,z+3.6)): tube('iron','black',[(x,2.1,zz-.4),(x,2.14,zz),(x,2.1,zz+.4)],.025,5); basket(I,x,1.62,zz-.4); basket(I,x,1.62,zz+.4)
    # colours over the street and up to the masts
    for z in(36.6,49.2,58.6): lanterns((-8.1,z),(8.1,z+.8),5.6,9); [tube('bark','dwood',[(s*8.1,.1,z+(.8 if s>0 else 0)),(s*8.1,5.65,z+(.8 if s>0 else 0))],.07,8) for s in(-1,1)]
    pennants((0,35.4,41),(-14.6,22.6,34.6),16); pennants((0,35.4,41),(14.4,24.1,44.9),16); pennants((0,20.6,58),(0,21.6,68),9); pennants((0,21.6,68),(0,9.2,90.6),20); pennants((-14.6,22.4,34.6),(-16.4,1.2,18.0),20); pennants((14.4,24,44.9),(16.4,1.2,24.0),22)
    for s in(-1,1): fence(s*8.7,s*11.0,13.72); fence(s*13.6,s*16.3,13.72)
    # back deck, outside of the running people
    for x,z in((6.9,3.0),(-6.6,10.9),): coil(I,x,z)
    net(I,10.4,3.8); net(I,-15.2,11.6)
    for x,z,f in((8.6,10.8,'apple'),(-9.4,11.8,'lemonc')): m=T(x,0,z,Q.uniform(-14,14)); crate(m,0,0,0,1.1,.9,.6,f); 
    for x,z,k in((-5.9,13.0,0),(5.9,13.0,0),(8.0,1.3,2),(-6.2,1.2,2),(14.2,12.8,1),(-14.4,12.9,1)): pot(I,x,z,k,1.1)
    for x in(-12.6,12.6,7.2): pass
    # rail: flower boxes between the posts, life rings and lanterns
    for z in np.arange(11,72,6.):
        for s in(-1,1):
            x=hw(z+1.5)*.985; m=T(s*(x-.30),.0,z+1.5,s*90); box('hullwood','cream',0,.42,0,1.7,.24,.3,m,.8); ball('grass',(92,146,62),-.5,.56,0,.2,m,.7,7); ball('grass',(92,146,62),0,.58,0,.22,m,.7,7); ball('grass',(92,146,62),.5,.56,0,.2,m,.7,7); [flowers(m,u,.68,0,.18,6) for u in(-.5,0,.5)]
    # life rings on the hull band, round windows with warm light below it
    for z in np.arange(8.0,72,6.):
        for s in(-1,1):
            a,b=ring(z,.30),ring(z,.34); n=np.array([a[0],a[1]*0,0]); X=s*(a[0]+.02); y=a[1]; m=T(X,y,z,s*90,0,0)@T(0,0,0,0,18)
            tube('iron','brass',[(.62*cos(t),.62*sin(t),.05) for t in np.linspace(0,2*pi,21)],.13,8,m); q=[(.6*cos(t),.6*sin(t),.07) for t in np.linspace(0,2*pi,17)[:-1]]; poly('plain','glass',q,m,em=1); [box('iron','brass',0,0,.09,1.2 if h else .06,.06 if h else 1.2,.03,m) for h in(0,1)]
    for z in np.arange(11.0,72,12.):
        for s in(-1,1): a=ring(z,.08); ring_(T(s*(a[0]+.14),a[1],z,s*90),0,0,0,.52)
make()
