# all loose things of the film, in studs, origin = where the hand / rope holds it (or bottom middle). Uses the shape helpers of ../town/ship.py
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../town'))
import ship as S,numpy as np
from ship import *
C.update(steel=(206,214,222),rust=(150,82,46),rustd=(112,58,34),lime=(150,200,70),navy=(40,60,110),skyb=(120,176,214),paintw=(250,250,246),fish=(120,170,190),pot=(196,52,44),cheese=(246,206,90),lemon=(250,226,110),leafd=(70,120,60),straw=(226,190,110),mint=(150,206,180),moonb=(200,214,232),coal=(44,42,46))
def N(n): CUR[0]=n
def sock(c,y=0,k=1.):
    for zz,o in((.10,1),(-.10,-1)):
        q=[(-.30*k,y,zz),(-.30*k,y-1.45*k,zz),(-.12*k,y-1.85*k,zz),(.62*k,y-1.90*k,zz),(.80*k,y-1.58*k,zz),(.34*k,y-1.12*k,zz),(.32*k,y,zz)]; add('cloth',c,q,np.tile([0,0,o],(7,1)),[(v[0]*.4,v[1]*.4) for v in q],[(0,1,6),(1,5,6),(1,2,5),(2,3,5),(3,4,5)] if o>0 else [(0,6,1),(1,6,5),(1,5,2),(2,5,3),(3,5,4)])
    e=[(-.30,0),(-.30,-1.45),(-.12,-1.85),(.62,-1.90),(.80,-1.58),(.34,-1.12),(.32,0)]
    for a,b in zip(e,e[1:]+e[:1]): p=[(a[0]*k,y+a[1]*k,.10),(b[0]*k,y+b[1]*k,.10),(b[0]*k,y+b[1]*k,-.10),(a[0]*k,y+a[1]*k,-.10)]; poly('cloth',c,p)
    box('cloth','white',.01,y-.16,0,.70*k,.34,.26)
def make():
    P=S.P; P.clear()
    for i,c in enumerate(('red','blue','cream','teal','yellow','orange','lime','white')): N('sock%d'%(i+1)); sock(c); N('sockpin%d'%(i+1)); sock(c); box('hullwood','straw',0,.12,0,.10,.5,.26)
    N('rod'); tube('bark','dwood',[(0,0,.9),(0,0,-.9)],.16,10); tube('cloth','cream',[(0,0,.5),(0,0,-.3)],.19,10); tube('iron','steel',[(0,-.28,-.75),(0,-.28,-.45)],.24,12)
    N('rodtip'); tube('bark','wood',[(0,0,0),(0,0,-1)],.12,8,r2=.045)   # length 1, scaled in z
    def hook(r,mat,col,R_,L):
        a=[(0,0,0),(0,-L,0)]+[(R_-R_*cos(t),-L-R_*sin(t),0) for t in np.linspace(.2,pi*.98,12)]+[(2*R_,-L+R_*.55,0)]; tube(mat,col,a,r,10); tube(mat,col,[(2*R_,-L+R_*.55,0),(2*R_+.02,-L+R_*1.15,0)],r,8,r2=.02); tube(mat,col,[(2*R_,-L+R_*.75,0),(2*R_-R_*.55,-L+R_*.45,0)],r*.8,8,r2=.02); q=[(.0+r*2.1*cos(t),r*2.4+r*2.1*sin(t),0) for t in np.linspace(0,2*pi,13)]; tube(mat,col,q,r*.6,8)
    N('hook'); hook(.13,'iron','steel',.52,1.15)
    N('anchor'); tube('rusty','rust',[(0,1.2,0),(0,-8.6,0)],.62,12,r2=.78); tube('rusty','rust',[(-2.7,-.2,0),(2.7,-.2,0)],.42,10); [ball('rusty','rustd',x,-.2,0,.62) for x in(-2.8,2.8)]
    tube('rusty','rust',[(5.0*sin(t),-3.6-5.0*cos(t),0) for t in np.linspace(-1.22,1.22,17)],.74,12)
    for s in(-1,1):
        x,y=5.0*sin(1.22)*s,-3.6-5.0*cos(1.22); f=[(x+s*.5,y+2.2,0),(x-s*1.6,y-.5,0),(x+s*1.1,y-.9,0)]
        for z in(.34,-.34): g=[(a,b,z) for a,b,_ in f]; poly('rusty','rustd',g if (z>0)==(s>0) else g[::-1])
        for a,b in((0,1),(1,2),(2,0)): p=[(f[a][0],f[a][1],.34),(f[b][0],f[b][1],.34),(f[b][0],f[b][1],-.34),(f[a][0],f[a][1],-.34)]; poly('rusty','rustd',p); poly('rusty','rustd',p[::-1])
    tube('rusty','rustd',[(1.0*cos(t),2.1+1.0*sin(t),0) for t in np.linspace(0,2*pi,17)],.26,10)
    N('needle'); tube('iron','steel',[(0,0,.9),(0,0,-1.9)],.075,8,r2=.015); tube('iron','steel',[(.10*cos(t),0,1.05+.20*sin(t)) for t in np.linspace(0,2*pi,11)],.035,6)
    N('lamp'); box('iron','black',0,-1.35,0,.85,.14,.85); box('iron','black',0,-.35,0,.85,.12,.85); box('plain','glass',0,-.85,0,.56,.86,.56,em=1); [tube('iron','black',[(x,-1.3,z),(x,-.4,z)],.05,6) for x in(-.34,.34) for z in(-.34,.34)]; tube('iron','black',[(.26*cos(t),-.28+.28*sin(t),0) for t in np.linspace(0,pi,9)],.04,6)
    N('stool'); tube('hullwood','wood',[(0,1.75,0),(0,2.0,0)],1.05,16); [tube('bark','dwood',[(x*.62,1.8,z*.62),(x,0,z)],.13,8) for x in(-.8,.8) for z in(-.8,.8)]
    N('hat'); lathe('cloth','straw',0,0,0,[(1.45,.02),(1.45,.10),(.80,.14),(.78,.75),(.55,.95),(.02,1.0)]); tube('cloth','red',[(0,.14,0),(0,.36,0)],.82,16)
    N('hat2'); lathe('cloth','navy',0,0,0,[(1.0,.0),(1.0,.12),(.82,.14),(.92,.62),(.6,.80),(.02,.82)])
    N('tophat'); lathe('cloth','coal',0,0,0,[(1.35,.0),(1.35,.10),(.78,.14),(.84,1.55),(.02,1.58)]); tube('cloth','yellow',[(0,.16,0),(0,.46,0)],.83,16)
    N('wig'); [ball('bark','dwood',x,y,z,.42) for x,y,z in((0,.25,0),(.45,.15,.1),(-.45,.15,.1),(.2,.3,-.35),(-.25,.28,-.3),(0,.1,.45))]
    N('nightcap'); lathe('cloth','skyb',0,0,0,[(.90,-.05),(.92,.18),(.74,.62),(.48,1.02),(.05,1.3)]); tube('cloth','white',[(0,-.08,0),(0,.16,0)],.95,16); ball('cloth','white',.05,1.36,0,.24)
    N('shirt'); [poly('cloth','skyb',q) for q in([(-.9,0,.04),(-.9,-2.2,.04),(.9,-2.2,.04),(.9,0,.04)],[(.9,0,-.04),(.9,-2.2,-.04),(-.9,-2.2,-.04),(-.9,0,-.04)],[(-.9,0,.04),(-1.7,-.8,.04),(-1.3,-1.3,.04),(-.9,-.8,.04)],[(.9,-.8,.04),(1.3,-1.3,.04),(1.7,-.8,.04),(.9,0,.04)],[(-.9,-.8,-.04),(-1.3,-1.3,-.04),(-1.7,-.8,-.04),(-.9,0,-.04)],[(.9,0,-.04),(1.7,-.8,-.04),(1.3,-1.3,-.04),(.9,-.8,-.04)])]
    N('gown'); lathe('cloth','paintw',0,0,0,[(.95,0),(1.15,-.55),(2.0,-1.5),(2.9,-2.5),(3.5,-3.0),(3.6,-3.12),(3.4,-3.12)],seg=26); [tube('cloth','white',[(r*cos(t),y,r*sin(t)) for t in np.linspace(0,2*pi,27)],.10,6) for r,y in((2.05,-1.5),(2.95,-2.5),(3.55,-3.05))]
    N('gownsail'); sailmesh(0,0,7.5,5.0,-9.5,0,1.7,col='paintw')   # the dress as a sail, hangs from the beam
    N('veil'); lathe('cloth','paintw',0,0,0,[(.05,.95),(.62,.80),(.86,.25),(1.0,-.9),(1.15,-1.8)],seg=18)
    N('cake'); [tube('paint',c,[(0,y,0),(0,y+.9,0)],r,18) for c,y,r in(('paintw',0,1.5),('cream',.9,1.1),('paintw',1.8,.7))]; [ball('plain','red',1.3*cos(a),.95,1.3*sin(a),.13,seg=6) for a in np.arange(0,6.2,.7)]
    N('table'); box('plank','wood',0,3.05,0,5.2,.24,3.2,uv=.5); [box('hullwood','dwood',x,1.5,z,.3,3.,.3) for x in(-2.3,2.3) for z in(-1.3,1.3)]; box('cloth','white',0,3.2,0,5.5,.06,3.5); box('cloth','white',0,2.8,-1.76,5.5,.8,.04)
    N('arch'); a_=[(-4,0,0),(-4,6.5,0)]+[(-4*cos(t),6.5+3.4*sin(t),0) for t in np.linspace(.2,pi-.2,11)]+[(4,6.5,0),(4,0,0)]; tube('bark','white',a_,.24,8)
    for p,q in zip(a_,a_[1:]):
        for t in np.linspace(0,1,max(2,int(np.linalg.norm(np.subtract(p,q))/.7))): x,y,z=np.array(p)+(np.array(q)-p)*t; ball('grass',(92,146,62),x+R.uniform(-.1,.1),y,z-.1,.44,seg=8); ball('plain',['white','lemon','yellow'][R.integers(3)],x+R.uniform(-.3,.3),y+R.uniform(-.3,.3),z-.45,.15,seg=6)
    N('board'); box('hullwood','dwood',0,4.6,.08,6.6,4.6,.16); box('paint',(48,84,70),0,4.6,-.04,6.0,4.0,.12); sign('words',I,0,4.6,-.12,5.8,3.8,-1); [box('hullwood','dwood',x,2.6,.3,.3,5.2,.3) for x in(-2.6,2.6)]
    N('drawing'); box('plain','cream',0,0,0,3.6,2.7,.06); sign('fishmayor',I,0,0,-.05,3.5,2.6,-1)
    N('welcome'); box('hullwood','cream',0,0,0,7.,2.4,.2); sign('welcome',I,0,0,-.12,6.8,2.2,-1)
    N('stepladder'); [tube('hullwood','wood',[(x,0,z),(x*.6,6.5,0)],.16,6) for x in(-1.2,1.2) for z in(-1.4,1.4)]; [box('hullwood','wood',0,y,-1.4*(1-y/6.5),2.2*(1-.4*y/6.5),.14,.5) for y in(1.3,2.6,3.9,5.2)]; box('hullwood','wood',0,6.5,0,1.6,.18,1.2)
    N('brush'); tube('hullwood','wood',[(0,-.5,0),(0,.5,0)],.09,8); box('cloth','red',0,.78,0,.36,.6,.16)
    N('toothbrush'); box('plain','skyb',0,0,0,.14,1.5,.12); box('plain','white',0,.62,-.16,.13,.42,.2)
    N('rowboat'); rowboat_()
    N('barrel'); tube('hullwood','wood',[(0,0,0),(0,1.55,0),(0,3.1,0)],1.12,16); lathe('iron','iron',0,.6,0,[(1.12,0),(1.18,0),(1.18,.2),(1.12,.2)]); lathe('iron','iron',0,2.3,0,[(1.12,0),(1.18,0),(1.18,.2),(1.12,.2)])
    N('fish'); ball('paint','fish',0,0,0,.55,sy=.8); poly('paint','fish',[(.4,0,0),(1.1,.45,0),(1.1,-.45,0)]); poly('paint','fish',[(1.1,-.45,0),(1.1,.45,0),(.4,0,0)]); [ball('plain','white',-.34,.14,z,.15,seg=8) for z in(-.36,.36)]; [ball('plain','black',-.42,.14,z*1.18,.08,seg=6) for z in(-.36,.36)]
    N('clippers'); box('paint','steel',0,0,0,.42,1.1,.34); box('iron','iron',0,.68,-.04,.46,.24,.2)
    N('sandwich'); [box('paint',c,0,y,0,1.1+d,h,.9+d) for c,y,h,d in(('bread',-.165,.15,0),('lime',-.045,.11,.07),('red',.06,.12,.03),('bread',.20,.17,0))]
    N('halfsandwich'); [box('paint',c,0,y,0,.55+d,h,.9+d) for c,y,h,d in(('bread',-.165,.15,0),('lime',-.045,.11,.07),('red',.06,.12,.03),('bread',.20,.17,0))]
    N('pot'); lathe('iron','pot',0,0,0,[(.02,1.25),(.95,1.25),(1.06,1.15),(1.06,.0),(1.16,-.06),(1.0,-.06)]); [box('iron','coal',x,.45,0,.5,.18,.3) for x in(-1.25,1.25)]
    N('ladder'); [box('iron','red',x,0,-5,.28,.5,10.) for x in(-1.3,1.3)]; [tube('iron','steel',[(-1.3,.05,-z),(1.3,.05,-z)],.12,8) for z in np.arange(.7,10,1.4)]   # one 10 stud piece along -z
    N('picnic'); [box('cloth',('red' if (i+j)%2 else 'white'),-2.4+i*1.2,.03,-1.8+j*1.2,1.2,.05,1.2) for i in range(5) for j in range(4)]; box('hullwood','straw',1.2,.5,.6,1.5,.9,1.0); [tube('paint','white',[(x,.06,z),(x,.12,z)],.5,14) for x,z in((-1.4,-.8),(.2,-1.2),(-.8,.8))]
    N('bellrope'); tube('cloth','rope',[(0,0,0),(0,-3.2,0)],.1,8); ball('cloth','rope',0,-3.3,0,.24)
    N('plate'); lathe('paint','white',0,0,0,[(.02,.05),(.5,.05),(.85,.18),(.88,.14),(.5,0),(.02,0)])
    N('bench4'); box('plank','wood',0,1.9,0,9,.3,1.6,uv=.5); [box('hullwood','dwood',x,.95,0,.3,1.9,1.3) for x in(-4,0,4)]
    N('napkin'); poly('cloth','paintw',[(-1,0,0),(0,-1.25,-.12),(1,0,0)]); poly('cloth','paintw',[(1,0,0),(0,-1.25,-.12),(-1,0,0)])   # unit size, scaled for the giant
    N('sailroll'); tube('cloth','sail',[(x,.35*sin(x*.5)*.3,0) for x in np.linspace(-56,56,31)],3.0,14); [tube('cloth','rope',[(x-.25,0,0),(x+.25,0,0)],3.25,14) for x in range(-48,49,16)]
    N('plankbit'); box('hullwood','red',0,0,0,2.6,.3,.7)
    N('drop'); ball('plain',(190,214,236),0,0,0,.5,sy=1.35,seg=8)
    return {k:v for k,v in P.items()}
def rowboat_():
    w=lambda t:4.6*(1-abs(t)**2.6)+.2; Sx=np.linspace(-1,1,17); V=np.linspace(0,1,7); f=lambda t,v,o:(o*w(t)*cos(v*pi/2)**.7,3.6-3.6*sin(v*pi/2)*(1-.35*abs(t)**3)+1.0*abs(t)**3,t*11.)
    for o in(1,-1):
        for a,b in zip(Sx,Sx[1:]):
            for i in range(6): g=[f(a,V[i],o),f(b,V[i],o),f(b,V[i+1],o),f(a,V[i+1],o)]; quad('hullwood','cream' if i==0 else 'red',g,(o,-.5,0),a*11,b*11,V[i]*8,V[i+1]*8); quad('hullwood','wood',[(p-o*.2,q+.2,r_) for p,q,r_ in g],(-o,.5,0),a*11,b*11,V[i]*8,V[i+1]*8)
        tube('bark','dwood',[f(t,0,o) for t in Sx],.3,8)
    for t in(-.45,.05,.5): box('plank','wood',0,2.9,t*11,w(t)*1.85,.3,1.5,uv=.5)
