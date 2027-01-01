# the red raincoat: own meshes in its own frame. y 0 = floor, looks along -Z, height 5.6 with the hood up (scale 1 = Penny)
from geo import *
import json
from hall import sw
OUT.clear(); rng=np.random.default_rng(2)
def prof(v): # half width, half depth of the body at v = 0 shoulder .. 1 hem
    y=4.02+(0.92-4.02)*v; w=np.interp(v,[0,.06,.16,.45,1],[.62,1.02,1.20,1.30,1.68]); d=np.interp(v,[0,.06,.16,.45,1],[.40,.60,.72,.84,1.22]); return y,w,d
def body(a,v,inn=0): # a = angle, 0 = front (-Z), + = to its right hand (+X)
    y,w,d=prof(v); n=2.6; c,s=cos(a),sin(a); k=(abs(c)**n+abs(s)**n)**(-1/n); f=.075*v*(sin(a*9+.6)+.5*sin(a*17+1.9))+.03*sin(v*17+a*3)*(1-v)*.6+.05*np.exp(-((v-.40)/.05)**2)*sin(a*5+1); 
    r=1-inn; return np.array([(w*r+f)*k*s,y,-(d*r+f*.8)*k*c])
OPEN=rad(13) # half of the front gap behind the flaps
HG=rad(62) # flaps turn round this place
def two(M,f,nu,nv,uv,th=.045,flip=False):
    surf(M,f,nu,nv,None,uv,flip=flip)
M=Mesh(); surf(M,lambda u,v:body(HG+(2*pi-2*HG)*u,v),56,26,None,(3,1.6)); 
P=M.arr()[0]; save('SH_c_back',M,'sh_vinyl')
M=Mesh()
for sd in (1,-1): surf(M,lambda u,v:body(sd*(HG+rad(58)*u),v),20,26,None,(1.1,1.6),flip=sd<0)
save('SH_c_side',M,'sh_vinyl')
# inside: very dark red, folds at the edge
M=Mesh(); surf(M,lambda u,v:body(HG+(2*pi-2*HG)*u,v,.06),56,16,None,sw=sw('darkred'),flip=True); save('SH_c_in',M,'sh_pal'); M=Mesh()
for sd in (1,-1): surf(M,lambda u,v:body(sd*(HG+rad(58)*u),v,.06),20,16,None,sw=sw('darkred'),flip=sd>0)
save('SH_c_lin',M,'sh_pal')
# back of the open coat with a hole in it: red cloth all round, the endless dark only in the middle (clips 94, 95)
def hol(u,v,inn=.06):
    a=2*pi*u; e=np.array([sin(a),-cos(a)]); hx_,hy_=.80,.36 # ellipse in (angle, height)
    q=np.array([hx_*e[0],hy_*e[1]]); m_=max(abs(e[0]),abs(e[1])); B_=np.array([(pi-HG)*e[0]/m_,.5*e[1]/m_]); w=q+(B_-q)*v; return body(pi-w[0],.5+w[1],inn)
M=Mesh(); surf(M,lambda u,v:hol(u,v),64,12,None,(3,1.2)); surf(M,lambda u,v:hol(u,v,0),64,12,None,(3,1.2),flip=True); save('SH_c_inh',M,'sh_vinyl')
M=Mesh()
def tu2(u,v): p=hol(u,0); c0=np.array([0,2.45,0]); k=1-.35*v; return np.array([p[0]*k,c0[1]+(p[1]-c0[1])*k,p[2]*(1-v)+(6.5)*v])
surf(M,tu2,64,12,None,sw=sw('blackred')); surf(M,tu2,64,12,None,sw=sw('blackred'),flip=True); M.add([(-1.2,.9,6.4),(1.2,.9,6.4),(1.2,4,6.4),(-1.2,4,6.4)],[(0,0,-1)]*4,[sw('blackred')]*4,[(0,1,2),(0,2,3),(0,2,1),(0,3,2)]); save('SH_c_dee2',M,'sh_pal')
# deep dark behind the opening
M=Mesh()
for k,(z,s,c) in enumerate(((.25,.97,'darkred'),(1.2,.80,'blackred'),(2.6,.62,'blackred'),(4.6,.46,'blackred'))): pass
def tun(u,v): a=2*pi*u; w=1.24*(1-.50*v); h=1.62*(1-.45*v); w+=.05*sin(a*7+v*9); return np.array([w*sin(a),2.45+h*cos(a),.36+5.2*v])
surf(M,tun,40,14,None,sw=sw('blackred')); surf(M,tun,40,14,None,sw=sw('blackred'),flip=True); M.add([(-.9,1.2,5.5),(.9,1.2,5.5),(.9,3.7,5.5),(-.9,3.7,5.5)],[(0,0,-1)]*4,[sw('blackred')]*4,[(0,1,2),(0,2,3),(0,2,1),(0,3,2)]); save('SH_c_deep',M,'sh_pal')
# two front flaps, frame at the hinge line: x = +-hx, z = hz
hx,hz=body(HG,.45)[0],body(HG,.45)[2]
for s,n in ((1,'R'),(-1,'L')):
    M=Mesh(); edge=rad(7) if s>0 else rad(-1) # the right one lies over the left one in the middle
    f=lambda u,v:(lambda q:np.array([q[0]-s*hx,q[1],q[2]-hz-(.05 if s>0 else 0)*(1-u)]))(body(s*(( -edge)*(1-u)+HG*u) ,v)*np.array([1,1,1.0]))
    surf(M,f,18,26,None,(.7,1.6),flip=s>0); surf(M,lambda u,v:np.array(f(u,v))+[0,0,.05],18,26,None,(.7,1.6),flip=s<0)
    if s>0: pass
    save('SH_c_flap'+n,M,'sh_vinyl')
# seams: placket line, collar band, two pockets, hem band as an extra thick ring
M=Mesh(); surf(M,lambda u,v:body(HG+(2*pi-2*HG)*u,.955+.045*v,-.018),56,2,None,(3,.1)); 
for s in (-1,1):
    pass
save('SH_c_hem',M,'sh_vinyl')
for s,n in ((1,'R'),(-1,'L')):
    M=Mesh(); a0=s*rad(38)
    def pk(u,v): a=a0+s*rad(15)*(2*u-1); q=body(a,.52+.17*v,-.035); return np.array([q[0]-s*hx,q[1],q[2]-hz])
    surf(M,pk,6,6,None,(.4,.4),flip=s>0); 
    def fl(u,v): a=a0+s*rad(17)*(2*u-1); q=body(a,.50+.06*v,-.06-.02*v); return np.array([q[0]-s*hx,q[1],q[2]-hz])
    surf(M,fl,6,3,None,(.4,.15),flip=s>0); save('SH_c_pock'+n,M,'sh_vinyl')
# hood: open to the front, rim rolled, point at the back
def hood(u,v,inn=0): # u round the opening (0..1 = from chin right over the top to chin left), v = from rim to back
    a=pi*(-.975+1.95*u); R=1-inn; rx,ry=.98*R,1.02*R; e=cos(v*pi/2)**.62 if v<1 else 0; z=-.74+1.62*sin(v*pi/2)**.9; pt=.22*max(0,cos(a))**2*sin(v*pi)*.6
    return np.array([rx*sin(a)*e*(1+.05*sin(v*7+a*2)),4.62+ry*cos(a)*e*(1.0)+pt-.10*v, z*R])
M=Mesh(); surf(M,hood,36,16,None,(1.6,1.0),flip=True); tube(M,[hood(u,0.0)+np.array([0,0,-.02]) for u in np.linspace(0,1,37)],.085,8,None,(.2,1.6)); save('SH_c_hood',M,'sh_vinyl')
M=Mesh(); surf(M,lambda u,v:hood(u,v,.05),36,16,None,sw=sw('blackred')); 
save('SH_c_hoodin',M,'sh_pal')
# neck: closes hood and body
M=Mesh(); surf(M,lambda u,v:np.array([(.66+.10*sin(pi*v))*sin(2*pi*u),3.92+.36*v,-(.46+.08*sin(pi*v))*cos(2*pi*u)]),24,4,None,(1,.2)); save('SH_c_neck',M,'sh_vinyl')
# two folds of red cloth that open and close like eyelids (clip 135): one lid, 4 copies
M=Mesh(); surf(M,lambda u,v:np.array([.34*(2*u-1),.17*sin(pi*u)*(1-v)-.02*v, -.16*sin(pi*u)*sin(pi*(.25+.5*v))]),12,6,None,(.2,.1),flip=True); surf(M,lambda u,v:np.array([.34*(2*u-1),.17*sin(pi*u)*(1-v)-.02*v, .02-.13*sin(pi*u)*sin(pi*(.25+.5*v))]),12,6,None,(.2,.1)); save('SH_c_lid',M,'sh_vinyl')
# mask: thin curved plate with skin colour, blond fringe; the face picture lies on a small part in front
M=Mesh(); 
def mk(u,v): x=1.26*(u-.5); y=1.20*(.5-v); r=1-.10*(abs(2*u-1)**4*abs(2*v-1)**4); return np.array([x*r,y*r,.18*(2*u-1)**2+.03*(2*v-1)**2])
surf(M,mk,14,10,None,sw=sw('skin')); surf(M,lambda u,v:np.array(mk(u,v))+[0,0,.05],14,10,None,sw=sw('skin'),flip=True); surf(M,mk,14,10,None,sw=sw('skin'),flip=True)
for k in range(7): x=-.54+k*.18; box(M,(.20,.34-.04*abs(k-3)*.0+.05*(k%2),.10),T(x,.52-.02*abs(k-3),-.02+.25*x*x)@Rz(-10+k*3),sw=sw('blond'),bev=.045)
for sd in (-1,1):
    for k in range(3): box(M,(.17,.95-.08*k,.16),T(sd*(.66+.05*k),-.05-.05*k,.16+.12*k)@Rz(sd*4),sw=sw('blond'),bev=.07)
save('SH_c_mask',M,'sh_pal')
# button: 4 holes, thread cross
M=Mesh(); lathe(M,[(0,-.055),(.15,-.055),(.185,-.03),(.185,.02),(.15,.04),(.14,.018),(0,.018)],18,T()@Rx(-90),sw=sw('black')); 
for a in (45,135): box(M,(.03,.16,.03),T(0,0,-.03)@Rz(a),sw=sw('paper'),bev=.005)
save('SH_c_btn',M,'sh_pal')
# one piece of sleeve: tube with even folds, runs along -Y from 0 to -1, radius .5 at the start; made long by scaling
M=Mesh(); surf(M,lambda u,v:np.array([(.43+.034*sin(v*pi*2)**2+.018*sin(u*6*pi+v*5))*cos(2*pi*u),.06-1.12*v,(.43+.034*sin(v*pi*2)**2+.018*cos(u*4*pi+v*4))*sin(2*pi*u)]),18,12,None,(1,.5),closeu=True); surf(M,lambda u,v:np.array([.38*cos(2*pi*u),.05-1.10*v,.38*sin(2*pi*u)]),18,2,None,(1,.3),closeu=True,flip=True); save('SH_c_seg',M,'sh_vinyl')
M=Mesh(); surf(M,lambda u,v:np.array([(.46+.03*sin(pi*v))*cos(2*pi*u),-.24*v,(.46+.03*sin(pi*v))*sin(2*pi*u)]),20,4,None,(1,.12),closeu=True); surf(M,lambda u,v:np.array([.40*cos(2*pi*u),-.24*v,.40*sin(2*pi*u)]),20,1,None,(1,.12),closeu=True,flip=True); surf(M,lambda u,v:np.array([(.40+.07*v)*cos(2*pi*u),-.24,(.40+.07*v)*sin(2*pi*u)]),20,1,None,(1,.05),closeu=True); save('SH_c_cuff',M,'sh_vinyl')
# the hole of the sleeve: dark
M=Mesh(); surf(M,lambda u,v:np.array([.39*(1-v)*cos(2*pi*u),.10,.39*(1-v)*sin(2*pi*u)]),18,1,None,sw=sw('blackred'),closeu=True);surf(M,lambda u,v:np.array([.39*(1-v)*cos(2*pi*u),.13,.39*(1-v)*sin(2*pi*u)]),18,1,None,sw=sw('blackred'),closeu=True,flip=True); save('SH_c_hole',M,'sh_pal')
# red rubber boot, empty (dark inside), own frame: sole on y 0
M=Mesh(); BO=[(0,.04),(.46,.04),(.50,.12),(.46,.34),(.42,.7),(.44,1.15),(.52,1.18),(.52,1.30),(.44,1.32),(.41,1.2),(.38,.6),(0,.5)]
lathe(M,BO,20,T(),(1,1)); surf(M,lambda u,v:np.array([.44*cos(2*pi*u)*(1-.12*(v>.7)),.04+.50*sin(pi*v/2)**.7*0+ .02+.42*(1-v)**.0*0+ .23+.23*sin(2*pi*u), -.12-.62*v*(1) ]) if False else np.array([.44*sin(pi*v)**.35*cos(2*pi*u),.25+(.22)*sin(pi*v)**.4*sin(2*pi*u),-.05-.72*(1-cos(pi*v))/2]),18,12,None,(1,.6),closeu=True); save('SH_c_boot',M,'sh_vinyl')
# white glove, thumb up: fist with four fingers, empty sleeve of cloth at the wrist. fingers to -Y, thumb to +X... own frame: wrist at 0
M=Mesh()
def cap(p,q,r,s='cream'): 
    p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); pts=[p+d*t for t in np.linspace(0,1,9)]; k=r/L
    tube(M,[p-d/L*r*c for c in (.98,.8,.5)]+[p,q]+[q+d/L*r*c for c in (.5,.8,.98)],r,10,None,(1,1),sw(s),rad_f=lambda v:[.2,.6,.87,1,1,.87,.6,.2][int(round(v*7))])
box(M,(.62,.66,.40),T(0,-.42,0),sw=sw('pearl'),bev=.17)
for k in range(4): y=-.18-.165*k; cap((-.10,y,-.26),(.20,y,-.30),.095,'pearl'); cap((.24,y,-.24),(.24,y,.02),.09,'pearl')
save('SH_c_glove',M,'sh_pal'); M=Mesh(); cap((0,0,0),(.0,.42,0),.135,'pearl'); cap((0,.42,0),(-.05,.66,.02),.125,'pearl'); save('SH_c_gthumb',M,'sh_pal')
# folded coat: a cushion of k layers. square 1 x 1, thickness 1 (scaled): soft edges, folds seen at two sides
M=Mesh(); surf(M,lambda u,v:np.array([(u-.5)*(1-.02*sin(9*v)),.5-.10*(abs(2*u-1)**6+abs(2*v-1)**6)+.03*sin(u*5+v*7),(v-.5)*(1-.02*sin(7*u))]),12,12,None,(.6,.6)); surf(M,lambda u,v:np.array([(u-.5),-.5,(v-.5)]),4,4,None,(.6,.6),flip=True)
for j in range(4):
    y0,y1=-.5+j*.25*.94,-.5+(j+1)*.25*.94
    for a in range(4):
        surf(M,lambda u,v:(lambda q:np.array([q[0],q[1],q[2]]))((T()@Ry(a*90)@np.array([(u-.5),y0+(y1-y0)*v,.5-.0+.030*sin(pi*v),1]))[:3]),4,5,None,(.6,.08))
save('SH_c_fold',M,'sh_vinyl')
d={n:(v[0].tolist(),v[1].tolist(),v[2]) for n,v in OUT.items()}; json.dump(d,open('coat.json','w')); json.dump(dict(hx=hx,hz=hz,btn=[body(0,v)[[1,2]].tolist() for v in (.14,.29,.44,.59,.74,.89)]),open('coat_info.json','w')); print(len(d),sum(v[3] for v in OUT.values()),open('coat_info.json').read())
