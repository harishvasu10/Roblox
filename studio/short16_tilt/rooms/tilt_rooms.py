# (*16*) Tilt: kids' bedroom TK, Grandma's room TG, kitchen TC, toy shop TO, bathroom + hallway TB, hand props TX. Studs, H = 5.6, room as in rooms.py (camera at -Z, left of the picture = +X)
import base
for n,c in dict(tealp=(58,122,124),tealpd=(38,86,90),strap=(228,116,34),strapd=(170,80,22),copper=(184,112,70),copperd=(130,76,46),jam=(150,16,26),jamd=(96,8,18),teddy=(150,102,62),teddyl=(206,166,116),rose=(229,143,163),rosed=(176,98,118),lilac=(172,160,190),toast=(204,150,86),toastd=(140,88,44),duck=(240,196,60),foam=(240,244,246),tin=(120,128,136),catO=(212,128,56),catD=(160,86,34),catW=(240,226,206),mint=(170,196,180),terra=(186,104,76)).items(): base.PAL[n]=(len(base.PAL),c)
from roomlib import *
def beams(p,zs,xs=()):   # wooden beams under the ceiling, with steel anchors
    M=g(p+'_ceil_wd','sh_wood')
    for z in zs: wd(M,0,YC-.42,z,26,.8,.9,0,.08); [b(g(p+'_pal'),x,YC-.9,z,.8,.16,1.1,'tin',.03) for x in (-9,9)]
    for x in xs: wd(M,x,YC-.36,6,.7,.66,40,2,.08)
def rail(p,z0,z1,side=1,y=5.2):  # steel handrail along a side wall (for the tipped nights)
    q=g(p+'_pal'); x=side*(XW-.55); pipe(q,(x,y,z0),(x,y,z1),.13,'copper',10,4); [(pipe(q,(x,y,z),(side*(XW-.05),y,z),.09,'copperd',8),L_(q,[(0,0),(.26,0),(.26,.07),(0,.08)],12,T(side*(XW-.02),y,z)@Rz(90*side),'copperd')) for z in np.linspace(z0+.5,z1-.5,max(2,int((z1-z0)/4)+1))]
def screw(M,x,y,z,m=None,r=.13): L_(M,[(0,0),(r,0),(r,.05),(r*.6,.09),(0,.1)],10,(m if m is not None else T())@T(x,y,z),'tin'); 
def bracket(M,x,z,sx=1,h=1.0):  # steel foot that screws a leg to the floor
    b(M,x,.07,z,1.0,.14,1.0,'tin',.03); b(M,x+sx*.32,h/2,z,.12,h,.7,'tin',.03); [screw(M,x+a*.34,.14,z+c*.34) for a in (-1,1) for c in (-1,1)]
def cupboard(P,W,x,y,z,w,h,d,c='tealp',doors=2,kn='brass'):   # box with panel doors on its -Z side
    wdt=w/doors; b(P,x,y+h/2,z,w,h,d,c,.06)
    for k in range(doors):
        X=x-w/2+wdt*(k+.5); b(P,X,y+h/2,z-d/2-.06,wdt-.12,h-.14,.12,c,.05); b(P,X,y+h/2,z-d/2-.13,wdt-.6,h-.62,.05,'tealpd' if c=='tealp' else c,.02); ball(P,X+(wdt/2-.32)*(1 if k%2==0 else -1),y+h/2,z-d/2-.24,.11,kn,10)
def strapband(P,x,y0,y1,z,w=.55,d=.07,c='strap'): b(P,x,(y0+y1)/2,z,w,y1-y0,d,c,.02); [b(P,x+s*(w/2-.06),(y0+y1)/2,z-d/2-.005,.03,y1-y0,.012,'strapd',0) for s in (-1,1)]; b(P,x,y0+.25,z-.05,w+.2,.5,.14,'tin',.04); 
def globe(P,x,y,z,r=.6): ball(P,x,y+r+.35,z,r,'earth',18); L_(P,[(0,0),(.45,0),(.4,.1),(.08,.2),(.07,.4)],14,T(x,y,z),'brassd'); torus(P,r+.08,.05,T(x,y+r+.35,z)@Rz(-23),'brassd',24,6)
def boat(P,m,c='red'):
    def hull(u,v): s=2*u-1; w=.5*(1-s*s)**.6; y=.0+.5*abs(s)**2.5*.4; a=(v-.5)*pi; return (s*1.1,.45*(1-cos(a))+y*.6-.0,w*sin(a))
    surf(P,hull,16,8,m,sw=sw(c)); surf(P,hull,16,8,m,sw=sw(c),flip=True); b(P,0,.40,0,1.5,.08,.62,'wood',.02,m); pipe2(P,(0,.4,0),(0,1.9,0),.04,'wood',m)
    for z,n in ((.012,1),(-.012,-1)): M=P; P.add([(.06,.6,z),(.85,.65,z),(.06,1.85,z)],[(0,0,n)]*3,[sw('paper')]*3,[(0,1,2)] if n>0 else [(0,2,1)],m)
def pipe2(M,a,c,r,s,m=None,seg=8): tube(M,[np.array(a,float)+(np.array(c,float)-np.array(a,float))*k/2 for k in range(3)],r,seg,m,(1,1),sw(s))
def pillow(M,x,y,z,hw,ht,hd,c,m=None):
    def f(u,v): a=2*pi*u; t=(v-.5)*pi; q=lambda k:np.sign(k)*abs(k)**.6; return (x+hw*q(cos(t)*cos(a)),y+ht*np.sign(sin(t))*abs(sin(t))**.9,z+hd*q(cos(t)*sin(a)))
    surf(M,f,30,14,m,sw=sw(c),closeu=True,flip=True)
def bed(p,x,hw,frame,z0=13.2):   # head at the back wall, mattress top 2.75, foot board at z0, everything bolted to the floor
    W=g(p+'_teal','sh_white') if frame=='teal' else g(p+'_wd','sh_wood'); f=wh if frame=='teal' else wd; P=g(p+'_pal')
    f(W,x,3.1,25.55,2*hw+.5,5.4,.4,0,.1); f(W,x,5.95,25.5,2*hw+.9,.36,.7,0,.1); [f(W,x+s*(hw+.1),3.3,25.4,.5,6.6,.6,1,.1) for s in (-1,1)]
    f(W,x,1.75,z0,2*hw+.4,2.4,.4,0,.1); f(W,x,3.05,z0,2*hw+.8,.32,.6,0,.08); [f(W,x+s*(hw+.1),1.7,z0,.5,3.4,.6,1,.1) for s in (-1,1)]; [f(W,x+s*(hw+.12),1.35,(z0+25.4)/2,.28,1.1,25.2-z0,2,.06) for s in (-1,1)]
    b(P,x,2.1,(z0+25.2)/2+.05,2*hw-.05,1.3,24.95-z0,'sheet',.3); [bracket(P,x+s*(hw+.15),z,s) for s in (-1,1) for z in (z0+.6,24.4)]
    pillow(P,x,3.3,23.7,min(hw-.15,2.1),.6,1.3,'pillow')
    [ball(P,x+s*(hw+.1),6.9,25.4,.3,'copper',12) for s in (-1,1)]; [ball(P,x+s*(hw+.1),3.6,z0,.27,'copper',12) for s in (-1,1)]
def blanket(n,hw,up):   # own mesh, origin = bed middle on the floor (x 0). up = body under it
    M=g(n,'sh_cloth')
    def f(u,v):
        x=(u-.5)*2; z=20.1-6.5*v; e=abs(x); top=2.82+(1.42*np.exp(-(x*hw/1.95)**8)*(1-.35*max(0,(v-.45)/.55)) if up else .10+.05*sin(v*9+x*3)); fold=.045*sin(x*9+v*7)+.035*sin(v*23+x*4); X=x*(hw+.02); y=top+fold
        if e>.86: k=(e-.86)/.14; X=np.sign(x)*(hw+.30+.07*sin(v*34)*k); y=2.85-1.35*k
        if v>.985: y=min(y,2.9)
        return (X,y,z)
    surf(M,f,56,40,None,(1.8,2.6),flip=True); surf(M,f,56,40,None,(1.8,2.6))
    def r(u,v): a=2*pi*u; x=(v-.5)*2; X=x*(hw+.05); top=2.84+(1.42*np.exp(-(X/1.95)**8) if up else .12); return (X,top+.05+.12*sin(a),20.15+.24*cos(a))
    surf(M,r,12,36,None,(1,3),closeu=True); surf(M,r,12,36,None,(1,3),closeu=True,flip=True)
def belt(n,hw,up,part='all'):   # orange strap over the bed at z 17.4, 0.95 wide; 'all' closed, 'half' = one side lying open, hanging over the edge
    M=g(n,'sh_cloth'); Q=g(n+'_b')
    def prof(t):  # t -1..1 across the bed
        X=t*(hw+.52); e=abs(X)
        if e>hw-.05: k=(e-(hw-.05))/.57; return np.array([np.sign(X)*(hw+.42*min(1,k*2.2)+.04),2.95-1.9*max(0,k*1.3-.3) if k>.25 else 2.98])
        return np.array([X,3.02+(1.42*np.exp(-(X/1.95)**8) if up else .16)])
    ts=np.linspace(-1,1,49) if part=='all' else np.linspace(.12,1,28)
    P=np.array([prof(t) for t in ts]); w=.475
    if part=='half': # free end curls, buckle part at the end
        P=P.copy(); P[:,1]=np.maximum(P[:,1]*1.0,0); P[0:6,1]+=np.array([.34,.22,.13,.07,.03,.01])
    N=np.gradient(P,axis=0); N/=np.linalg.norm(N,axis=1,keepdims=True); N=np.stack([-N[:,1],N[:,0]],1)
    k=len(P)-1
    for s,fl in ((.055,True),(0,False)): surf(M,lambda u,v,s=s:(P[int(round(u*k))][0]+N[int(round(u*k))][0]*s,P[int(round(u*k))][1]+N[int(round(u*k))][1]*s,17.4+(v-.5)*2*w),k,2,None,(3,.5),flip=fl)
    for z in (-w,w): surf(M,lambda u,v,z=z:(P[int(round(u*k))][0]+N[int(round(u*k))][0]*.055*v,P[int(round(u*k))][1]+N[int(round(u*k))][1]*.055*v,17.4+z),k,1,None,(3,.05),flip=z>0)
    for z in (-w+.09,w-.09): tube(M,[(P[i][0]+N[i][0]*.07,P[i][1]+N[i][1]*.07,17.4+z) for i in range(0,k+1)],.018,5,None,(1,1))
    for sx in ((-1,1) if part=='all' else (1,)): b(Q,sx*(hw+.50),1.35,17.4,.14,1.0,1.3,'tin',.04); [L_(Q,[(0,0),(.1,0),(.1,.06),(0,.08)],8,T(sx*(hw+.57),1.35+a*.33,17.4+c*.45)@Rz(-90*sx),'grey') for a in (-1,1) for c in (-1,1)]
# ============ kids' bedroom
R=Room('TK','ti_houses',(-2.7,2.7,7.2,13.4),3.6,'board'); R.curtain(2.4,4.6,1,yb=7.0,yk=9.6); R.curtain(-4.6,-2.4,-1,yb=7.0,yk=9.6); R.rod(-5,5)
P=g('TK_pal'); W=g('TK_wd','sh_wood'); beams('TK',(3,11,19)); rail('TK',2,24,1); rail('TK',12,24,-1)
for x in (3.2,-3.2): bed('TK',x,2.2,'teal')
wd(W,0,1.4,24.9,1.5,2.8,1.5,0,.06); wd(W,0,2.88,24.9,1.7,.16,1.7,0,.04); table_lamp('TK',0,2.96,25.0,'copper',1); b(P,0,2.0,24.1,1.1,.8,.08,'tealp',.03); ball(P,0,2.0,24.0,.1,'copper',10)
# left wall (+X): strapped wardrobe, toy shelf with a net bar
cupboard(P,W,0,0,0,.01,.01,.01) if False else None
b(P,11.5,4.6,22.6,2.8,9.2,5.0,'tealp',.1); [b(P,10.03,4.6,22.6+s*1.22,.12,8.4,2.3,'tealp',.05) for s in (-1,1)]; [b(P,9.95,y,22.6+s*1.22,.05,2.9,1.6,'tealpd',.02) for s in (-1,1) for y in (2.6,6.6)]; [ball(P,9.9,4.7,22.6+s*.25,.13,'copper',10) for s in (-1,1)]; b(P,11.5,9.4,22.6,3.2,.35,5.4,'tealpd',.08)
for y in (3.0,7.6): b(P,9.88,y,22.6,.07,.6,5.2,'strap',.02); b(P,11.5,y,20.02,3.1,.6,.07,'strap',.02); b(P,9.80,y,22.6,.14,.8,.9,'tin',.05)
for z in (6.4,12.0,17.6): wd(W,11.7,4.0,z,2.4,8.0,.24,1,.04)
for y in (.35,2.7,5.1,7.9): wd(W,11.7,y,12,2.4,.22,11.4,2,.03); (y<7) and pipe(P,(10.55,y+.75,6.5),(10.55,y+.75,17.5),.06,'copper',8)
wd(W,12.85,4,12,.1,8,11.2,2,.02); books(P,11.9,.5,6.8,4.4,3,1,1.7); books(P,11.9,2.85,12.6,3.0,6,1,1.7); books(P,11.9,5.25,7.0,2.6,15,1,1.8); globe(P,11.7,5.2,10.8,.62); boat(P,T(11.6,2.85,9.0)@Ry(90),'red'); boat(P,T(11.7,8.05,14.6)@Ry(80)@np.diag([1.35,1.35,1.35,1.]),'blue'); b(P,11.6,1.1,13.4,1.5,1.2,1.6,'yellow',.12); ball(P,11.6,.95,15.6,.5,'blue',16); rocket(P,T(11.6,5.5,14.6),.75,'cream','orange'); b(P,11.6,5.7,16.4,1.4,1.0,1.0,'bagAl',.1); b(P,11.7,8.5,9.6,1.8,1.0,2.2,'wood',.08); ball(P,11.7,8.5,12.0,.5,'mars',16); pot(P,11.7,8.0,6.9,.5,'terra' if 'terra' in PAL else 'orange'); leafy(P,11.7,8.5,6.9,14,1.3,4)
for k,(z,c) in enumerate(((3.4,'yellow'),(4.6,'bagA'),(2.2,'greenl'))): L_(P,[(0,0),(.16,0),(.16,.3),(0,.34)],10,T(XW-.1,7.0,z)@Rz(90),'copper'); b(P,XW-.75,5.6,z,.8,2.6,1.0,c,.25)
# right wall (-X): door to the hall, clock over it, chalk board, small desk strapped down
wh(g('TK_teal','sh_white'),-12.84,4.4,7.0,.3,8.8,4.4,1,.05); [b(P,-12.62,y,7.0+s*1.0,.1,h,1.5,'tealpd',.04) for s in (-1,1) for y,h in ((2.3,3.0),(6.3,3.6))]
for q in ((4.4,4.6,8.9,.5),(4.4,9.4,8.9,.5)): wd(W,-12.8,q[0],q[1],.5,q[2],q[3],1,.05)
wd(W,-12.8,9.05,7.0,.55,.5,5.5,2,.05); L_(P,[(0,0),(.3,0),(.3,.06),(.1,.1),(.09,.35),(.24,.42),(.24,.62),(0,.68)],14,T(-12.6,4.4,8.6)@Rz(-90),'copper'); screw(P,-12.55,3.4,4.62,Rz(0))
wd(W,-10.9,3.5,16.6,3.8,.26,5.6,2,.05); [wd(W,-9.3,1.75,z,.3,3.4,.3,1,.04) for z in (14.1,19.1)]; [bracket(P,-9.3,z,1,.7) for z in (14.1,19.1)]; books(P,-12.0,3.65,14.2,2.6,9,1,1.4); L_(P,[(0,0),(.34,0),(.38,.9),(.32,.9),(.30,.08),(0,.08)],14,T(-11.6,3.63,18.6),'terra'); [pipe(P,(-11.6,3.8,18.6),(-11.6+.3*cos(k*1.4),5.2,18.6+.3*sin(k*1.4)),.05,c) for k,c in enumerate(('yellow','red','blue','green'))]; b(P,-10.6,3.68,16.4,1.4,.05,1.9,'paper',0); b(P,-9.0,1.0,12.3,.01,.01,.01,'paper',0)
b(P,-10.0,1.15,22.8,2.6,2.2,3.4,'wood',.12); b(P,-10.0,2.36,22.8,2.8,.3,3.6,'woodd',.1); b(P,-10.0,1.3,22.8,2.68,2.0,.55,'strap',.03); b(P,-10.0,2.56,22.8,2.88,.07,.55,'strap',.02)
frame('TK','right',-22.0,9.0,3.2,2.5,'ti_draw1','copper'); frame('TK','right',-17.0,9.4,2.2,2.8,'ti_draw2','copper'); frame('TK','back',-8.2,10.4,3.0,2.2,'photo3'); frame('TK','back',8.0,10.6,2.2,2.8,'ti_draw2','copper'); frame('TK','left',3.0,11.6,3.2,2.5,'ti_draw1','copper')
rug('TK_rug',4.6,0,8.0,[(4.6,'tealpd'),(4.3,'cream'),(4.1,'tealp'),(2.9,'cream'),(2.7,'terra'),(1.3,'cream')])
for x,y,z,r,c in ((-6.0,13.0,14,.0,'x'),(6.4,12.6,13,.0,'x'),(-.4,13.6,8.5,.0,'x')): boat(P,T(x,y,z)@Ry(40*x)@np.diag([1.2,1.2,1.2,1.]),('red','blue','greenl')[int(x)%3]); pipe(P,(x,y+2.2,z),(x,YC-.8,z),.018,'paper',5)
blanket('TK_own_blanketU',2.2,True); blanket('TK_own_blanketF',2.2,False); belt('TK_own_beltU',2.2,True); belt('TK_own_beltF',2.2,False); belt('TK_own_beltO',2.2,False,'half')
# ============ Grandma's room
R=Room('TG','ti_sprig',(3.6,9.6,4.8,13.0),3.6,'panel'); R.curtain(-3.4,-1.2,1); R.curtain(-12.2,-9.6,-1); R.rod(-12.6,-.8)
P=g('TG_pal'); W=g('TG_wd','sh_wood'); beams('TG',(4,12,20)); rail('TG',2,24,1)
bed('TG',2.6,3.0,'wood'); wd(W,7.6,1.5,23.8,2.6,3.0,2.6,0,.08); wd(W,7.6,3.1,23.8,2.9,.2,2.9,0,.05); [bracket(P,7.6+s*1.5,22.6,s,.7) for s in (-1,1)]; table_lamp('TG',7.9,3.2,24.2,'plum',1); L_(P,[(0,0),(.26,0),(.32,.8),(.29,.8),(.25,.06),(0,.06)],16,T(6.8,3.2,23.0),'glass'); [b(P,6.8+k*.07-.18,3.50+.05*(k%2),22.98,.06,.10,.06,'white',.02) for k in range(6)]
b(P,7.9,3.3,22.7,1.0,.22,.8,'redd',.03); b(P,7.85,3.5,22.7,.9,.16,.7,'navy',.03)
b(P,11.6,4.9,17.6,2.6,9.8,5.6,'wood',.1); [b(P,10.24,4.9,17.6+s*1.38,.1,9.0,2.6,'woodd',.05) for s in (-1,1)]; [b(P,10.15,y,17.6+s*1.38,.06,3.4,1.9,'wood',.03) for s in (-1,1) for y in (2.6,7.0)]; [b(P,10.1,y,17.6,.07,.6,5.8,'strap',.02) for y in (3.2,8.0)]; b(P,11.6,10.0,17.6,3.0,.36,6.0,'woodd',.1); b(P,11.5,10.8,16.4,1.8,1.2,2.6,'lilac',.15); L_(P,[(0,0),(1.1,0),(1.1,.9),(0,.95)],24,T(11.5,10.2,19.0),'plum')
# armchair, knitting basket, motorbike cups on the shelf
b(P,-9.6,1.3,19.8,3.6,1.4,3.4,'lilac',.3); b(P,-9.6,3.2,21.3,3.6,3.8,1.0,'lilac',.4); [b(P,-9.6+s*1.7,2.3,19.6,.8,1.6,3.2,'lilac',.35) for s in (-1,1)]; [bracket(P,-9.6+s*1.6,18.3,s,.5) for s in (-1,1)]; b(P,-9.6,2.2,18.0,3.9,.5,.08,'strap',.02)
L_(P,[(0,0),(.8,0),(1.0,.9),(.94,.9),(.76,.08),(0,.08)],20,T(-6.4,0,20.4),'rope'); [ball(P,-6.4+x,.95,20.4+z,.38,c,14) for x,z,c in ((-.35,.1,'rose'),(.3,-.2,'mint'),(.1,.4,'yellow'))]; [pipe(P,(-6.4+x,.9,20.3),(-6.0+x*2,2.6,20.0),.04,'woodl') for x in (-.2,.15)]
wd(W,-12.0,7.4,12,1.8,.22,8.6,2,.04); [wd(W,-12.3,6.9,z,1.2,.8,.16,2,.03) for z in (8.6,15.4)]
for z,h in ((9.2,1.0),(10.8,1.4),(12.4,.9)): L_(P,[(0,0),(.45*h,0),(.42*h,.2*h),(.1*h,.35*h),(.12*h,.6*h),(.5*h,.9*h),(.6*h,1.5*h),(.5*h,1.5*h),(.4*h,1.0*h)],18,T(-12.0,7.51,z),'brass'); [torus(P,.28*h,.05*h,T(-12.0,7.51+1.15*h,z+s*.68*h)@Ry(90),'brass',16,6) for s in (-1,1)]
pot(P,-12.0,7.5,15.0,.55,'plum'); leafy(P,-12.0,8.1,15.0,18,1.4,12); wd(W,-11.6,1.7,11.6,2.6,3.4,5.4,2,.08); wd(W,-11.6,3.5,11.6,2.9,.2,5.7,2,.05); [b(P,-10.25,y,11.6+s*1.3,.08,1.2,2.3,'woodd',.04) for y in (1.0,2.5) for s in (-1,1)]; [ball(P,-10.15,y,11.6+s*1.3,.12,'brass',8) for y in (1.0,2.5) for s in (-1,1)]; b(P,-11.5,4.4,10.2,.3,1.6,1.3,'brass',.05); L_(P,[(0,0),(.5,0),(.5,.6),(.3,.9),(0,.95)],18,T(-11.5,3.6,12.6),'mint')
frame('TG','back',-3.2,10.2,3.4,2.6,'photo1'); frame('TG','back',-11.0,9.6,1.6,2.0,'photo2') if False else None; frame('TG','right',-19.8,9.8,2.4,3.0,'photo0'); frame('TG','right',-12.0,11.8,3.2,2.4,'photo3'); frame('TG','left',11.0,10.0,2.4,3.0,'photo2'); frame('TG','left',6.0,10.0,3.0,2.4,'photo1')
rug('TG_rug',4.4,-4.4,13.0,[(4.4,'plum'),(4.15,'cream'),(3.95,'lilac'),(2.6,'cream'),(2.4,'plum'),(1.0,'cream')]); L_(P,[(.0,0),(.7,0),(1.1,-1.0),(1.02,-1.0),(.6,-.06),(0,-.06)],22,T(0,13.4,12),'cream'); pipe(P,(0,13.4,12),(0,YC-.8,12),.05,'brassd',6)
blanket('TG_own_blanketU',3.0,True); belt('TG_own_beltU',3.0,True)
# ============ kitchen: table in the middle, window left, cupboard with the jam shelf right behind
R=Room('TC','ti_tilek',(-9.4,-2.4,5.2,12.8),5.0,'board'); R.curtain(8.8,10.6,1,yb=4.9,yk=8.2); R.curtain(1.2,3.0,-1,yb=4.9,yk=8.2); R.rod(.8,11.0)
P=g('TC_pal'); W=g('TC_wd','sh_wood'); beams('TC',(4,12,20)); rail('TC',2,14,1)
cupboard(P,W,6.0,0,24.6,11.6,3.7,2.6,'tealp',5,'copper'); wd(W,6.0,3.85,24.5,11.9,.26,3.0,0,.05); b(P,6.0,3.90,24.4,2.6,.24,1.7,'tin',.05); tube(P,[(6.0,4.0,25.4),(6.0,5.2,25.4),(6.0,5.5,25.0),(6.0,5.4,24.5),(6.0,5.1,24.4)],.09,8,None,(1,1),sw('copper'))
for k,(x,c) in enumerate(((9.6,'cream'),(10.4,'terra'),(11.2,'cream'))): L_(P,[(0,0),(.36,0),(.38,1.0-.1*k),(.30,1.1-.1*k),(0,1.15-.1*k)],16,T(x,3.98,24.9),c)
[L_(P,[(0,0),(.5,0),(.62,.12),(.5,.05),(0,.05)],18,T(2.9,4.05+k*.09,24.6),'white') for k in range(5)]; pot(P,8.0,4.0,25.0,.42,'terra'); leafy(P,8.0,4.45,25.0,14,1.0,9)
# stove right, pans above it, jam cupboard over the stove: open box with one shelf, sign JAM, doors are own parts
b(P,-9.8,2.0,24.5,4.4,4.0,2.8,'cream',.12); b(P,-9.8,1.8,23.05,3.4,2.0,.1,'black',.04); pipe(P,(-11.2,3.1,22.9),(-8.4,3.1,22.9),.08,'copper',8); [L_(P,[(0,0),(.18,0),(.18,.12),(0,.14)],10,T(-11.2+k*.94,3.65,23.08)@Rx(-90),'iron') for k in range(4)]; [L_(P,[(0,0),(.7,0),(.7,.08),(0,.09)],20,T(-9.8+a*1.05,4.0,24.5+c*.65),'iron') for a in (-1,1) for c in (-1,1)]; L_(P,[(0,0),(.6,0),(.8,.4),(.6,.95),(.3,1.1),(0,1.15)],20,T(-10.8,4.1,24.0),'copper'); tube(P,[(-11.3,4.9,24.0),(-11.2,5.8,24.0),(-10.4,5.8,24.0),(-10.3,4.9,24.0)],.06,8,None,(1,1),sw('iron'))
JX,JY=-3.4,5.4   # jam cupboard: inside x -5.4..-1.4, y 5.4..9.8
for x in (JX-2.1,JX+2.1): wd(W,x,JY+2.2,25.0,.2,4.6,1.9,1,.03)
for y in (JY,JY+2.3,JY+4.4): wd(W,JX,y,25.0,4.4,.2,1.9,0,.03)
wd(W,JX,JY+2.2,25.88,4.2,4.4,.1,0,.0); [torus(P,.30,.035,T(JX+x,JY+.115,24.75+z)@Rx(90),'jam',20,5) for x,z in ((-1.4,0),(-.5,.25),(.45,-.1),(1.4,.2))]; [L_(P,[(0,0),(.12,0),(.10,.02),(0,.025)],10,T(JX+x,JY+.105,24.6+z),'jamd') for x,z in ((-.9,-.2),(.9,.3))]
for k in range(5): L_(P,[(0,0),(.28,0),(.3,.9),(.2,1.0),(0,1.02)],14,T(JX-1.5+k*.72,JY+2.4,25.2),('cream','mint','terra','cream','bagAl')[k])
cupboard(P,W,-3.4,0,24.7,4.2,3.7,2.4,'tealp',2,'copper'); wd(W,-3.4,3.85,24.6,4.4,.26,2.8,0,.05); b(P,-4.4,4.5,24.8,1.5,1.0,.9,'red',.18); L_(P,[(0,0),(.45,0),(.5,1.3),(.35,1.5),(0,1.5)],18,T(-2.2,3.98,24.8),'mint')
b(P,-11.6,5.2,15.6,2.6,10.4,4.2,'white',.25); b(P,-10.22,6.8,15.6,.1,6.6,3.9,'cream',.1); b(P,-10.22,1.8,15.6,.1,2.9,3.9,'cream',.1); pipe(P,(-10.0,5.0,14.1),(-10.0,8.0,14.1),.1,'copper'); [b(P,-10.12,y,15.6,.08,.55,4.4,'strap',.02) for y in (3.4,)]
wd(W,12.0,8.2,17,1.8,.22,9,2,.04); [L_(P,[(0,0),(.5,0),(.66,.1),(.5,.06),(0,.06)],16,T(12.55,8.9,13.6+k*1.3)@Rz(78),('white','mint','bagAl')[k%3]) for k in range(6)]; wd(W,11.6,1.9,17,2.4,3.8,7.4,2,.08); wd(W,11.6,3.9,17,2.8,.24,7.8,2,.05); [b(P,10.34,1.9,17+(k-1)*2.4,.1,3.0,2.1,'tealp',.05) for k in range(3)]; L_(P,[(0,0),(.9,0),(1.1,.5),(1.0,.5),(.85,.08),(0,.08)],22,T(11.6,4.02,15.6),'wood'); [ball(P,11.6+x,4.55,15.6+z,.34,c,12) for x,z,c in ((-.3,.2,'orange'),(.35,0,'yellow'),(0,-.4,'greenl'))]; b(P,11.6,4.6,18.6,1.2,1.2,1.9,'copper',.25)
for k,(x,c) in enumerate(((-11.4,'copper'),(-10.2,'iron'),(-9.0,'copper'),(-7.8,'iron'))): pipe(P,(x,9.9,24.4),(x,8.2,24.4),.05,c); L_(P,[(0,0),(.62,0),(.72,.3),(.66,.3),(.58,.06),(0,.06)],18,T(x,7.6,24.55)@Rx(-90),c)
pipe(P,(-12.4,9.9,24.4),(-6.9,9.9,24.4),.08,'iron')
frame('TC','right',-6.0,9.4,3.0,3.8,'ti_menu','copper'); frame('TC','left',6.0,9.6,3.0,2.3,'photo1'); 
L_(P,[(.0,0),(.5,0),(1.5,-1.0),(1.42,-1.02),(.45,-.08),(0,-.08)],26,T(0,12.4,14.5),'tealp'); ball(P,0,11.7,14.5,.36,'flame',14); pipe(P,(0,12.4,14.5),(0,YC,14.5),.06,'iron',6); torus(P,1.46,.05,T(0,11.38,14.5)@Rx(90),'copper',28,6)
# table 9.6 x 5, top 3.35, at z 14.5; four plates with toast, cups; benches bolted
TZ=14.5; wd(W,0,3.22,TZ,9.6,.28,5.0,0,.1); [wd(W,x,1.55,TZ+z,.5,3.1,.5,1,.06) for x in (-4.2,4.2) for z in (-1.9,1.9)]; [bracket(P,x,TZ+z,np.sign(x),.6) for x in (-4.2,4.2) for z in (-1.9,1.9)]; [b(P,x,2.98,TZ,.5,.1,5.12,'strap',.02) for x in (-3.4,3.4)]
PL=((-3.5,.2),(-1.3,1.45),(1.3,1.45),(3.5,.2),(0,-1.5))
for x,z in PL: L_(P,[(0,0),(.45,0),(.80,.10),(.77,.13),(.42,.04),(0,.04)],22,T(x,3.36,TZ+z),'white'); b(P,x+.02,3.50,TZ+z,.82,.16,.80,'toast',.07); b(P,x+.02,3.50,TZ+z,.90,.13,.88,'toastd',.06)
for x,z,c in ((-2.4,-.4,'mint'),(2.5,-.5,'terra'),(-.2,.5,'bagAl'),(4.1,1.4,'cream')): L_(P,[(0,0),(.22,0),(.30,.6),(.27,.6),(.20,.05),(0,.05)],14,T(x,3.36,TZ+z),c); torus(P,.17,.045,T(x+.36,3.68,TZ+z),c,14,6)
L_(P,[(0,0),(.4,0),(.55,.5),(.36,1.2),(.42,1.35),(.36,1.35),(.28,1.15),(0,.1)],18,T(1.0,3.36,TZ+.2),'white'); b(P,-.9,3.44,TZ-.4,.9,.16,.5,'steel',.03); b(P,-.9,3.58,TZ-.4,.6,.22,.36,'yellow',.05)
for s in (-1,1): wd(W,s*6.3,1.9,TZ,1.5,.24,4.6,2,.06); [wd(W,s*6.3,.9,TZ+z,1.0,1.8,.3,1,.04) for z in (-1.7,1.7)]
wd(W,0,1.9,TZ+4.1,7.0,.24,1.5,0,.06); [wd(W,x,.9,TZ+4.1,.3,1.8,1.0,1,.04) for x in (-2.8,2.8)]
M=g('TC_own_jamdoor'); b(M,1.03,2.2,0,2.04,4.3,.14,'tealp',.05); b(M,1.03,2.2,-.08,1.4,3.6,.05,'tealpd',.02); ball(M,1.85,2.0,-.18,.11,'copper',10)
# ============ toy shop: counter in front, shelf wall behind, big window left to the street
R=Room('TO','ti_candy',(-12.0,-4.4,3.0,13.2),2.8,'panel'); P=g('TO_pal'); W=g('TO_wd','sh_wood'); beams('TO',(2,8,14,20)); 
b(P,8.2,14.3,24.7,8.4,1.2,1.4,'tealp',.1)
for y in (.4,3.4,6.2,8.9,11.6): wd(W,-3.6,y,24.8,14.0,.24,2.0,0,.04); (y<11) and pipe(P,(-10.5,y+.8,23.9),(3.3,y+.8,23.9),.07,'copper',8)
for x in (-10.6,-6.0,-1.4,3.3): wd(W,x,5.9,24.8,.3,11.8,2.1,1,.05)
rr=np.random.default_rng(4)
def toy(x,y,z,k):
    c=('red','blue','yellow','greenl','orange','bagAl','terra','mint')[k%8]; c2=('cream','yellow','navy','cream','teal','red','cream','terra')[k%8]; t=k%7
    if t==0: rocket(P,T(x,y+.25,z),.72,c2,c)
    elif t==1: b(P,x,y+.55,z,1.5,.6,.9,c,.15); b(P,x-.1,y+1.0,z,.8,.5,.8,c2,.12); [L_(P,[(0,-.08),(.24,-.08),(.24,.08),(0,.08)],12,T(x+a*.48,y+.24,z-.45)@Rx(90),'black') for a in (-1,1)]
    elif t==2: ball(P,x,y+.62,z,.62,c,18); L_(P,[(.625,-.1),(.635,0),(.625,.1)],18,T(x,y+.62,z)@Rz(20),c2)
    elif t==3: boat(P,T(x,y,z)@np.diag([.8,.95,.8,1.]),c)
    elif t==4: [b(P,x+dx,y+.36+dy,z,.7,.7,.7,cc,.06) for dx,dy,cc in ((-.4,0,c),(.4,0,c2),(0,.72,'yellow'))]
    elif t==5: L_(P,[(0,0),(.55,0),(.55,.7),(0,.7)],20,T(x,y,z),c); L_(P,[(.57,.0),(.6,.06),(.57,.12)],20,T(x,y+.02,z),c2); L_(P,[(.57,.0),(.6,.06),(.57,.12)],20,T(x,y+.56,z),c2)
    else: teddy(P,T(x,y,z)@np.diag([.62,.62,.62,1.]),('teddy','terra','catW')[k%3])
def teddy(M,m,c='teddy',l='teddyl'):  # sits, 2.1 high, face to -Z, origin = seat
    ball(M,0,.75,0,.72,c,18,1.05,m); ball(M,0,.72,-.40,.44,l,14,1.1,m); ball(M,0,1.72,-.05,.56,c,18,.95,m); [ball(M,s*.44,2.16,0,.22,c,12,1,m) for s in (-1,1)]; [ball(M,s*.44,2.15,-.13,.13,l,10,1,m) for s in (-1,1)]; ball(M,0,1.58,-.50,.26,l,12,.8,m); ball(M,0,1.68,-.75,.09,'black',10,.8,m); [ball(M,s*.2,1.84,-.54,.07,'black',10,1,m) for s in (-1,1)]
    for s in (-1,1): tube(M,[(s*.55,1.15,-.05),(s*.82,.85,-.25),(s*.86,.55,-.5)],.21,10,m,(1,1),sw(c)); ball(M,s*.86,.52,-.54,.23,c,12,1,m); tube(M,[(s*.38,.28,-.2),(s*.5,.24,-.7),(s*.52,.26,-1.05)],.25,10,m,(1,1),sw(c)); ball(M,s*.52,.28,-1.1,.27,l,12,1,m)
k=0
for y in (.52,3.52,6.32,9.02):
    for x0,x1 in ((-10.4,-6.2),(-5.8,-1.6),(-1.2,3.1)):
        for x in np.linspace(x0+.85,x1-.85,3): toy(x,y,24.7,k); k+=1+(k%3==0)
wd(W,-3.6,12.0,24.8,14,.1,1.9,0,.02); [toy(x,11.74,24.8,q) for x,q in ((-9,5),(-7,2),(-4.4,6),(-1.6,5),(1.4,9))]
# counter
b(P,-1.0,2.0,15.2,13.0,3.8,2.8,'tealp',.12); [b(P,-1.0+(k-2)*2.5,1.9,13.72,2.1,2.9,.08,'tealpd',.04) for k in range(5)]; wd(W,-1.0,4.02,15.1,13.6,.28,3.4,0,.08); b(P,-1.0,.25,13.7,13.1,.5,.2,'woodd',.05); [bracket(P,-1.0+s*6.7,14.2,s,.8) for s in (-1,1)]; [b(P,-1.0+s*4.6,2.1,13.66,.55,3.9,.07,'strap',.02) for s in (-1,1)]
b(P,-6.2,5.0,15.4,2.0,1.6,1.7,'copper',.15); b(P,-6.2,6.0,15.9,1.7,.8,.5,'copperd',.1); b(P,-6.2,4.9,14.45,1.5,.8,.2,'cream',.04); [L_(P,[(0,0),(.1,0),(.1,.1),(0,.11)],8,T(-6.8+a*.4,4.75+c*.24,14.36)@Rx(-90),'black') for a in range(4) for c in range(2)]
pot(P,3.9,4.16,15.6,.5,'terra'); leafy(P,3.9,4.7,15.6,16,1.2,21); b(P,2.9,4.24,14.4,1.2,.12,.9,'paper',.02); toy(-3.9,4.16,15.6,4)
# things in the shop window: train, kite, puppet stage; hanging models
b(P,8.2,1.4,24.6,7.8,2.8,2.4,'woodd',.08); wd(W,8.2,2.86,24.6,8.0,.16,2.6,0,.04)
for i,(x,c) in enumerate(((5.6,'red'),(7.2,'blue'),(8.8,'yellow'),(10.4,'greenl'))): b(P,x,3.6,24.4,1.3,.8,.9,c,.1); [L_(P,[(0,-.07),(.22,-.07),(.22,.07),(0,.07)],12,T(x+a*.38,3.16,23.95)@Rx(90),'black') for a in (-1,1)]
L_(P,[(0,0),(.16,0),(.22,.5),(0,.5)],12,T(5.3,4.0,24.4),'black')
wd(W,11.7,3.6,13,2.2,7.2,.24,1,.04); [wd(W,11.7,y,9.2,2.2,.22,8.0,2,.03) for y in (.4,2.8,5.2,7.2)]; wd(W,11.7,3.6,5.3,2.2,7.2,.24,1,.04); [toy(11.6,y,z,q) for y,z,q in ((.52,6.6,1),(.52,9.0,2),(.52,11.4,13),(2.92,6.6,11),(2.92,9.2,6),(2.92,11.6,0),(5.32,6.6,5),(5.32,9.0,14),(5.32,11.4,9))]
wd(W,-11.8,3.6,13,2.2,7.2,.24,1,.04); [wd(W,-11.8,y,9.2,2.2,.22,8.0,2,.03) for y in (.4,2.8,5.2,7.2)]; wd(W,-11.8,3.6,5.3,2.2,7.2,.24,1,.04); [toy(-11.7,y,z,q) for y,z,q in ((.52,6.6,8),(.52,9.0,16),(.52,11.4,4),(2.92,6.6,2),(2.92,9.2,7),(2.92,11.6,20),(5.32,6.6,12),(5.32,9.0,6),(5.32,11.4,3))]
for x,y,z,q in ((-7.5,12.2,17,0),(4.2,12.0,17.5,3),(9.0,12.6,14,1),(-10.0,12.4,8,3),(7.6,12.4,6,0)): (rocket(P,T(x,y,z)@Rz(-60),1.0,'cream','red') if q!=3 else boat(P,T(x,y,z)@Ry(30)@np.diag([1.4,1.4,1.4,1.]),'blue')); pipe(P,(x,y+1.0,z),(x,YC-.8,z),.02,'paper',5)
frame('TO','left',17.6,9.6,3.0,3.8,'photo3'); frame('TO','right',-17.6,9.6,3.0,3.8,'photo0')
# marble jar: own parts. glass (made in the code), marbles inside, lid, price tag
M=g('TX_own_marbles'); r2=np.random.default_rng(6); pts=[]
for lay in range(8):
    y=.24+lay*.27
    for rr_,n in ((.0,1),(.42,6),(.80,12)) if lay%2==0 else ((.22,3),(.62,9),(.84,13)):
        for j in range(n): a=j*2*pi/max(n,1)+lay*.7; ball(M,rr_*cos(a)+r2.uniform(-.02,.02),y+r2.uniform(-.03,.03),rr_*sin(a),.155,('blue','red','greenl','yellow','bagAl','orange','white','teal')[r2.integers(8)],7)
M=g('TX_own_jarlid'); L_(M,[(0,0),(1.02,0),(1.04,.06),(1.04,.34),(.98,.40),(0,.42)],28,T(),'copper'); ball(M,0,.55,0,.2,'copper',14)
# ============ bathroom with hallway wall in front (own_wall, only clip 32)
R=Room('TB','ti_tileb',(-3.2,3.2,6.6,13.0),5.2,'board'); P=g('TB_pal'); W=g('TB_wd','sh_wood'); beams('TB',(4,12,20)); rail('TB',10,24,-1)
[pipe(P,(x,1.0,25.6),(x,YC-1,25.6),.14,'copper',10,4) for x in (6.2,6.9)]; pipe(P,(6.2,12.6,25.6),(-6.0,14.2,25.5),.13,'copper',10); [L_(P,[(0,0),(.26,0),(.26,.1),(0,.12)],12,T(6.2,4.0+k*4,25.46)@Rx(-90),'copperd') for k in range(2)]
# sink under the window: z 23, top 4.1. basin
L_(P,[(0,0),(.9,0),(.7,.3),(.42,.6),(.40,2.6),(.7,3.0)],20,T(0,0,23.6),'white'); L_(P,[(.5,3.0),(1.5,3.3),(1.75,3.9),(1.78,4.1),(1.6,4.1),(1.5,3.85),(1.1,3.5),(0,3.4)],32,T(0,0,23.6)@np.diag([1.25,1,1,1.]),'white'); tube(P,[(0,4.0,25.3),(0,5.2,25.3),(0,5.45,24.9),(0,5.3,24.3),(0,5.0,24.2)],.1,10,None,(1,1),sw('copper')); [(ball(P,s*.7,4.6,25.2,.17,'copper',10),pipe(P,(s*.7,4.0,25.2),(s*.7,4.6,25.2),.06,'copper')) for s in (-1,1)]; bracket(P,1.0,22.9,1,.4); bracket(P,-1.0,22.9,-1,.4)
wd(W,0,5.9,25.4,7.2,.2,1.1,0,.04); [L_(P,[(0,0),(.24,0),(.26,.8),(.12,.95),(.12,1.15),(0,1.16)],12,T(x,6.0,25.4),c) for x,c in ((-2.8,'mint'),(-2.2,'terra'),(2.4,'bagAl'),(3.0,'cream'))]
cupboard(P,W,-7.6,0,24.6,4.4,5.6,2.6,'tealp',2,'copper'); [b(P,-7.6,5.85+k*.42,24.5,2.6,.40,1.5,c,.14) for k,c in enumerate(('cream','mint','cream','bagAl'))]; b(P,-7.6,2.9,23.18,4.6,.5,.07,'strap',.02)
# mirror cabinet right, towel rail left, laundry basket, bath mat
L_(P,[(0,0),(.9,0),(1.15,2.6),(1.1,2.6),(.86,.1),(0,.1)],22,T(5.0,0,24.0),'rope'); [ball(P,5.0+x,2.6,24.0+z,.6,c,12,.6) for x,z,c in ((-.3,.1,'cream'),(.4,-.2,'bagAl'),(.1,.4,'terra'))]
pipe(P,(12.4,7.0,9.5),(12.4,7.0,14.5),.09,'copper'); [b(P,12.35,5.6,z,.18,2.9,1.8,c,.08) for z,c in ((10.6,'terra'),(13.2,'cream'))]
# bath tub with lion feet at the left (own group: visible in 32 through the door): centre x 0, z 17.6 in clip 32 -> own part
M=g('TB_own_tub')
def tubf(off,k):
    def f(u,v): a=2*pi*u; q=lambda c:np.sign(c)*abs(c)**.75; s=.62+.38*sin(v*pi/2)**.6; return (3.3*s*q(cos(a))+off*q(cos(a)),k+(2.75-k)*v,1.65*s*q(sin(a))+off*q(sin(a)))
    return f
surf(M,tubf(0,.75),44,12,None,sw=sw('white'),closeu=True); surf(M,tubf(-.16,.95),44,12,None,sw=sw('white'),closeu=True,flip=True)
def rim(u,v): a=2*pi*u; q=lambda c:np.sign(c)*abs(c)**.75; t=2*pi*v; return ((3.24+.14*cos(t))*q(cos(a)),2.75+.12*sin(t),(1.6+.14*cos(t))*q(sin(a)))
surf(M,rim,44,8,None,sw=sw('white'),closeu=True); surf(M,rim,44,8,None,sw=sw('white'),closeu=True,flip=True); surf(M,lambda u,v:(2.1*(2*u-1),.78,1.05*(2*v-1)),2,2,None,sw=sw('white')); surf(M,lambda u,v:(2.0*(2*u-1),.96,1.0*(2*v-1)),2,2,None,sw=sw('white'),flip=True)
[(ball(M,x*1.9,.35,z*.85,.36,'copper',12),L_(M,[(0,0),(.4,0),(.3,.2),(.2,.9),(0,.9)],12,T(x*1.9,0,z*.85),'copper')) for x in (-1,1) for z in (-1,1)]; tube(M,[(-3.7,.0,.5),(-3.7,3.3,.5),(-3.5,3.7,.4),(-3.0,3.7,.2),(-2.8,3.4,.1)],.12,10,None,(1,1),sw('copper'))
M=g('TB_own_foam'); r3=np.random.default_rng(2)
for k in range(46): a=r3.uniform(0,2*pi); q=r3.uniform(0,1)**.5; ball(M,2.7*q*cos(a),r3.uniform(-.05,.22),1.2*q*sin(a),r3.uniform(.28,.55),'foam',10)
M=g('TB_own_duck'); ball(M,0,.28,0,.36,'duck',14,.8); ball(M,0,.72,-.18,.24,'duck',14); L_(M,[(0,0),(.12,0),(0,.2)],8,T(0,.70,-.38)@Rx(-90),'orange'); [ball(M,s*.12,.80,-.36,.04,'black',8) for s in (-1,1)]
# hallway wall: z 8, opening x -2.3..2.3, y 0..9.2, wainscot + paper + picture
M=g('TB_own_wallp','ti_houses'); u=1/7.2
for x0,x1,y0,y1 in ((-14,-2.3,4.0,17.5),(2.3,14,4.0,17.5),(-2.3,2.3,9.2,17.5)): box(M,(x1-x0,y1-y0,.8),T((x0+x1)/2,(y0+y1)/2,8),u,0,uvoff=((x0+x1)/2*u,(y0+y1)/2*u))
M=g('TB_own_wallw','sh_white')
for x0,x1 in ((-14,-2.3),(2.3,14)):
    wh(M,(x0+x1)/2,2.0,8,x1-x0,4.0,.98,0,.04); wh(M,(x0+x1)/2,4.08,7.86,x1-x0,.2,1.2,0,.05); wh(M,(x0+x1)/2,.4,7.8,x1-x0,.8,.98,0,.05); n=int((x1-x0)/.95); [wh(M,x0+(k+.5)*(x1-x0)/n,2.4,7.47,.1,3.0,.1,1,.03) for k in range(n)]
M=g('TB_own_wallf','sh_wood'); [wd(M,s*2.62,4.6,8,.7,9.3,1.25,1,.06) for s in (-1,1)]; wd(M,0,9.55,8,5.94,.7,1.25,0,.06)
M=g('TB_own_wallx'); pipe(M,(4.0,5.2,7.05),(12.6,5.2,7.05),.13,'copper',10); [pipe(M,(x,5.2,7.05),(x,5.2,7.55),.09,'copperd') for x in (4.6,8.2,12.0)]; [b(M,x,8.2,7.5,2.4,3.0,.16,'wood',.05) for x in (-5.8,-9.2)]; [b(M,x,8.2,7.40,1.9,2.5,.05,c,0) for x,c in ((-5.8,'mint'),(-9.2,'cream'))]; wd(g('TB_own_wallf','sh_wood'),-6.8,1.5,6.6,3.2,3.0,1.5,0,.08); L_(M,[(0,0),(.4,0),(.55,.6),(.3,1.2),(.4,1.4),(0,1.3)],16,T(-6.2,3.0,6.6),'terra'); leafy(M,-6.2,4.3,6.6,12,1.4,31); b(M,-7.6,3.12,6.5,1.0,.2,.7,'navy',.03)
# door (32, own_door): origin = hinge at the floor, 4.5 wide to -X, 9.1 high, teal
M=g('TX_own_door'); b(M,-2.25,4.55,0,4.46,9.0,.3,'tealp',.05)
for z in (-1,1):
    for x in (-1.25,-3.25): b(M,x,2.4,z*.17,1.5,3.2,.06,'tealpd',.04); b(M,x,6.6,z*.17,1.5,3.6,.06,'tealpd',.04)
    L_(M,[(0,0),(.26,0),(.26,.06),(.1,.1),(.09,.3),(.24,.4),(.22,.56),(0,.6)],14,T(-4.05,4.4,z*.15)@Rx(90*z),'copper')
[b(M,.04,y,0,.12,.8,.36,'copper',.03) for y in (1.4,7.6)]
# ============ hand props
teddy(g('TX_own_teddy'),T())
M=g('TX_own_tbelt'); 
def tb(u,v): a=2*pi*u; return (.80*cos(a),.86+.02*cos(a*2)+(v-.5)*.34,.79*sin(a)-.03)
surf(M,tb,30,2,None,sw=sw('strap'),closeu=True,flip=True); surf(M,lambda u,v:np.array(tb(u,v))*np.array([.95,1,.95]),30,2,None,sw=sw('strap'),closeu=True); b(M,0,.87,-.85,.40,.42,.08,'tin',.04)
M=g('TX_own_buckle'); b(M,0,0,0,1.25,.95,.16,'steel',.06); b(M,0,0,-.09,.85,.55,.08,'copper',.04); b(M,.0,0,-.14,.34,.34,.08,'red',.05)
M=g('TX_own_jamjar'); L_(M,[(0,.02),(.42,.02),(.48,.10),(.48,.86),(.40,1.0),(.40,1.12)],24,T(),'glass'); L_(M,[(0,.05),(.44,.06),(.45,.22),(.43,.20),(.40,.10),(0,.09)],20,T(),'jam'); [tube(M,[(.452*cos(a),.1,.452*sin(a)),(.456*cos(a+.05),h,.456*sin(a+.05))],.035,6,None,(1,1),sw('jam')) for a,h in ((.5,.6),(1.4,.42),(2.6,.7),(3.9,.5),(5.2,.62))]
M=g('TX_own_jamfull'); L_(M,[(0,.03),(.43,.03),(.455,.12),(.455,.78),(.0,.80)],24,T(),'jam')
M=g('TX_own_jamlid'); L_(M,[(0,0),(.46,0),(.47,.04),(.47,.20),(.43,.24),(0,.25)],24,T(),'red'); 
M=g('TX_own_label'); surf(M,lambda u,v:(.487*sin((u-.5)*1.9),.30+.42*v,-.487*cos((u-.5)*1.9)),12,1,None,sw=sw('paper'),flip=True); surf(M,lambda u,v:(.487*sin((u-.5)*1.9),.30+.42*v,-.487*cos((u-.5)*1.9)),12,1,None,sw=sw('paper')); ball(M,0,.51,-.47,.10,'jam',10,1,)
M=g('TX_own_brush'); L_(M,[(0,-.9),(.06,-.88),(.075,-.2),(.05,.25),(.09,.32),(.09,.5)],10,T(),'wood'); L_(M,[(.095,.32),(.10,.5),(.095,.52)],10,T(),'copper'); L_(M,[(.09,.5),(.12,.7),(.02,1.0),(0,1.0)],10,T(),'jam')
M=g('TX_own_scrub'); b(M,0,.12,0,1.3,.24,.62,'wood',.1); [b(M,-.5+(k%6)*.2,-.12,-.18+(k//6)*.18,.13,.30,.12,'cream',.02) for k in range(18)]
M=g('TX_own_helmet')   # head = classic round head, origin = head middle; open face with a rim, face to -Z
def hel(r,fl):
    def f(u,v): a=(u-.5)*2*pi*.80+pi/2; e=-0.75+v*(pi/2+.75); return (r*cos(e)*cos(a)*1.0,.08+r*1.02*sin(e),r*cos(e)*sin(a)*1.06+.02)
    surf(M,f,34,16,None,sw=sw('rose' if not fl else 'cream'),flip=not fl)
hel(1.04,False); hel(.94,True)
def helf(u,v): a=(u-.5)*2*pi*.22-pi/2; e=.62+v*(pi/2-.62); return (1.045*cos(e)*cos(a),.08+1.06*sin(e),1.10*cos(e)*sin(a)+.02)
surf(M,helf,10,8,None,sw=sw('rose')); surf(M,helf,10,8,None,sw=sw('rose'),flip=True); tube(M,[(.9*cos(a),-.60+.0*sin(a),.94*sin(a)*1.02) for a in np.linspace(-.35,pi+.35,24)],.09,8,None,(1,1),sw('rosed')); [ball(M,s*1.02,.25,-.12,.16,'steel',12) for s in (-1,1)]; [torus(M,1.06,.05,T(0,.10,.02)@Rx(90+t),'cream',36,6) for t in ()]
M=g('TX_own_visor') # origin = hinge axis through the head middle
def vis(u,v): a=(u-.5)*2*pi*.50-pi/2; y=-.42+.84*v; return (1.10*cos(a),y,1.16*sin(a))
for fl in (False,True): surf(M,vis,24,4,None,sw=sw('glass'),flip=fl)
tube(M,[vis(u,0) for u in np.linspace(0,1,20)],.045,6,None,(1,1),sw('rosed')); tube(M,[vis(u,1) for u in np.linspace(0,1,20)],.045,6,None,(1,1),sw('rosed'))
M=g('TX_own_mask'); surf(M,lambda u,v:(1.14*cos((u-.5)*2.2-pi/2),-.26+.52*v*(1-.25*cos((u-.5)*12)**8),1.20*sin((u-.5)*2.2-pi/2)),24,4,None,sw=sw('plum')); surf(M,lambda u,v:(1.14*cos((u-.5)*2.2-pi/2),-.26+.52*v*(1-.25*cos((u-.5)*12)**8),1.20*sin((u-.5)*2.2-pi/2)),24,4,None,sw=sw('plum'),flip=True)
# cat: lies like a loaf / hangs over the hand; origin = belly bottom, looks to -Z, 2.7 long
M=g('TX_own_cat'); ball(M,0,.78,.25,.82,'catO',20,.92,np.diag([.95,1,1.45,1.])); ball(M,0,.55,-.1,.62,'catW',16,.75); ball(M,0,1.42,-1.15,.62,'catO',20,.92); ball(M,0,1.26,-1.55,.30,'catW',14,.75); ball(M,0,1.36,-1.83,.06,'rosed',8)
for s in (-1,1):
    ball(M,s*.24,1.55,-1.64,.13,'duck',12); ball(M,s*.24,1.55,-1.735,.065,'black',10); b(M,s*.24,1.665,-1.70,.30,.09,.13,'catO',.03); L_(M,[(.24,0),(.0,.46)],10,T(s*.36,1.80,-1.05)@Rz(-s*16),'catO'); L_(M,[(.15,0),(.0,.30)],10,T(s*.36,1.82,-1.12)@Rz(-s*16),'rose'); [tube(M,[(s*.2,1.24-.06*k,-1.72),(s*.62,1.28-.10*k,-1.74)],.012,4,None,(1,1),sw('white')) for k in range(2)]
    for z in (-.75,1.0): ball(M,s*.45,.20,z,.26,'catO',12,.75); ball(M,s*.45,.16,z-.2,.19,'catW',10,.8)
for k in range(4): torus(M,.80-.05*abs(k-1),.055,T(0,.82,-.25+k*.36)@np.diag([.955,.935,1,1.]),'catD',28,6)
tube(M,[(0,.7,1.35),(.25,.6,1.9),(.65,.5,2.2),(1.05,.65,2.15),(1.2,.95,1.95)],.17,10,None,(1,1),sw('catO')); ball(M,1.2,.98,1.93,.18,'catD',10)
M=g('TX_own_glue'); L_(M,[(0,0),(.42,0),(.45,.08),(.45,1.0),(.2,1.25),(.16,1.5),(.04,1.75),(0,1.75)],20,T(),'white'); L_(M,[(.17,1.42),(.05,1.8),(0,1.8)],14,T(),'orange'); [ball(M,s*.13,.75,-.42,.09,'white',10) for s in (-1,1)]; [ball(M,s*.13,.75,-.50,.04,'black',8) for s in (-1,1)]; b(M,0,.94,-.40,.62,.2,.18,'black',.05); tube(M,[(-.16,.50,-.45),(0,.42,-.46),(.16,.50,-.45)],.025,5,None,(1,1),sw('black')); L_(M,[(.455,.05),(.462,.06),(.462,.34),(.455,.35)],20,T(),'teal')
M=g('TX_own_toast'); b(M,0,0,0,.80,.80,.15,'toast',.06); b(M,0,0,0,.88,.88,.12,'toastd',.05)
M=g('TX_own_car'); b(M,0,.42,0,.9,.4,1.7,'red',.14); b(M,0,.74,.1,.7,.36,.8,'glass',.12); [L_(M,[(0,-.08),(.22,-.08),(.22,.08),(0,.08)],12,T(s*.46,.22,z)@Rz(90),'black') for s in (-1,1) for z in (-.5,.5)]
write('TR','trooms.json'); json.dump([(p,s,m.tolist(),w,h,k) for p,s,m,w,h,k in FR],open('tframes.json','w'))
def cfr(m): r=[m[0][3],m[1][3],m[2][3],*m[0][:3],*m[1][:3],*m[2][:3]]; return 'CFrame.new('+','.join('%.4f'%v for v in r)+')'
luau(['trooms.json'],'/tmp/pv/new/TiltProps.luau.txt'); open('/tmp/pv/new/TiltFrames.luau.txt','w').write('return {\n'+'\n'.join('\t{"%s", %s, %.2f, %.2f, "%s"},'%(p,cfr(m),w,h,k) for p,s,m,w,h,k in FR)+'\n}\n')
