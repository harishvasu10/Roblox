from base import *
rng=np.random.default_rng(2)
# ---------------------------------------------------------------- gate: iron leaf, hinge at the origin, runs to +X, 5.5 wide, 7 high
M=g('ST_leaf'); W=5.5
def top(x): return 6.0+1.0*sin(pi/2*x/W)
for x in (.12,W-.12): pipe(M,(x,.35,0),(x,top(x)+.35,0),.12,'iron',10)
for y in (.6,3.1): b(M,W/2,y,0,W-.2,.22,.16,'iron',.03)
tube(M,[(x,top(x),0) for x in np.linspace(.1,W-.1,14)],.11,8,None,(1,1),sw('iron'))
for k in range(1,10): 
    x=.12+k*(W-.24)/10; pipe(M,(x,.6,0),(x,top(x)+.55,0),.055,'iron',7); L_(M,[(0,.42),(.07,.26),(.15,.12),(.05,0),(.05,-.05)][::-1],8,T(x,top(x)+.55,0),'brass')
for k in range(5):
    cx=.65+k*1.05; 
    for s in (-1,1): tube(M,[(cx+s*(.26-.05*t)*cos(t*1.25+pi/2)*(1-.12*t)+0,1.85+s*.0+(.75-.12*t)*sin(t*1.25+pi/2)*.8*(1 if s>0 else 1),0) for t in np.linspace(0,4.4,18)],.045,6,None,(1,1),sw('iron'))
# iron railing, 6 wide, 3.6 high, stands on the low wall
M=g('ST_rail')
for y in (.35,2.7): b(M,3,y,0,6,.16,.12,'iron',.02)
for k in range(9): x=.33+k*.667; pipe(M,(x,0,0),(x,3.2,0),.05,'iron',7); L_(M,[(0,.40),(.06,.25),(.13,.11),(.05,0)][::-1],8,T(x,3.2,0),'iron')
# ---------------------------------------------------------------- bicycle, along X, stands on the ground
def bike(n,c,c2):
    M=g(n); R=1.05; wx=1.75
    for s in (-1,1):
        torus(M,R,.10,T(s*wx,R+.1,0),'black',30,7); torus(M,R-.12,.05,T(s*wx,R+.1,0),'steel',30,6); [pipe(M,(s*wx,R+.1,0),(s*wx+(R-.1)*cos(a),R+.1+(R-.1)*sin(a),0),.012,'steel',4,1) for a in np.linspace(0,2*pi,13)[:-1]]; L_(M,[(0,-.16),(.09,-.16),(.09,.16),(0,.16)],10,T(s*wx,R+.1,0)@Rx(90),'steel')
        tube(M,[(s*wx+(R+.18)*cos(a),R+.1+(R+.18)*sin(a),0) for a in np.linspace(.35,2.6,12)],.085,6,None,(1,1),sw(c2))
    hub=(-.25,1.0,0); seat=(-.62,2.55,0); head=(1.18,2.75,0); rear=(-wx,R+.1,0); front=(wx,R+.1,0)
    for a,d,r in ((hub,seat,.085),(seat,head,.085),(hub,head,.10),(seat,rear,.05),(hub,rear,.055),(head,(1.05,3.15,0),.08)): pipe(M,a,d,r,c,9)
    for s in (-1,1): pipe(M,(1.2,2.6,s*.13),(wx,R+.1,s*.16),.05,c,7)
    tube(M,[(1.0,3.25,s*.0+z) if abs(z)<.3 else (1.0-.35*(abs(z)-.3)/.6,3.28,z) for z in np.linspace(-.95,.95,13) for s in (1,)],.055,7,None,(1,1),sw('steel')); [pipe(M,(.78,3.28,s*.72),(.62,3.28,s*1.0),.085,'black',8) for s in (-1,1)]
    pipe(M,seat,(-.70,2.95,0),.05,'steel',8); b(M,-.75,3.02,0,1.0,.16,.42,'woodd',.07); L_(M,[(0,-.05),(.36,-.05),(.36,.05),(0,.05)],16,T(*hub)@Rx(90),'steel'); [b(M,hub[0]+s*.45,hub[1]-s*.32,s*.34,.36,.08,.26,'black',.02) for s in (-1,1)]; pipe(M,(hub[0]-.45,hub[1]+.32,-.2),(hub[0]+.45,hub[1]-.32,.2),.035,'steel',6)
    b(M,1.75,2.95,0,.9,.62,1.1,'rope',.08); L_(M,[(0,0),(.14,.02),(.14,.12),(0,.18)],10,T(.95,3.38,.4),'brass'); pipe(M,(-.35,1.0,-.1),(-.55,.02,-.55),.04,'steel',6)
bike('ST_bikeA','bagA','bagAl'); bike('ST_bikeB','green','cream')
M=g('ST_rack'); pipe(M,(-4.2,.9,0),(4.2,.9,0),.07,'steel',8); [tube(M,[(x-.25,0,-.6),(x-.25,.9,-.3),(x-.25,1.5,0),(x+.25,1.5,0),(x+.25,.9,-.3),(x+.25,0,-.6)],.06,7,None,(1,1),sw('steel')) for x in np.linspace(-3.6,3.6,7)]
# ---------------------------------------------------------------- playground: swings, seesaw, rider, bench flowers, chalk hopscotch
M=g('ST_swing')
for x in (-5,5):
    for s in (-1,1): pipe(M,(x,9.2,0),(x+(.5 if x>0 else -.5),0,s*2.6),.16,'red' if x>0 else 'bluel',10)
    pipe(M,(x,4.2,-1.42),(x,4.2,1.42),.10,'yellow',8)
pipe(M,(-5.4,9.2,0),(5.4,9.2,0),.17,'yellow',12)
M=g('ST_seat') # hangs from its origin (top), 6.6 long
for s in (-1,1): 
    for k in range(18): torus(M,.10,.022,T(s*.85,-.18-k*.345,0)@Ry(90 if k%2 else 0)@np.diag([.7,1.7,1,1.]),'chainc',10,5)
    pipe(M,(s*.85,-6.35,-.1),(s*.85,-6.35,.1),.05,'steel',6)
b(M,0,-6.45,0,2.1,.16,.75,'rubber',.06)
M=g('ST_seesaw'); L_(M,[(0,0),(1.0,0),(.8,.4),(.3,1.5),(0,1.5)],16,T(),'greend'); wm=T(0,1.55,0)@Rz(11); box(g('ST_seesaw'),(9.6,.24,.95),wm,sw=sw('orange'),bev=.08); [box(M,(.9,.12,.8),wm@T(s*4.1,.18,0),sw=sw('blue'),bev=.05) for s in (-1,1)]; [tube(M,[(wm@np.array([s*3.3+.0,.1,-.35,1]))[:3],(wm@np.array([s*3.25,1.0,-.35,1]))[:3],(wm@np.array([s*3.25,1.0,.35,1]))[:3],(wm@np.array([s*3.3,.1,.35,1]))[:3]],.05,7,None,(1,1),sw('steel')) for s in (-1,1)]
M=g('ST_spring') # little rocket on a spring
tube(M,[(.34*cos(t),.1+t*.045,.34*sin(t)) for t in np.linspace(0,2*pi*5,70)],.07,6,None,(1,1),sw('greyd')); L_(M,[(0,0),(.6,0),(.6,.1),(0,.1)],14,T(),'greyd')
L_(M,[(0,-1.5),(.35,-1.35),(.55,-.5),(.55,.5),(.35,1.35),(0,1.7)],16,T(0,2.05,0)@Rx(90)@Rz(0),'rockr'); pipe(M,(-.75,2.75,-.5),(.75,2.75,-.5),.07,'steel',8); b(M,0,2.65,.45,.8,.2,.9,'yellow',.08); [b(M,s*.6,2.0,1.1,.1,.7,.8,'yellow',.04) for s in (-1,1)]
write('ST','street.json')
# ---------------------------------------------------------------- chalk pictures (white dusty lines on nothing), 1024 x 1024
import random
def chalk(name,fn):
    n=1024; L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L); rr=random.Random(4)
    def ln(P,c,w=13): 
        for _ in range(2): d.line([(x+rr.uniform(-2.5,2.5),y+rr.uniform(-2.5,2.5)) for x,y in P],fill=c+(255,),width=w,joint='curve')
        for x,y in (P[0],P[-1]): d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=c+(255,))
    def ci(x,y,r,c,w=13,ry=None): ry=ry or r; ln([(x+r*cos(t),y+ry*sin(t)) for t in np.linspace(0,2*pi,30)],c,w)
    def fill(P,c,s=17,w=9): # hatching inside a polygon
        m=Image.new('L',(n,n),0); ImageDraw.Draw(m).polygon(P,fill=255); h=Image.new('RGBA',(n,n),(0,0,0,0)); q=ImageDraw.Draw(h)
        for k in range(-n,n,s): q.line([(k+rr.uniform(-3,3),0),(k+n*.8,n)],fill=c+(215,),width=w)
        L.paste(h,(0,0),Image.composite(h.getchannel('A'),Image.new('L',(n,n),0),m))
    fn(ln,ci,fill,d); A=np.asarray(L,float).copy(); g_=np.random.default_rng(6); a=g_.random((n,n)); a2=np.asarray(Image.fromarray((g_.random((256,256))*255).astype('u1')).resize((n,n),2),float)/255
    A[...,3]*=np.clip(.30+1.1*a*.5+.75*a2,0,1); L=Image.fromarray(np.clip(A,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(.8)); L.save(TEX+name)
WHT,VIO,ORA,YEL,RED,BLU,GRN=(244,242,236),(190,140,232),(240,168,92),(250,220,112),(240,70,64),(130,190,240),(150,214,140)
def kid(ln,ci,x,y,s,c,run=1,face='O'):
    ci(x,y-1.55*s,.55*s,WHT,11); ln([(x,y-s),(x-.1*s*run,y+.35*s)],c,20); ln([(x,y-.75*s),(x+.75*s*run,y-1.25*s)],c); ln([(x,y-.75*s),(x-.7*s*run,y-.9*s)],c); ln([(x-.1*s*run,y+.35*s),(x+.65*s*run,y+.75*s),(x+.45*s*run,y+1.35*s)],c); ln([(x-.1*s*run,y+.35*s),(x-.65*s*run,y+.8*s),(x-1.2*s*run,y+.65*s)],c)
    for e in (-.2,.2): ci(x+e*s,y-1.65*s,.05*s,WHT,8)
    ci(x,y-1.35*s,.13*s,WHT,8)
def monster(ln,ci,fill,d):
    # a tower of desks with six eyes and long arms on the right, three kids run to the left
    for k,(x0,x1,y0,y1) in enumerate(((560,900,640,860),(600,940,440,630),(560,880,250,430))): P=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]; fill(P,(196,92,70)); ln(P,ORA,14); ln([(x0+30,y1),(x0+20,y1+(110 if k==0 else 14))],ORA); ln([(x1-30,y1),(x1-20,y1+(110 if k==0 else 14))],ORA)
    for x,y in ((620,310),(720,295),(820,310),(650,375),(720,365),(790,378)): ci(x,y,27,GRN,11); ci(x-6,y+4,8,WHT,9)
    ln([(585,405)]+[(600+k*22,425-(22 if k%2 else 0)) for k in range(13)]+[(870,405)],YEL,10)
    for P in ([(565,470),(440,330),(330,470),(300,600)],[(880,480),(975,360),(985,620),(950,820)],[(570,700),(450,620),(400,760)],[(760,250),(700,110),(520,120),(430,230)]):
        ln(P,VIO,22); x,y=P[-1]; [ln([(x,y),(x+48*cos(a),y+48*sin(a))],VIO,12) for a in (1.0,1.7,2.4,3.1)]
    kid(ln,ci,140,560,88,BLU,-1); kid(ln,ci,300,840,82,GRN,-1); kid(ln,ci,120,850,74,YEL,-1)
    for x,y in ((60,250),(150,200),(60,330)): ln([(x,y),(x+60,y-14)],WHT,8)
chalk('sr_chalk_monster.png',monster)
def penny(ln,ci,fill,d):
    # Penny in the red raincoat holds hands with two kids, a big sun, a heart
    P=[(420,420),(604,420),(700,800),(324,800),(420,420)]; fill(P,RED,14,10); ln(P,RED,16); ci(512,300,140,RED,18); ci(512,310,92,YEL,13)
    for s in (-1,1): ci(512+s*34,296,9,WHT,12); ln([(512+s*52,300),(512+s*92,350),(512+s*96,400)],YEL,16)
    ln([(470,342),(492,362),(532,362),(554,342)],WHT,11)
    for y in (490,580,670,760): ci(512,y,13,WHT,9)
    for s in (-1,1): 
        ln([(512+s*90,480),(512+s*215,560)],RED,26); ln([(512+s*80,800),(512+s*80,900),(512+s*115,905)],RED,26); x=512+s*330; c=BLU if s<0 else GRN; ci(x,430,62,WHT,12); ln([(x,495),(x,680)],c,22); ln([(x,560),(512+s*222,562)],c); ln([(x,560),(x+s*90,640)],c); ln([(x,680),(x-40,850)],c); ln([(x,680),(x+40,850)],c); ln([(x-24,445),(x-8,462),(x+10,462),(x+26,445)],WHT,8); [ci(x+e,420,5,WHT,9) for e in (-20,20)]
    ci(140,140,74,YEL,15); [ln([(140+100*cos(a),140+100*sin(a)),(140+140*cos(a),140+140*sin(a))],YEL,12) for a in np.linspace(0,2*pi,11)[:-1]]
    H=[(850+16*3.6*sin(t)**3,150-3.6*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))) for t in np.linspace(0,2*pi,40)]; fill(H,(240,120,150)); ln(H,(240,120,150),12); ln([(60,915),(970,925)],GRN,12)
chalk('sr_chalk_penny.png',penny)
def hop(ln,ci,fill,d):
    y=960
    for k,row in enumerate(([1],[2],[3,4],[5],[6,7],[8])): 
        for j,_ in enumerate(row): x=512+(j-(len(row)-1)/2)*170; ln([(x-82,y),(x+82,y),(x+82,y-140),(x-82,y-140),(x-82,y)],(WHT,YEL,BLU,WHT,(240,150,190),GRN)[k],12)
        y-=150
chalk('sr_chalk_hop.png',hop)
