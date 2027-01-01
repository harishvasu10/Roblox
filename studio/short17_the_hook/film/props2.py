# more loose things (1 Jan): wedding set, picnic set, wind things, fishing things. Studs, bottom middle = origin.
import numpy as np, ship as S, decor as DC
from ship import *
H=5.6; Q=np.random.default_rng(5)
C.update(blush=(248,196,206),rose=(226,84,120),champ=(250,220,150),satin=(252,246,238),lav=(196,172,232))
def N(n): CUR[0]=n
def sc(k,x=0,y=0,z=0,a=0): m=T(x,y,z,a); m=m.copy(); m[:3,:3]*=k; return m
def heart(m,x,y,z,s,c,t=.35):
    q=[(x+s*.062*16*sin(a)**3,y+s*.062*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a)),z) for a in np.linspace(2*pi,0,29)[:-1]]
    for i in range(0,28): 
        a,b=q[i],q[(i+1)%28]; poly('paint',c,[(x,y,z+t),(a[0],a[1],z+t*.35),(b[0],b[1],z+t*.35)][::1],m); poly('paint',c,[(x,y,z-t),(b[0],b[1],z-t*.35),(a[0],a[1],z-t*.35)],m); f=[(a[0],a[1],z+t*.35),(a[0],a[1],z-t*.35),(b[0],b[1],z-t*.35),(b[0],b[1],z+t*.35)]; poly('paint',c,f,m); poly('paint',c,f[::-1],m)
def blooms(x,y,z,r,n,cs=('white','blush','rose','satin')):
    for k in range(n): a,b=Q.uniform(0,6.3),Q.uniform(-.4,1.3); p=(x+r*cos(a)*cos(b),y+r*sin(b),z+r*sin(a)*cos(b)); c=cs[Q.integers(len(cs))]; ball('plain',c,*p,.17*r+.12,seg=6); ball('plain','champ',p[0]*1+.0,p[1]+.10,p[2],.07*r+.05,seg=4)
def gift(x,z,w,h,c,c2,a=0,y=0):
    m=T(x,y,z,a); box('paint',c,0,h/2,0,w,h,w,m); box('paint',c2,0,h/2,0,w*.2,h+.03,w+.03,m); box('paint',c2,0,h/2,0,w+.03,h+.04,w*.2,m); [ball('paint',c2,s*w*.17,h+w*.12,0,w*.16,m,.7,8) for s in(-1,1)]
def make():
    N('leafbit'); [poly('plain',(206,120,50),q) for q in([(-.34,0,0),(0,-.16,.05),(.36,0,0),(0,.16,.05)],[(0,.16,.04),(.36,0,-.01),(0,-.16,.04),(-.34,0,-.01)])]
    N('leafbit2'); [poly('plain',(110,160,70),q) for q in([(-.34,0,0),(0,-.16,.05),(.36,0,0),(0,.16,.05)],[(0,.16,.04),(.36,0,-.01),(0,-.16,.04),(-.34,0,-.01)])]
    N('paper'); [poly('plain','white',q) for q in([(-.6,-.42,.05),(.6,-.42,-.05),(.6,.42,.05),(-.6,.42,-.05)],[(-.6,.42,-.06),(.6,.42,.04),(.6,-.42,-.06),(-.6,-.42,.04)])]
    for n,c in(('petal1','blush'),('petal2','white'),('petal3','rose')): N(n); [poly('plain',c,q) for q in([(-.17,0,0),(0,-.12,.04),(.19,0,0),(0,.12,.04)],[(0,.12,.03),(.19,0,-.01),(0,-.12,.03),(-.17,0,-.01)])]
    # wedding, origin = between the couple
    N('wedding'); box('cloth','rose',0,.02,-12,6.4,.05,31,uv=.3); [box('cloth','champ',s*3.05,.03,-12,.22,.05,31) for s in(-1,1)]
    for _ in range(150): x,z=Q.uniform(-4.4,4.4),Q.uniform(-27,2.4); a=Q.uniform(0,6.3); c=['blush','white','rose'][Q.integers(3)]; poly('plain',c,[(x+.2*cos(a+b),.08+.02*(b>3),z-.2*l*sin(a+b)) for b,l in((0,1),(1.57,.7),(3.14,1),(4.71,.7))])
    N('weddingb'); heart(I,0,10.3,3.1,1.5,'rose')
    for s in(-1,1):
        N('weddingb'); x=s*6.6; lathe('stone','white',x,0,4.2,[(1.0,0),(1.0,.4),(.62,.6),(.55,3.4),(.95,3.7),(.95,4.0),(.02,4.0)]); ball('grass',(92,146,62),x,4.9,4.2,1.1,I,.9,10); blooms(x,4.9,4.2,1.12,26); N('wedding')
        for z in(-9,-15,-21): box('iron','champ',s*4.4,.08,z,.9,.12,.9); box('plain','glass',s*4.4,.62,z,.5,.85,.5,em=1); box('iron','champ',s*4.4,1.15,z,.9,.12,.9); [tube('iron','champ',[(s*4.4+a*.36,.1,z+b*.36),(s*4.4+a*.36,1.15,z+b*.36)],.045,5) for a in(-1,1) for b in(-1,1)]; ball('grass',(92,146,62),s*4.4,1.4,z,.35,I,.7,7); blooms(s*4.4,1.35,z,.42,7)
        for k,(dx,y) in enumerate(((0,8.2),(1.3,7.6),(-1.3,7.5),(.6,9.4),(-.7,9.2))): X=s*15.5+dx; c=['blush','white','rose','champ','lav'][k]; ball('paint',c,X,y,7.5,1.05,I,1.16,14); tube('cloth','white',[(X,y-1.2,7.5),(s*15.5+dx*.3,4,7.5),(s*15.5,1.4,7.5)],.03,4)
        gift(s*15.5,7.5,1.5,1.4,'satin','rose')
        # benches with bows for the guests
        for z in(16,21): 
            X=s*13; box('hullwood','white',X,1.75,z,8.5,.22,1.7); box('hullwood','white',X,3.0,z+.85,8.5,.9,.16); [box('hullwood','white',X+u*3.9,.9,z,.24,1.8,1.5) for u in(-1,1)]; [box('hullwood','white',X+u*3.9,2.5,z+.85,.24,1.9,.2) for u in(-1,1)]; ball('cloth','rose',X-s*4.4,3.2,z+.75,.22,seg=6); [ball('cloth','rose',X-s*4.4,3.35,z+.75+u*.4,.32,I,.7,8) for u in(-1,1)]; [box('cloth','rose',X-s*4.45,2.4,z+.75+u*.25,.06,1.3,.2) for u in(-1,1)]
        # posts with flowers, garlands and lamps up to the mast
        for z in(-10,20):
            tube('hullwood','white',[(s*21,0,z),(s*21,13.5,z)],.32,10); ball('grass',(92,146,62),s*21,13.6,z,1.0,I,.8,9); blooms(s*21,13.6,z,1.05,18); f=lambda t,s=s,z=z:np.array([s*21*(1-t),13.5+12*t-4.2*4*t*(1-t)*.5,z+(15-z)*t]); tube('cloth','satin',[tuple(f(t)) for t in np.linspace(0,.93,16)],.10,6)
            for t in np.linspace(.04,.9,17): p=f(t); ball('grass',(110,160,78),*p,.34,seg=6); ball('plain',['white','blush','rose'][int(t*40)%3],p[0],p[1]-.18,p[2]-.24,.22,seg=6)
            for t in np.linspace(.07,.87,9): p=f(t); ball('plain','glass',p[0],p[1]-.75,p[2],.24,seg=8,em=1)
        g=lambda t,s=s:np.array([s*21,13.5-3*4*t*(1-t),-10+30*t]); tube('cloth','satin',[tuple(g(t)) for t in np.linspace(0,1,14)],.09,6)
        for k in range(11): a_,b_=g((k+.1)/11),g((k+.9)/11); c_=(a_+b_)/2-[0,2.0,0]; col=['blush','satin','rose','champ'][k%4]; poly('cloth',col,[a_,c_,b_],uv=.3); poly('cloth',col,[b_,c_,a_],uv=.3)
    N('wedding')
    # champagne tower and presents
    tube('hullwood','satin',[(-18.2,3.0,1),(-18.2,3.2,1)],2.1,22); lathe('cloth','satin',-18.2,0,1,[(2.3,0),(2.15,1.6),(2.1,3.05)])
    for y,n in((0,3),(1,2),(2,1)):
        for i in range(n):
            for j in range(n): lathe('paint','champ',-18.2+(i-(n-1)/2)*.95,3.22+y*.95,1+(j-(n-1)/2)*.95,[(.28,0),(.04,.05),(.04,.42),(.36,.62),(.30,.9),(.26,.9),(.02,.55)],I,9)
    for x,z,w,h,c,c2 in((19.5,-1,2.2,1.8,'lav','satin'),(17.2,.6,1.7,1.4,'champ','rose'),(21.2,1.4,1.6,2.2,'blush','rose')): gift(x,z,w,h,c,c2,12)
    gift(19.4,-.9,1.4,1.1,'rose','satin',30,1.84)
    # picnic things, sixty years ago; origin = middle of the blanket
    N('picnicset'); K=sc(H*.55)
    lathe('paint','cream',.2,.12,.5,[(.02,0),(1.0,0),(1.05,.12),(.86,.12),(.86,.75),(.02,.75)],I,20); [ball('plain','red',.2+.62*cos(a),.95,.5+.62*sin(a),.13,seg=6) for a in np.arange(0,6.2,.8)]; box('paint','red',.2,.45,.5,1.76,.09,1.76) if False else None
    box('hullwood','straw2',-2.1,.55,-.9,1.7,.95,1.2,uv=.9); tube('hullwood','wood',[(-2.1-.8*cos(t),1.0+.9*sin(t),-.9) for t in np.linspace(0,pi,11)],.07,6); [tube('paint','bread',[(-2.6+i*.32,.9,-1.1+.1*i),(-2.4+i*.32,1.75,-.7+.05*i)],.14,8) for i in range(4)]
    lathe('paint','teal',1.9,.1,-1.1,[(.02,0),(.32,0),(.42,.5),(.24,.95),(.30,1.15),(.24,1.15),(.02,.9)],I,14); tube('paint','teal',[(2.25,.95,-1.1),(2.62,.7,-1.1),(2.3,.35,-1.1)],.06,6)
    lathe('paint','white',-1.0,.1,-1.5,[(.02,0),(.4,0),(.75,.34),(.68,.34),(.02,.1)],I,16); [ball('paint',['apple','lemonc','orangec','apple','plum'][k],-1.0+.32*cos(k*1.3),.5,-1.5+.32*sin(k*1.3),.23,seg=8) for k in range(5)]
    for x,z in((-2.5,1.2),(2.3,1.0),(2.6,.0),(-.9,1.5)): lathe('paint','white',x,.1,z,[(.02,0),(.17,0),(.21,.38),(.17,.38),(.02,.1)],I,10)
    lathe('paint','skyb' if 'skyb' in C else 'teal',1.1,.1,1.6,[(.02,0),(.2,0),(.28,.35),(.12,.7),(.16,.8),(.02,.75)],I,12); blooms(1.1,1.25,1.6,.42,16,('white','lemonc','pink'))
    # fishing corner
    N('tackle'); lathe('iron','skyb',0,0,0,[(.02,.02),(.62,.02),(.82,1.25),(.88,1.25),(.88,1.38),(.76,1.38),(.02,1.0)],I,18); tube('iron','steel',[(.8*cos(t),1.3+.85*sin(t),0) for t in np.linspace(0,pi,11)],.04,6)
    for k in range(3): ball('paint','fish',-.25+.27*k,1.28,.1*(k%2),.3,I,.6,8); poly('paint','fish',[(-.25+.27*k,1.5,.05),(-.45+.27*k,2.0,.05),(-.05+.27*k,2.0,.05)]); poly('paint','fish',[(-.05+.27*k,2.0,.05),(-.45+.27*k,2.0,.05),(-.25+.27*k,1.5,.05)])
    box('hullwood','red',2.0,.42,.1,1.7,.8,1.0); box('iron','brass',2.0,.62,-.42,.36,.2,.06); tube('hullwood','dwood',[(1.6,.85,.1),(1.7,1.1,.1),(2.3,1.1,.1),(2.4,.85,.1)],.07,6)
    # iron ring in the deck: the end of the sock rope goes down through it
    N('hawse'); tube('iron',(58,62,72),[(1.12*cos(t),.16,1.25*sin(t)) for t in np.linspace(0,2*pi,25)],.26,10); lathe('iron',(22,20,24),0,.03,0,[(.02,.03),(1.1,.03),(1.1,0)],I,20); [ball('iron',(120,124,134),1.12*cos(t),.4,1.25*sin(t),.12,seg=6) for t in np.arange(.4,6.2,pi/3)]
    N('buoyline'); [tube('paint','red' if k%2 else 'white',[(0,k*.3,0),(0,k*.3+.3,0)],.3,12) for k in range(4)]
    # the hook in the giant's fingertip at the end: darker, with a red and white float on its line, so that it is seen before the white giant
    N('hookbig'); st=(74,82,98); r,R_,L=.15,.52,1.15; a=[(0,0,0),(0,-L,0)]+[(R_-R_*cos(t),-L-R_*sin(t),0) for t in np.linspace(.2,pi*.98,12)]+[(2*R_,-L+R_*.55,0)]
    tube('iron',st,a,r,10); tube('iron',st,[(2*R_,-L+R_*.55,0),(2*R_+.02,-L+R_*1.15,0)],r,8,r2=.02); tube('iron',st,[(2*R_,-L+R_*.75,0),(2*R_-R_*.55,-L+R_*.45,0)],r*.8,8,r2=.02); tube('iron',st,[(r*2.1*cos(t),r*2.4+r*2.1*sin(t),0) for t in np.linspace(0,2*pi,13)],r*.6,8)
    ball('paint','red',0,1.35,0,.42); lathe('paint','white',0,1.35,0,[(.425,-.10),(.44,-.10),(.44,.10),(.425,.10)],I,20); tube('paint','red',[(0,1.7,0),(0,2.1,0)],.07,8)
