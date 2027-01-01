from geo import *
import sys
from PIL import Image
# palette: 16 x 16 flat colours with a little noise
PAL={}
def pal(name,rgb): PAL[name]=(len(PAL),rgb)
for n,c in dict(brass=(168,124,58),brassd=(112,80,38),iron=(34,36,40),black=(24,24,28),cream=(222,212,190),china=(214,220,226),chinab=(52,78,136),olive=(74,82,52),navy=(34,42,70),leaf=(58,96,52),leaf2=(82,122,62),leaf3=(44,76,44),soil=(58,42,32),clay=(150,92,66),paper=(230,222,204),phone=(30,30,34),shoe1=(98,62,40),shoe2=(66,72,84),shoe3=(200,196,186),shoe4=(120,48,44),bag=(42,56,92),basket=(150,112,68),basketd=(110,80,48),gold=(186,140,62),goldd=(122,86,38),dial=(236,226,200),glass=(120,146,170),umb1=(28,34,58),umb2=(76,30,34),umb3=(36,56,46),kitch=(120,132,128),kitchd=(86,96,94),sofa=(92,70,60),bone=(236,228,210),rope=(156,116,60),darkred=(60,6,10),blackred=(26,3,6),pearl=(240,236,226),skin=(250,222,202),blond=(246,214,132),greenp=(52,104,70),greenl=(120,176,104),yellow=(246,196,52)).items(): pal(n,c)
S=16
def sw(n): k=PAL[n][0]; return ((k%S+.5)/S,1-(k//S+.5)/S)
rng=np.random.default_rng(5)
A=np.zeros((512,512,3)); 
for n,(k,c) in PAL.items(): A[k//S*32:k//S*32+32,k%S*32:k%S*32+32]=c
A*=1+.03*rng.standard_normal((512,512,1)); Image.fromarray(np.clip(A,0,255).astype('u1')).save('/tmp/pv/tex/sh_pal_c.png')
# ---- no two boxes may show a face in the same plane (that flickers): every new box is made a little smaller where an older one of its group already lies
import geo; _box=geo.box; REG={}; GRP=['house']; SHR=[0]
def box(M,size,m,uv=.125,bev=.05,sw=None,uvoff=(0,0),grain=None):
    R_=m[:3,:3]
    if np.allclose(np.abs(R_).max(0),1,atol=1e-6) and np.allclose(np.abs(R_).sum(0),1,atol=1e-6):
        h=np.abs(R_)@(np.array(size,float)/2); lo,hi=m[:3,3]-h,m[:3,3]+h; L=REG.setdefault(GRP[0],[])
        for _ in range(40):
            hit=False
            for (l2,h2) in L:
                if (np.minimum(hi,h2)-np.maximum(lo,l2)<-.004).any(): continue
                for ax in range(3):
                    o=[k for k in range(3) if k!=ax]
                    if any(min(hi[k],h2[k])-max(lo[k],l2[k])<.004 for k in o): continue
                    if hi[ax]-lo[ax]<.045: continue
                    if abs(hi[ax]-h2[ax])<.025: hi[ax]=h2[ax]-.03; hit=True
                    if abs(lo[ax]-l2[ax])<.025: lo[ax]=l2[ax]+.03; hit=True
            if not hit: break
            SHR[0]+=1
        L.append((lo.copy(),hi.copy())); m=m.copy(); m[:3,3]=(lo+hi)/2; size=np.abs(R_).T@(hi-lo)
    _box(M,size,m,uv,bev,sw,uvoff,grain)
XW,ZB,ZF,YC,YS=18.2,39.2,-12.,20.16,27.
G={}
def g(n,tex):
    if n not in G: G[n]=(Mesh(),tex)
    return G[n][0]
IN=T() 
# ---- frames for the four walls: local x along the wall, y up, z = out of the wall into the room
WALL={'back':T(0,0,ZB)@Ry(180),'left':T(XW,0,0)@Ry(-90),'right':T(-XW,0,0)@Ry(90),'front':T(0,0,ZF)}
# back: local x = -X ; left: local x = z ; right: local x = -z ; front: local x = X
def wb(side,x0,x1,y0,y1,d0,d1,tex,mat,uv,bev=.03,grain=None,off=(0,0)):
    box(g(side+'_'+mat,tex),(x1-x0,y1-y0,d1-d0),WALL[side]@T((x0+x1)/2,(y0+y1)/2,(d0+d1)/2),uv,bev,grain=grain,uvoff=(((x0+x1)/2)*uv+off[0],((y0+y1)/2)*uv+off[1]))
PU=1/7.6
OPN={'back':[(-9.24,-3.08,0,10.64),(2.24,15.68,2.24,16.8)],'right':[(-7.4,-1.0,0,11.0)],'front':[(-6.4,6.4,0,13.2)],'left':[]}
def paper(side,x0,x1,y0,y1): # the wallpaper ends behind the white frames, never level with them
    g_=.34
    for a,b,c,d in OPN[side]:
        if y0<d and y1>c+.5:
            if abs(x1-a)<1e-6: x1-=g_
            if abs(x0-b)<1e-6: x0+=g_
        if x0>=a-1e-6 and x1<=b+1e-6 and abs(y0-d)<1e-6: y0+=g_; x0-=g_; x1+=g_
    if abs(y0-5.6)<1e-6: y0=5.42
    wb(side,x0,x1,y0,y1,-.90,0,'sh_damask','paper',PU,0)
def white(side,x0,x1,y0,y1,d0,d1,bev=.04): wb(side,x0,x1,y0,y1,d0,d1,'sh_white','white',.125,bev,grain=1 if y1-y0>x1-x0 else 0,off=(rng.random(),rng.random()))
def dado(side,x0,x1,top=5.6):
    white(side,x0,x1,0,top,-1,.10,0); white(side,x0,x1,0,.95,.10,.32); white(side,x0,x1,.95,1.10,.10,.22,.06); white(side,x0,x1,top,top+.16,-.2,.42,.05); white(side,x0,x1,top-.28,top,.0,.24,.08)
    n=max(1,round((x1-x0)/4.4)); w=(x1-x0)/n
    for k in range(n):
        a,b=x0+k*w+.42,x0+(k+1)*w-.42; y0,y1=1.55,top-.72
        if b-a<.8: continue
        for q in ((a,b,y0,y0+.16),(a,b,y1-.16,y1),(a,a+.16,y0,y1),(b-.16,b,y0,y1)): white(side,q[0],q[1],q[2],q[3],.08,.20,.05)
        white(side,a+.42,b-.42,y0+.42,y1-.42,.06,.15,.07)
CORN=[(0,-1.25),(.14,-1.25),(.14,-1.05),(.30,-.98),(.34,-.80),(.62,-.52),(.92,-.34),(1.02,-.30),(1.02,-.14),(1.18,-.10),(1.18,0)]
def cornice(side,x0,x1,y=YC): # moulding along the wall under the ceiling
    M=g(side+'_white','sh_white'); extr(M,[(a[0],y+a[1]) for a in CORN],x1-x0,WALL[side]@T(x0,0,0)@np.array([[0,0,1,0],[0,1,0,0],[1,0,0,0],[0,0,0,1.]]))
# ================= back wall. local x = -X. door: X 3.08..9.24 -> local -9.24..-3.08 ; window: X -15.68..-2.24 -> local 2.24..15.68
D0,D1,DH=-9.24,-3.08,10.64; W0,W1,WY0,WY1=2.24,15.68,2.24,16.8; STX=13.2
for a,b,c,d in ((-XW-1,D0,5.6,YS),(D0,D1,DH,YS),(D1,W0,5.6,YS),(W0,W1,WY1,YS),(W1,XW+1,5.6,YS)): paper('back',a,b,c,d)
dado('back',-STX,D0-.9); dado('back',D1+.9,W0-.0); dado('back',W1,XW)
white('back',W0,W1,0,WY0,-1,.10,0); white('back',W0-.95,W1+.95,WY0-.34,WY0,-.6,.95,.10); white('back',W0-.7,W1+.7,WY0-.62,WY0-.34,.05,.55,.08); white('back',W0,W1,0,.95,.10,.32)
for k in range(3):
    a=W0+.3+k*4.34;b=a+4.14
    for q in ((a,b,1.10,1.24),(a,b,1.42,1.56)): white('back',*q,.08,.18,.05)
for a,b in ((D0-.95,D0),(D1,D1+.95)): white('back',a,b,0,DH+.05,-1.0,.30,.06); white('back',a+.18,b-.18,1.2,DH-.2,.28,.42,.06); white('back',a-.06,b+.06,0,1.15,.0,.46,.05)
white('back',D0-.95,D1+.95,DH,DH+.95,-1.0,.30,.06); white('back',D0-1.15,D1+1.15,DH+.95,DH+1.2,-.2,.62,.08); white('back',D0-.7,D1+.7,DH+.2,DH+.75,.28,.40,.06)
white('back',D0,D1,-.02,.16,-1.0,-.1,.04)
for a,b in ((W0-.85,W0),(W1,W1+.85)): white('back',a,b,WY0,WY1+.05,-1.0,.28,.06); white('back',a+.18,b-.18,WY0+.3,WY1-.2,.26,.38,.06)
white('back',W0-.85,W1+.85,WY1,WY1+.9,-1.0,.28,.06); white('back',W0-1.05,W1+1.05,WY1+.9,WY1+1.12,-.2,.55,.08)
cornice('back',-STX,XW)
# window: outer sash (white), muntins (iron), bars outside
def pipe(M,a,b,r,s,seg=10): tube(M,[np.array(a)+(np.array(b)-np.array(a))*k/6 for k in range(7)],r,seg,None,(1,1),sw(s))
wz=ZB+.55
M=g('mid_sash','sh_white')
for (cx,cy,w,h) in ((-8.96,WY0+.3,13.44,.6),(-8.96,WY1-.3,13.44,.6),(-2.54,9.52,.6,14.56),(-15.38,9.52,.6,14.56)): box(M,(w,h,.5),T(cx,cy,wz),.125,.05)
def muntins(name,broken):
    M=g(name,'sh_white'); L=[-6.80,-11.12]; Y=[12.9]; r2=np.random.default_rng(3)
    for x in L:
        if not broken: box(M,(.34,13.5,.30),T(x,9.52,wz),.125,.07,grain=1); box(M,(.16,13.5,.44),T(x,9.52,wz),.125,.05,grain=1)
        else: n=r2.uniform(.5,1.0); box(M,(.34,n,.30),T(x,WY1-.55-n/2,wz),.125,.07,grain=1); box(M,(.16,.5,.2),T(x+.05,WY1-.55-n-.12,wz)@Rz(14),.125,.03,grain=1)
    for y in Y:
        if not broken: box(M,(12.4,.34,.26),T(-8.96,y,wz),.125,.07,grain=0); box(M,(12.4,.16,.40),T(-8.96,y,wz),.125,.05,grain=0)
        elif y>9:
            for x0,s in ((-2.80,-1),(-15.12,1)): n=r2.uniform(.35,.6); box(M,(n,.34,.26),T(x0+s*n/2,y,wz),.125,.07,grain=0)
GRP[0]='m1'; muntins('mid_munt',False); GRP[0]='m2'; muntins('mid_muntB',True)
def bars(name,broken): # only a low iron flower rail under the sill outside, nobody touches it
    M=g(name,'sh_pal'); z=ZB+1.55
    for y in (.6,1.5): box(M,(12.6,.12,.12),T(-8.96,y,z),sw=sw('iron'),bev=.03)
    for k in range(13): box(M,(.10,.9,.08),T(-8.96-6.2+k*12.4/12,1.05,z),sw=sw('iron'),bev=.02)
GRP[0]='b1'; bars('mid_bars',False); GRP[0]='b2'; bars('mid_barsB',True)
# glass that is left in the broken window: jagged teeth all round
GRP[0]='house'; M=g('mid_teeth','sh_pal'); r2=np.random.default_rng(12)
def tooth(a,b,c): 
    a,b,c=[np.array(q,float) for q in (a,b,c)]; n=np.array([0,0,-1.]); P=[a,b,c]; M.add(P+[p+[0,0,.05] for p in P],[n]*3+[-n]*3,[sw('glass')]*6,[(0,1,2),(3,5,4)])
xs=np.linspace(-2.84,-15.08,15)
for y0,s in ((WY1-.6,-1),):
    for k in range(14): tooth((xs[k],y0,wz+.012*(k%2)),(xs[k+1],y0,wz+.012*(k%2)),(xs[k]+(xs[k+1]-xs[k])*r2.uniform(.2,.8),y0+s*r2.uniform(.25,1.0),wz+.012*(k%2)))
ys=np.linspace(11.9,WY1-.7,6)
for x0,s in ((-2.84,-1),(-15.08,1)):
    for k in range(5): tooth((x0,ys[k],wz),(x0,ys[k+1],wz),(x0+s*r2.uniform(.25,.7),ys[k]+(ys[k+1]-ys[k])*r2.uniform(.2,.8),wz))
# curtains
def curtain(x0,x1,sgn):
    M=g('back_curt','sh_cloth'); yt,yb,yk=17.75,.25,7.0; z0=ZB-1.15
    def f(u,v):
        y=yt+(yb-yt)*v; tk=np.exp(-((y-yk)/2.3)**2)*.62; xo=x0 if sgn>0 else x1; w=(x1-x0)*(1-tk); xc=xo+sgn*w*u if sgn>0 else xo-w*u
        a=u*2*pi*5.5; amp=.34*(1-.45*tk)*(1+.15*sin(y*.9)); return (xc+.10*sin(a*2+y*.3),y,z0-amp*sin(a+.35*sin(y*.55))-.12*v)
    surf(M,f,66,34,None,(2.2,4.4)); surf(M,lambda u,v:np.array(f(u,v))+[0,0,.07],66,34,None,(2.2,4.4),flip=True)
    q=g('back_pal','sh_pal'); wk=(x1-x0)*.38; cx=(x0+wk/2) if sgn>0 else (x1-wk/2)
    tube(q,[(cx+(wk/2+.14)*cos(t),7.0+.10*sin(t*2)-.12*cos(t)*sgn,z0+.60*sin(t)) for t in np.linspace(0,2*pi,25)],.12,8,None,(1,1),sw('rope'))
    tx=cx+(wk/2)*sgn*.6; lathe(q,[(0,.2),(.18,.12),(.2,-.05),(.12,-.2),(.24,-.35),(.30,-1.2),(0,-1.22)][::-1],10,T(tx,6.7,z0-.72),sw=sw('rope'))
curtain(-2.55,.35,-1); curtain(-18.0,-15.35,1)
q=g('back_pal','sh_pal'); tube(q,[(x,17.95,ZB-1.15) for x in np.linspace(.9,-18.1,9)],.16,10,None,(1,1),sw('brass'))
for x in (1.05,): lathe(q,[(0,.34),(.2,.3),(.34,0),(.2,-.3),(0,-.34)][::-1],12,T(x,17.95,ZB-1.15),sw=sw('brass'))
for x in np.linspace(.2,-2.4,6): pass
for x in (.6,-8.96,-17.6): box(q,(.2,.2,1.2),T(x,17.95,ZB-.6),sw=sw('brass'),bev=.04)
# switch plate, coat hooks with two coats
box(q,(.62,.92,.10),T(1.15,6.9,ZB-.05),sw=sw('brass'),bev=.04)
box(g('back_wood','sh_wood'),(2.7,.62,.22),T(11.55,8.6,ZB-.11),1/6,.05,grain=0)
for x in (10.65,11.55,12.45): tube(q,[(x,8.55+.02*t*t-.10*t,ZB-.2-.62*sin(t/8*pi/2)) for t in range(9)],.06,6,None,(1,1),sw('brass')); lathe(q,[(0,.13),(.12,.05),(.12,-.05),(0,-.13)][::-1],8,T(x,8.62,ZB-.86),sw=sw('brass'))
def hung(M,x,col,w,L,ph):
    def f(u,v): a=2*pi*u; r=(.18+.82*min(1,v*3.2)**.6); fold=.10*sin(a*6+ph)*v; return (x+(w*r+fold)*cos(a),8.35-L*v,ZB-.62+(.42*r+fold*.6)*sin(a))
    surf(M,f,40,14,None,sw=sw(col),closeu=True)
    for s in (-1,1): surf(M,lambda u,v:(x+s*(w*.78+.18*v)+ (.27-.05*v)*cos(2*pi*u),7.75-L*.72*v,ZB-.72+(.25+.03*sin(v*9))*sin(2*pi*u)),14,10,None,sw=sw(col),closeu=True)
hung(q,10.95,'olive',.62,4.7,0); hung(q,12.20,'navy',.58,4.2,1.3)
# umbrella stand with two umbrellas (the third one is its own mesh)
lathe(q,[(0,.05),(.66,.05),(.72,.3),(.66,.8),(.74,2.2),(.66,2.95),(.72,3.1),(.62,3.1),(.60,.4),(0,.4)],20,T(11.7,0,36.6),sw=sw('china'))
for k in range(3): lathe(q,[(.735,.0),(.755,.12),(.735,.24)],20,T(11.7,.55+k*1.0,36.6),sw=sw('chinab'))
def umb(M,m,c):
    lathe(M,[(0,-2.4),(.05,-2.3),(.07,-1.9),(.24,.9),(.27,1.3),(.10,1.7),(.05,1.75),(.05,2.3)],10,m,sw=sw(c)); tube(M,[(0,2.2,0),(0,2.6,0),(0,2.9,0)]+[(.28-.28*cos(t),2.95+.28*sin(t),0) for t in np.linspace(.2,pi*1.05,9)],.075,8,m,(1,1),sw('shoe1'))
umb(q,T(11.45,2.75,36.4)@Rz(5)@Ry(40),'umb1'); umb(q,T(11.95,2.75,36.75)@Rz(-6)@Ry(200),'umb2'); M=g('own_umb','sh_pal'); umb(M,T(),'umb3')
# door mat
box(g('mid_pal','sh_pal'),(5.6,.10,2.6),T(6.16,.06,36.9),sw=sw('basketd'),bev=.03)
for k in range(18): box(g('mid_pal','sh_pal'),(.10,.05,2.4),T(3.7+k*.29,.12,36.9),sw=sw('basket'),bev=0)
# ================= door (own mesh, hinge at X = 9.24, its leaf runs to -X). local origin = hinge on the floor
GRP[0]='door'; M=g('own_door','sh_navy'); W_=6.10; t=.34
def dr(x0,x1,y0,y1,z0=-t/2,z1=t/2,bev=.04): box(M,(x1-x0,y1-y0,z1-z0),T(-(x0+x1)/2,(y0+y1)/2,(z0+z1)/2),.125,bev,grain=1)
SL0,SL1,SY0,SY1=2.15,3.95,4.02,4.42 # the mail slot
dr(0,.95,.06,10.6); dr(W_-.95,W_,.06,10.6); dr(.95,W_-.95,9.7,10.6); dr(.95,W_-.95,.06,1.2); dr(.95,W_-.95,3.55,SY0); dr(.95,W_-.95,SY1,5.05); dr(.95,SL0,SY0,SY1,bev=0); dr(SL1,W_-.95,SY0,SY1,bev=0)
dr(2.85,3.25,1.2,3.55); 
for a,b in ((.95,2.85),(3.25,W_-.95)): dr(a,b,1.2,3.55,-.07,.07,0); dr(a+.35,b-.35,1.55,3.2,-.14,.14,.09)
for q4 in ((.95,W_-.95,5.05,5.25),(.95,W_-.95,9.5,9.7),(.95,1.15,5.05,9.7),(W_-1.15,W_-.95,5.05,9.7)): dr(*q4,-.21,.21,.05)
for z_ in (-.10,.10): # glazing bars on both sides of the frosted glass
    dr(2.98,3.12,5.22,9.53,z_-.045,z_+.045,.02); dr(1.12,W_-1.12,7.30,7.44,z_-.040,z_+.040,.02)
q=g('own_doorB','sh_pal')
def pb(x,y,z,w,h,d,c,bev=.03): box(q,(w,h,d),T(-x,y,z),sw=sw(c),bev=bev)
for z in (-.19,.19):
    for a in ((3.05,4.50,2.3,.16),(3.05,3.94,2.3,.16),(1.98,4.22,.16,.72),(4.12,4.22,.16,.72)): pb(a[0],a[1],z,a[2],a[3],.06,'brass')
pb(5.62,5.0,-.20,.5,1.5,.08,'brass'); lathe(q,[(0,0),(.22,.02),(.14,.12),(.14,.3),(.32,.42),(.36,.6),(.28,.76),(0,.8)],14,T(-5.62,4.75,-.22)@Rx(-90),sw=sw('brass')); pb(5.62,5.42,-.26,.10,.34,.06,'black'); lathe(q,[(0,0),(.22,.02),(.14,.12),(.14,.3),(.32,.42),(.36,.6),(.28,.76),(0,.8)],14,T(-5.62,4.75,.22)@Rx(90),sw=sw('brass'))
pb(5.55,7.2,-.21,.72,.5,.10,'brass')
tube(q,[(-5.4-.9*t2+0,7.15-.75*sin(pi*t2),-.36-.06*sin(pi*t2)) for t2 in np.linspace(0,1,13)],.06,6,None,(1,1),sw('brassd'))
for y in (1.4,5.3,9.2): pb(-.02,y,-.14,.18,.9,.14,'brass')
GRP[0]='flap'; M=g('own_flap','sh_pal'); box(M,(1.76,.44,.06),T(0,-.21,0),sw=sw('brass'),bev=.02); box(M,(.5,.08,.10),T(0,-.34,-.05),sw=sw('brassd'),bev=.02)
GRP[0]='house'
# ================= left wall with stairs. local x = z
paper('left',ZF-1,ZB,0,YS)
NS=22; RISE,RUN=.94,1.24; SZ0=10.4
M=g('left_wood','sh_wood'); W2=g('left_white','sh_white'); RU=g('left_runner','sh_runner')
xs0,xs1=STX,XW; xm=(xs0+xs1)/2; ws=xs1-xs0
def zc(k): return SZ0+k*RUN
for k in range(NS):
    y=(k+1)*RISE; z=zc(k); box(W2,(ws-.16,RISE-.12,.14),T(xm+.06,y-RISE/2-.06,z+.07),.125,.02); box(M,(ws-.16,.14,RUN+.22),T(xm+.06,y-.07,z+RUN/2-.05),1/6,.05,grain=0)
    # runner over tread and riser
    rx0,rx1=xm-1.55,xm+1.55; P=[]; prof=[(y-RISE,z-.03),(y-.16,z-.03),(y-.13,z-.20),(y-.03,z-.23),(y+.035,z-.16),(y+.035,z+RUN-.04)]
    s=0
    for j in range(len(prof)-1):
        (y0,z0),(y1,z1)=prof[j],prof[j+1]; l=((y1-y0)**2+(z1-z0)**2)**.5; s0=(k*2.2+s)/3.1; s+=l; s1=(k*2.2+s)/3.1; n=np.array([0,(z1-z0),-(y1-y0)]); RU.add([(rx0,y0,z0),(rx1,y0,z0),(rx1,y1,z1),(rx0,y1,z1)],[n]*4,[(0,s0),(1,s0),(1,s1),(0,s1)],[(0,2,1),(0,3,2)])
    tube(g('left_pal','sh_pal'),[(x,y-RISE+.06,z-.09) for x in np.linspace(rx0-.25,rx1+.25,3)],.05,6,None,(1,1),sw('brass'))
# stringer: closed white side under the stairs, X = STX, faces the room (-X)
def quad(M,P,n,uvf,tex=None): M.add(P,[n]*len(P),[uvf(p) for p in P],[(0,i,i+1) for i in range(1,len(P)-1)]+[(0,i+1,i) for i in range(1,len(P)-1)][:0])
uvw=lambda p:(p[2]*.125,p[1]*.125)
def slab(z0,z1,yf0,yf1,x,th=.14): # vertical board following two lines yf(z)
    P=[(x,yf0(z0),z0),(x,yf0(z1),z1),(x,yf1(z1),z1),(x,yf1(z0),z0)]; Pb=[(x+th,)+p[1:] for p in P]; nx=np.array([-1,0,0.]); W2.add(P,[nx]*4,[uvw(p) for p in P],[(0,2,1),(0,3,2)][::1]); 
    for i in range(4):
        a,b=P[i],P[(i+1)%4]; c,d=Pb[(i+1)%4],Pb[i]; e=np.subtract(b,a); n=np.cross(e,[1,0,0]); m=np.mean(P,0)
        if np.dot(n,np.subtract(a,m))<0:n=-n
        tr=[(0,1,2),(0,2,3)]
        if np.dot(np.cross(np.subtract(b,a),np.subtract(c,a)),n)<0: tr=[t[::-1] for t in tr]
        W2.add([a,b,c,d],[n]*4,[uvw(p) for p in (a,b,c,d)],tr)
line=lambda z:(z-SZ0)/RUN*RISE
ZT=ZB
ZK=SZ0+(YC-.62)/RISE*RUN
slab(SZ0-.2,ZK,lambda z:0,lambda z:line(z)+.62,STX,.12); slab(ZK,ZT,lambda z:0,lambda z:YC,STX,.12)
slab(SZ0-.1,ZT,lambda z:line(z)-.10,lambda z:line(z)+.98,STX-.12,.16)
slab(SZ0-.1,ZT,lambda z:line(z)+.90,lambda z:line(z)+1.10,STX-.22,.44)
slab(SZ0-.2,ZT,lambda z:0,lambda z:.95,STX-.20,.2)
for a,b in ((15.6,19.6),(20.4,24.4),(25.2,29.2),(30.0,34.0),(34.8,38.6)):
    lo=lambda z:1.55; hi=lambda z:min(line(z)-.75,14)
    if hi(a)<2.2: a=max(a,SZ0+3.1*RUN/RISE*1.0)
    slab(a,b,lo,lambda z:1.71,STX-.10,.1); slab(a,b,lambda z:hi(z)-.17,hi,STX-.10,.1); slab(a,a+.17,lo,hi,STX-.10,.1); slab(b-.17,b,lo,hi,STX-.10,.1)
# newel post, balusters, handrail
BAL=[(.20,0),(.20,.42),(.13,.50),(.17,.62),(.11,.72),(.15,1.0),(.19,1.35),(.15,1.75),(.10,2.2),(.09,2.45),(.14,2.55),(.09,2.65),(.13,2.8),(.13,3.12)]
NEW=[(.62,0),(.62,1.5),(.50,1.62),(.58,1.80),(.40,1.95),(.46,2.5),(.56,3.0),(.46,3.6),(.34,4.05),(.50,4.18),(.50,4.34)]
def lathe_sq(M,prof,seg,m): lathe(M,prof,seg,m,(.5,.9))
xb=STX+.06
for k in range(NS):
    for dz in (.32,.94):
        z=zc(k)+dz; y=line(z)+1.08
        if y+3.2<YS-3: lathe_sq(W2,BAL,8,T(xb,y,z))
for (z,y0) in ((SZ0-.55,0),):
    box(W2,(1.5,.5,1.5),T(xb,.25,z),.125,.06); box(W2,(1.24,2.9,1.24),T(xb,1.9,z),.125,.05,grain=1); 
    for fz in (0,90,180,270): box(W2,(.8,2.2,.08),T(xb,1.9,z)@Ry(fz)@T(0,0,.64),.125,.05,grain=1)
    box(W2,(1.36,.18,1.36),T(xb,3.42,z),.125,.06); lathe_sq(W2,[(a*1.0,b*.52) for a,b in NEW],16,T(xb,3.5,z)); box(W2,(1.16,.95,1.16),T(xb,6.2,z),.125,.05,grain=1); box(W2,(1.32,.16,1.32),T(xb,6.74,z),.125,.05); lathe(W2,[(.30,0),(.34,.12),(.24,.2),(.42,.42),(.52,.72),(.42,1.02),(.2,1.18),(0,1.22)],16,T(xb,6.8,z),(.5,.3))
HR=[(-.30,-.10),(-.34,.08),(-.24,.24),(-.10,.32),(.10,.32),(.24,.24),(.34,.08),(.30,-.10),(.16,-.22),(-.16,-.22),(-.30,-.10)]
z0,z1=SZ0-.2,ZT-1.0; L=((z1-z0)**2+(line(z1)-line(z0))**2)**.5; ang=np.degrees(np.arctan2(RISE,RUN)); extr(M,[(-a,b) for a,b in HR],L,T(xb,line(z0)+4.32,z0)@Rx(-ang)@np.diag([1.35,1.25,1,1.]),1/6)
# wall side: dado along the stairs, picture frames going up
slab(SZ0-.2,ZT,lambda z:line(z)+.3,lambda z:line(z)+1.3,XW-.14,.1); slab(SZ0-.2,ZT,lambda z:line(z)+5.0,lambda z:line(z)+5.3,XW-.24,.2)
def zdado(): 
    P=[(XW-.05,0,SZ0-.2),(XW-.05,0,ZT),(XW-.05,line(ZT)+5.1,ZT),(XW-.05,line(SZ0-.2)+5.1,SZ0-.2)]; W2.add(P,[(-1,0,0)]*4,[uvw(p) for p in P],[(0,2,1),(0,3,2)])
zdado(); dado('left',ZF,SZ0-.6); cornice('left',ZF,SZ0-.6)
FR=[]
def frame(side,x,y,w,h,mat='wood',pic='photo0'): # frame + place of the picture
    if mat=='wood': M2=g(side+'_wood','sh_wood'); kw=dict(uv=1/6)
    else: M2=g(side+'_pal','sh_pal'); kw=dict(sw=sw('gold'))
    b=.20 if mat=='wood' else .42
    for (cx,cy,ww,hh,gr) in ((0,h/2+b/2,w+2*b,b,0),(0,-h/2-b/2,w+2*b,b,0),(-w/2-b/2,0,b,h,1),(w/2+b/2,0,b,h,1)): box(M2,(ww,hh,.18),WALL[side]@T(x+cx,y+cy,.09),bev=.05,grain=gr,**kw)
    FR.append((side,WALL[side]@T(x,y,.05),w,h,pic))
for k,(z,dy,w,h) in enumerate(((13.5,9.4,2.0,2.6),(16.6,8.6,1.5,2.0),(18.9,10.2,2.4,1.8),(21.7,9.0,1.7,2.3),(24.4,8.3,2.0,1.6),(27.2,9.0,1.6,2.1))): frame('left',z,line(z)+dy-1.2,w,h,'wood',['photo0','photo1','photo3','photo2','photo1','photo3'][k])
for z,y,w,h,p in ((-8,11,3.4,4.2,'photo3'),(-2.5,12,2.6,2.0,'photo1'),(4.2,11.2,3.0,3.6,'photo0'),(7.6,9.4,1.6,2.0,'photo2')): frame('left',z,y,w,h,'wood',p)
frame('back',-.35-0,11.6,1.7,2.2,'wood','photo2')
# ================= right wall. local x = -z. kitchen door z 1..7.4
K0,K1=-7.4,-1.0
for a,b,c,d in ((-ZB,K0,5.6,YC+1),(K0,K1,11.0,YC+1),(K1,-ZF+1,5.6,YC+1)): paper('right',a,b,c,d)
dado('right',-ZB,K0-.9); dado('right',K1+.9,-ZF); cornice('right',-ZB,-ZF)
for a,b in ((K0-.9,K0),(K1,K1+.9)): white('right',a,b,0,11.05,-1,.30,.06); white('right',a+.18,b-.18,1.2,10.8,.28,.40,.06)
white('right',K0-.9,K1+.9,11,11.9,-1,.30,.06); white('right',K0-1.1,K1+1.1,11.9,12.12,-.2,.6,.08)
q=g('right_pal','sh_pal'); M=g('right_wood','sh_wood')
# kitchen behind it: cupboards, shelf, table edge
box(q,(.3,14,16),T(-30,7,4),sw=sw('kitch'),bev=0); box(q,(11,.3,16),T(-24.7,14,4),sw=sw('cream'),bev=0); box(q,(11,14,.3),T(-24.7,7,-4),sw=sw('kitch'),bev=0); box(q,(11,14,.3),T(-24.7,7,12),sw=sw('kitch'),bev=0); box(q,(11,.2,16),T(-24.7,-.1,4),sw=sw('kitchd'),bev=0)
for k in range(4): box(q,(2.2,4.2,3.4),T(-28.8,2.1,-1.6+k*3.6),sw=sw('cream'),bev=.08); box(q,(.1,3.2,2.6),T(-27.66,2.2,-1.6+k*3.6),sw=sw('kitch'),bev=.04); box(q,(1.4,3.0,3.3),T(-29.1,9.6,-1.6+k*3.6),sw=sw('cream'),bev=.08)
box(M,(2.6,.24,15),T(-28.7,4.35,4),1/6,.05,grain=2)
# hall table
tz=17.5
box(M,(3.0,.26,8.6),T(-16.55,4.95,tz),1/6,.08,grain=2); box(M,(2.5,1.15,7.9),T(-16.6,4.25,tz),1/6,.05,grain=2)
for k in (-1,0,1): box(M,(.12,.78,2.3),T(-15.32,4.25,tz+k*2.55),1/6,.05,grain=2); lathe(q,[(0,0),(.12,.02),(.07,.1),(.13,.2),(0,.28)],10,T(-15.27,4.25,tz+k*2.55)@Rz(90),sw=sw('brass'))
for dx in (-17.6,-15.6):
    for dz in (-3.6,3.6): lathe(M,[(.10,0),(.13,.3),(.10,.5),(.16,1.6),(.20,2.6),(.14,2.9),(.22,3.05),(.22,3.7)],10,T(dx,0,tz+dz),(.4,.6))
box(M,(2.3,.14,7.4),T(-16.6,.9,tz),1/6,.04,grain=2)
# on the table: lamp, telephone, bowl with keys, letters, photo, flowers; below: basket, books
def lamp(x,y,z): 
    lathe(q,[(0,0),(.42,0),(.42,.10),(.22,.2),(.5,.75),(.62,1.15),(.5,1.6),(.2,1.95),(.14,2.1),(.05,2.15),(.05,2.6)],18,T(x,y,z),sw=sw('china'))
    for k in range(9): a=k*40; box(q,(.10,.5,.04),T(x,y+1.15,z)@Ry(a)@T(0,0,.60),sw=sw('chinab'),bev=.02)
lamp(-16.7,5.08,20.6)
M3=g('mid_shade','sh_cloth'); lathe(M3,[(1.15,0),(1.17,.06),(.74,1.75),(.72,1.75),(1.12,.02)],22,T(-16.7,7.25,20.6),(5,1.2))
box(q,(1.3,.35,1.0),T(-16.6,5.27,18.2),sw=sw('phone'),bev=.12); box(q,(.9,.32,.7),T(-16.6,5.55,18.2),sw=sw('phone'),bev=.14); lathe(q,[(0,0),(.30,0),(.30,.05),(0,.06)],14,T(-16.05,5.55,18.2)@Rz(-62),sw=sw('brass')); tube(q,[(-16.6,5.98+.12*cos((t-.5)*pi),18.2+(t-.5)*1.7) for t in np.linspace(0,1,9)],.12,8,None,(1,1),sw('phone'))
for s in (-1,1): lathe(q,[(0,-.12),(.24,-.12),(.26,.06),(.1,.16),(0,.17)],12,T(-16.6,5.86,18.2+s*.86),sw=sw('phone'))
lathe(q,[(0,0),(.3,0),(.62,.22),(.70,.36),(.64,.34),(.3,.08),(0,.06)],18,T(-16.2,5.08,16.2),sw=sw('brassd'))
for k in range(5): box(q,(.10,.05,.5),T(-16.2+.18*cos(k*1.3),5.22+.04*k,16.2+.18*sin(k*1.3))@Ry(k*67)@Rx(8),sw=sw('brass' if k%2 else 'brassd'),bev=.01)
for k in range(4): box(q,(1.1,.035,.72),T(-16.5+.05*k,5.10+.04*k,14.9)@Ry(-8+7*k),sw=sw('paper'),bev=.005)
lathe(q,[(0,0),(.35,0),(.42,.5),(.30,1.1),(.36,1.35),(.30,1.35),(.24,1.1),(0,1.0)],14,T(-17.3,5.08,13.9),sw=sw('chinab'))
r3=np.random.default_rng(4)
for k in range(13): a,e=r3.uniform(0,6.28),r3.uniform(.2,1); p=(-17.3+.62*cos(a)*e,6.9+r3.uniform(-.1,.7),13.9+.62*sin(a)*e); lathe(q,[(0,-.14),(.20,-.10),(.27,.02),(.18,.12),(.05,.10),(0,.05)],9,T(*p)@Rx(r3.uniform(-40,40))@Rz(r3.uniform(-40,40)),sw=sw('pearl')); tube(q,[(-17.3,6.2,13.9),((p[0]-17.3)/2,(6.2+p[1])/2,(p[2]+13.9)/2),(p[0],p[1]-.1,p[2])],.03,5,None,(1,1),sw('leaf'))
box(q,(1.5,1.25,2.2),T(-16.5,1.6,15.4),sw=sw('basket'),bev=.12)
for k in range(4): box(q,(1.56,.08,2.26),T(-16.5,1.15+k*.3,15.4),sw=sw('basketd'),bev=.03)
for k,c in enumerate(('shoe4','navy','olive','shoe1','umb3')): box(q,(1.3,1.5,.32),T(-16.6,1.72,18.4+k*.36)@Rx(0),sw=sw(c),bev=.03)
# gold mirror
box(q,(.10,5.2,4.4),T(-XW+.12,11.0,tz),sw=sw('glass'),bev=.0)
for (y,z,h,w) in ((13.85,0,.6,5.6),(8.15,0,.6,5.6),(11.0,2.5,5.2,.6),(11.0,-2.5,5.2,.6)): box(q,(.42,h,w),T(-XW+.24,y,tz+z),sw=sw('gold'),bev=.14); box(q,(.5,h*.35 if h<1 else h,w*.35 if w<1 else w),T(-XW+.26,y,tz+z),sw=sw('goldd'),bev=.05)
for a in (-60,-30,0,30,60): surf(q,lambda u,v:(-XW+.45-.12*(2*u-1)**2,14.1+ (1.5*v)*cos(rad(a)) - (.32*sin(pi*v)*(2*u-1))*sin(rad(a)), tz+(1.5*v)*sin(rad(a))+(.32*sin(pi*v)*(2*u-1))*cos(rad(a))),4,6,None,sw=sw('gold')); surf(q,lambda u,v:(-XW+.44-.12*(2*u-1)**2,14.1+ (1.5*v)*cos(rad(a)) - (.32*sin(pi*v)*(2*u-1))*sin(rad(a)), tz+(1.5*v)*sin(rad(a))+(.32*sin(pi*v)*(2*u-1))*cos(rad(a))),4,6,None,sw=sw('gold'),flip=True)
# grandfather clock against the right wall
cz,cx=30.2,-16.55
def ck(y0,y1,w,d,bev=.08): box(M,(d,y1-y0,w),T(-XW+d/2+.05,(y0+y1)/2,cz),1/6,bev,grain=1)
ck(0,.5,3.6,2.3); ck(.5,3.2,3.2,2.0); ck(3.2,3.5,3.5,2.2); ck(3.5,10.4,2.3,1.6); ck(10.4,10.75,3.3,2.1); ck(10.75,14.4,3.0,1.9); ck(14.4,14.8,3.5,2.25); ck(14.8,15.2,2.6,1.6); 
for s in (-1,1): lathe(M,[(.16,0),(.16,.2),(.11,.3),(.11,3.2),(.16,3.3),(.16,3.5)],10,T(-XW+2.05,10.85,cz+s*1.36),(.4,.6)); lathe(q,[(0,0),(.14,.02),(.2,.2),(.1,.42),(0,.6)],10,T(-XW+1.4,15.0,cz+s*1.4),sw=sw('brass'))
lathe(q,[(0,0),(1.18,0),(1.22,.06),(1.18,.12),(0,.13)],26,T(-XW+1.94,12.6,cz)@Rz(-90),sw=sw('dial')); lathe(q,[(1.16,0),(1.32,.06),(1.30,.18),(1.16,.16)],26,T(-XW+1.94,12.6,cz)@Rz(-90),sw=sw('brass'))
for k in range(12): a=k*30; box(q,(.04,.26 if k%3 else .4,.07),T(-XW+2.10,12.6,cz)@Rx(a)@T(0,.90,0),sw=sw('black'),bev=.0)
box(q,(.05,.62,.12),T(-XW+2.13,12.6,cz)@Rx(-128)@T(0,.27,0),sw=sw('black'),bev=.01); box(q,(.05,.95,.08),T(-XW+2.16,12.6,cz)@Rx(0)@T(0,.42,0),sw=sw('black'),bev=.01)
box(q,(.06,5.2,1.3),T(-XW+1.64,7.1,cz),sw=sw('black'),bev=.02); tube(q,[(-XW+1.72,9.5-t,cz) for t in (0,1,2,3.4)],.05,6,None,(1,1),sw('brass')); lathe(q,[(0,0),(.42,.02),(.44,.08),(0,.12)],16,T(-XW+1.70,5.9,cz)@Rz(-90),sw=sw('brass'))
for y0,y1,w in ((4.2,9.9,1.6),): 
    for (yy,zz,h,ww) in ((9.8,0,.16,1.7),(4.35,0,.16,1.7),(7.07,.78,5.5,.16),(7.07,-.78,5.5,.16)): box(M,(.14,h,ww),T(-XW+1.70,yy,cz+zz),1/6,.04,grain=1)
box(M,(.10,1.8,2.2),T(-XW+2.08,1.85,cz),1/6,.06,grain=1)
# plants: on a stand near the window corner (right) and one near the camera (left)
def leafs(M,x,y,z,n,L,seed,cols=('leaf','leaf2','leaf3')):
    r=np.random.default_rng(seed)
    for k in range(n):
        a=r.uniform(0,2*pi); el=r.uniform(.25,1.25); l=L*r.uniform(.6,1); w=l*.17; dr_=r.uniform(.5,1.1); d=np.array([cos(a),0,sin(a)]); sd=np.array([-sin(a),0,cos(a)])
        def f(u,v): q_=v*l; h=q_*sin(el)-dr_*q_*q_/l*.55; o=q_*cos(el*.8); wd=w*sin(pi*min(1,.06+v*.94))**.8; return np.array([x,y,z])+d*o+np.array([0,h,0])+sd*(2*u-1)*wd+np.array([0,.10*l*abs(2*u-1)*.35,0])
        c=cols[k%len(cols)]; surf(M,f,2,7,None,sw=sw(c)); surf(M,f,2,7,None,sw=sw(c),flip=True)
def pot(M,x,y,z,s,c): lathe(M,[(0,0),(.5*s,0),(.72*s,.85*s),(.82*s,.9*s),(.82*s,1.08*s),(.68*s,1.08*s),(.66*s,.94*s),(0,.94*s)],18,T(x,y,z),sw=sw(c))
box(M,(1.9,.16,1.9),T(-16.7,3.3,25.6),1/6,.05); 
for a in (-1,1):
    for b in (-1,1): box(M,(.16,3.2,.16),T(-16.7+a*.7,1.6,25.6+b*.7),1/6,.03,grain=1)
pot(q,-16.7,3.38,25.6,.95,'chinab'); leafs(q,-16.7,4.4,25.6,34,2.0,2)
# ================= shoes, school bag beside the stairs
L_=g('left_pal','sh_pal')
box(M:=g('left_wood','sh_wood'),(1.5,.12,3.8),T(12.2,1.35,31.6),1/6,.04,grain=2); box(M,(1.5,.12,3.8),T(12.2,.35,31.6),1/6,.04,grain=2)
for z in (29.75,33.45): box(M,(1.5,1.7,.12),T(12.2,.85,z),1/6,.03,grain=1)
def shoe(x,y,z,c,a):
    m=T(x,y,z)@Ry(a); surf(L_,lambda u,v:(.26*(1-.25*(2*v-1)**2)*cos(2*pi*u),.16+.02+(.16+.14*max(0,.6-v))*(sin(2*pi*u)),(v-.5)*1.05),12,8,m,sw=sw(c),closeu=True); lathe(L_,[(0,0),(.22,.02),(.22,.4),(.17,.42)],10,m@T(0,.18,-.28),sw=sw(c)); box(L_,(.5,.10,1.1),m@T(0,.05,0),sw=sw('shoe3'),bev=.04)
for k,(y,z,c) in enumerate(((1.41,30.6,'shoe1'),(1.41,31.3,'shoe1'),(1.41,32.3,'shoe2'),(1.41,32.95,'shoe2'),(.41,30.6,'shoe3'),(.41,31.25,'shoe3'),(.41,32.4,'shoe4'),(.41,33.0,'shoe4'))): shoe(12.15,y,z,c,-92+k%3*4)
box(L_,(1.0,2.1,1.7),T(12.45,1.1,27.6)@Rz(-7),sw=sw('bag'),bev=.25); box(L_,(.5,1.1,1.3),T(11.85,.85,27.6)@Rz(-7),sw=sw('navy'),bev=.18); box(L_,(1.05,.10,1.75),T(12.42,1.55,27.6)@Rz(-7),sw=sw('brass'),bev=.02)
# ================= front wall with a wide arch, the living room behind it dark
A0,A1,AH=-6.4,6.4,13.2
for a,b,c,d in ((-XW-1,A0,5.6,YC+1),(A0,A1,AH,YC+1),(A1,XW+1,5.6,YC+1)): paper('front',a,b,c,d)
dado('front',-XW,A0-.9); dado('front',A1+.9,XW); cornice('front',-XW,XW)
for a,b in ((A0-.9,A0),(A1,A1+.9)): white('front',a,b,0,AH+.05,-1.2,.30,.06)
white('front',A0-.9,A1+.9,AH,AH+.95,-1.2,.30,.06); white('front',A0-1.15,A1+1.15,AH+.95,AH+1.2,-.2,.62,.08)
F_=g('front_pal','sh_pal'); 
for s,c in (((22,14,.3),'sofa'),((.3,14,14),'sofa'),((.3,14,14),'sofa')): pass
box(F_,(26,16,.3),T(0,8,-27),sw=sw('navy'),bev=0); box(F_,(.3,16,14),T(13,8,-20),sw=sw('navy'),bev=0); box(F_,(.3,16,14),T(-13,8,-20),sw=sw('navy'),bev=0); box(F_,(26,.3,14),T(0,16,-20),sw=sw('kitchd'),bev=0); box(F_,(26,.2,14.2),T(0,-.14,-20),sw=sw('shoe1'),bev=0)
box(F_,(9,1.6,3.4),T(-1,1.5,-23.4),sw=sw('sofa'),bev=.3); box(F_,(9,3.2,1.1),T(-1,3,-24.8),sw=sw('sofa'),bev=.35)
for s in (-1,1): box(F_,(1.2,2.7,3.6),T(-1+s*4.6,1.9,-23.4),sw=sw('sofa'),bev=.35); box(F_,(3.8,.9,3.0),T(-1+s*2.05,2.6,-23.1),sw=sw('basketd'),bev=.3)
frame('front',-11.8,11,3.2,2.4,'wood','photo1'); frame('front',11.8,11.4,2.6,3.4,'wood','photo0')
# ================= floor, ceiling, rosette, lantern
def plane(M,x0,x1,z0,z1,y,up,uv,n=1):
    P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]; M.add(P,[(0,up,0)]*4,[(p[0]*uv+.5,p[2]*uv) for p in P],[(0,2,1),(0,3,2)] if up>0 else [(0,1,2),(0,2,3)])
M=g('mid_tile','sh_tile'); 
for a in range(8):
    for b in range(10): plane(M,-19+a*4.75,-19+(a+1)*4.75,-13+b*5.4,-13+(b+1)*5.4,0,1,1/17)
plane(M,-19,19,-13,41,-.3,-1,1/17)
C_=g('mid_ceil','sh_plaster'); plane(C_,-XW-1,STX-.0,ZF-1,ZB+1,YC,-1,1/12); plane(C_,STX,XW+1,ZF-1,SZ0+3,YC,-1,1/12); plane(C_,STX-1,XW+1,SZ0+2,ZB+1,YS,-1,1/12)
W5=g('mid_white','sh_white'); 
for (cx,cz_,sx,szz) in ((STX+.05,24.5,.5,29.4),): box(W5,(sx,.9,szz),T(cx,YC+.1,cz_),.125,.06); box(W5,(.3,YS-YC,szz),T(cx,(YS+YC)/2,cz_),.125,0)
box(W5,(XW-STX+1,.9,.5),T((XW+STX)/2,YC+.1,SZ0+3),.125,.06); box(W5,(XW-STX+1,YS-YC,.3),T((XW+STX)/2,(YS+YC)/2,SZ0+2.9),.125,0)
LX,LZ=-1.0,20.0
lathe(W5,[(0,-.30),(.7,-.30),(.9,-.16),(1.3,-.22),(1.6,-.10),(2.1,-.20),(2.5,-.08),(3.1,-.16),(3.4,0)][::1],40,T(LX,YC,LZ),(9,1.2))
for k in range(16): a=k*22.5; surf(W5,lambda u,v:np.array([LX,YC-.20-.10*sin(pi*v)*(1-(2*u-1)**2),LZ])+np.array([cos(rad(a))*(1.5+1.3*v)-sin(rad(a))*(2*u-1)*.30*sin(pi*v),0,sin(rad(a))*(1.5+1.3*v)+cos(rad(a))*(2*u-1)*.30*sin(pi*v)]),4,6,None,(.3,.4),flip=True)
q=g('mid_lant','sh_pal'); ly=13.6
def hexa(r,y,h,t): 
    for k in range(6):
        a0,a1=k*pi/3,(k+1)*pi/3; p0,p1=np.array([r*cos(a0),0,r*sin(a0)]),np.array([r*cos(a1),0,r*sin(a1)]); c=(p0+p1)/2; box(q,(np.linalg.norm(p1-p0)+t*.6,h,t),T(LX+c[0],y,LZ+c[2])@Ry(-np.degrees(np.arctan2(p1[2]-p0[2],p1[0]-p0[0]))),sw=sw('brass'),bev=.02)
hexa(1.15,ly,.22,.18); hexa(1.15,ly+3.1,.22,.18); hexa(1.25,ly+3.3,.14,.2)
for k in range(6): a=k*pi/3; tube(q,[(LX+1.15*cos(a),ly+t,LZ+1.15*sin(a)) for t in (0,1.5,3.1)],.07,6,None,(1,1),sw('brass')); tube(q,[(LX+1.15*cos(a)*(1-t)**.7,ly+3.35+1.0*t,LZ+1.15*sin(a)*(1-t)**.7) for t in np.linspace(0,.96,7)],.055,6,None,(1,1),sw('brass')); lathe(q,[(0,0),(.09,.02),(.12,.14),(0,.3)],8,T(LX+1.25*cos(a),ly+3.35,LZ+1.25*sin(a)),sw=sw('brass'))
lathe(q,[(0,0),(.22,.04),(.3,.2),(.12,.36),(0,.4)],12,T(LX,ly+4.25,LZ),sw=sw('brass')); lathe(q,[(0,-.5),(.12,-.4),(.2,-.2),(.6,-.05),(1.05,.0),(1.05,.08),(0,.08)],18,T(LX,ly,LZ),sw=sw('brassd'))
for k in range(9): 
    y=ly+4.7+k*.235; tube(q,[(LX+(.10*cos(t) if k%2 else 0),y+.15*sin(t),LZ+(0 if k%2 else .10*cos(t))) for t in np.linspace(0,2*pi,9)],.03,5,None,(1,1),sw('brass'))
for k in range(3): a=k*2*pi/3+.4; tube(q,[(LX+.0,ly+.15,LZ),(LX+.2*cos(a),ly+.3,LZ+.2*sin(a)),(LX+.42*cos(a),ly+.5,LZ+.42*sin(a)),(LX+.42*cos(a),ly+.8,LZ+.42*sin(a))],.05,6,None,(1,1),sw('brass')); lathe(q,[(0,0),(.10,0),(.10,1.0),(0,1.0)],10,T(LX+.42*cos(a),ly+.8,LZ+.42*sin(a)),sw=sw('bone'))
# carpet: thick, own picture, with fringe
M=g('mid_carpet','sh_carpet'); x0,x1,z0,z1=-10.4,6.6,10.4,30.4; th=.14
P=[(x0,th,z0),(x1,th,z0),(x1,th,z1),(x0,th,z1)]; M.add(P,[(0,1,0)]*4,[(1,1),(0,1),(0,0),(1,0)],[(0,2,1),(0,3,2)])
for a,b in ((0,1),(1,2),(2,3),(3,0)): p,r_=P[a],P[b]; n=np.cross(np.subtract(r_,p),[0,1,0]); n=n if np.dot(n,np.subtract(p,(-1.9,th,20.4)))>0 else -n; Q=[p,r_,(r_[0],0,r_[2]),(p[0],0,p[2])]; tr=[(0,1,2),(0,2,3)]; tr=tr if np.dot(np.cross(np.subtract(Q[1],Q[0]),np.subtract(Q[2],Q[0])),n)>0 else [t[::-1] for t in tr]; M.add(Q,[n]*4,[(.01,.01)]*4,tr)
M=g('mid_pal','sh_pal')
for z,s in ((z0,-1),(z1,1)):
    for k in range(84): x=x0+.1+k*(x1-x0-.2)/83; box(M,(.08,.045,.5),T(x,.04,z+s*.25)@Ry(r3.uniform(-9,9)),sw=sw('bone'),bev=0)
if __name__=='__main__':
    print('faces moved',SHR[0])
    tot=0
    for n,(M,tex) in G.items(): 
        k=save('SH_'+n,M,tex); tot+=k
        if k>18000: print(n,k)
    print(len(G),'meshes',tot,'triangles')
    json.dump([(s,m.tolist(),w,h,p) for s,m,w,h,p in FR],open('frames.json','w')); json.dump({n:(v[0].tolist(),v[1].tolist(),v[2]) for n,v in OUT.items()},open('hall.json','w')); json.dump({n:sw(n) for n in PAL},open('pal.json','w'))
