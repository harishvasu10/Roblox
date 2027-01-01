# (*16*) Tilt: kids' bedroom TK, Grandma's room TG, kitchen TC, toy shop TO, bathroom + hallway TB, hand props TX. Studs, H = 5.6, room as in rooms.py (camera at -Z, left of the picture = +X)
import base
for n,c in dict(tealp=(58,122,124),tealpd=(38,86,90),strap=(228,116,34),strapd=(170,80,22),copper=(184,112,70),copperd=(130,76,46),jam=(150,16,26),jamd=(96,8,18),teddy=(150,102,62),teddyl=(206,166,116),rose=(229,143,163),rosed=(176,98,118),lilac=(172,160,190),toast=(204,150,86),toastd=(140,88,44),duck=(240,196,60),foam=(240,244,246),tin=(120,128,136),catO=(212,128,56),catD=(160,86,34),catW=(240,226,206),mint=(170,196,180),terra=(186,104,76)).items(): base.PAL[n]=(len(base.PAL),c)
from roomlib import *
def screw(M,x,y,z,m=None,r=.13): L_(M,[(0,0),(r,0),(r,.05),(r*.6,.09),(0,.1)],10,(m if m is not None else T())@T(x,y,z),'tin'); 
def bracket(M,x,z,sx=1,h=1.0):  # steel foot that screws a leg to the floor
    b(M,x,.07,z,1.0,.14,1.0,'tin',.03); b(M,x+sx*.32,h/2,z,.12,h,.7,'tin',.03); [screw(M,x+a*.34,.14,z+c*.34) for a in (-1,1) for c in (-1,1)]
def blanket(n,hw,up):
    M=g(n,'sh_cloth')
    def f(u,v):
        s=(u-.5)*2; a=abs(s); z=20.1-6.5*v; T_=.74; R=.34; W=hw+.40
        def top(X): return 2.90+(1.42*np.exp(-(X/1.95)**8)*(1-.35*max(0,(v-.45)/.55)) if up else .10+.05*sin(v*9+X*1.4))+.045*sin(X*4.1+v*7)+.03*sin(v*17+X*1.8)
        if a<=T_: X=a/T_*(W-R); y=top(np.sign(s)*X)
        else:
            k=(a-T_)/(1-T_); y0=top(np.sign(s)*(W-R)); L=R*pi/2; H=1.20; l=k*(L+H)
            if l<L: q=l/R; X=W-R+R*sin(q); y=y0-R*(1-cos(q))
            else: h=l-L; X=W+(.035+.045*sin(v*30))*min(1,h/.5); y=y0-R-h
        if v>.985: y=min(y,2.95)
        return (np.sign(s)*X,y,z)
    surf(M,f,72,48,None,(.62,.72),flip=True); surf(M,f,72,48,None,(.62,.72))
    def r(u,v): a=2*pi*u; x=(v-.5)*2; X=x*(hw+.26); top=2.92+(1.42*np.exp(-(X/1.95)**8) if up else .12); return (X,top+.05+.12*sin(a),20.15+.24*cos(a))
    surf(M,r,12,44,None,(.33,.9),closeu=True); surf(M,r,12,44,None,(.33,.9),closeu=True,flip=True)
def belt(n,hw,up,part='all'):   # orange strap over the bed at z 17.4, 0.95 wide; 'all' closed, 'half' = one side lying open, hanging over the edge
    M=g(n,'sh_cloth'); Q=g(n+'_b')
    def prof(t):  # over the bed, round the edge, down to the steel foot
        W=hw+.52; R=.36; hump=lambda X:3.10+(1.42*np.exp(-(X/1.95)**8) if up else .16); A=W-R; L=R*pi/2; H=.95; l=abs(t)*(A+L+H); sg=np.sign(t)
        if l<=A: return np.array([sg*l,hump(l)])
        y0=hump(A)
        if l<=A+L: q=(l-A)/R; return np.array([sg*(A+R*sin(q)),y0-R*(1-cos(q))])
        return np.array([sg*W,y0-R-(l-A-L)])
    ts=np.linspace(-1,1,65) if part=='all' else np.linspace(.12,1,34)
    P=np.array([prof(t) for t in ts]); w=.475
    if part=='half': # free end curls, buckle part at the end
        P=P.copy(); P[:,1]=np.maximum(P[:,1]*1.0,0); P[0:6,1]+=np.array([.34,.22,.13,.07,.03,.01])
    N=np.gradient(P,axis=0); N/=np.linalg.norm(N,axis=1,keepdims=True); N=np.stack([-N[:,1],N[:,0]],1)
    k=len(P)-1
    for s,fl in ((.055,True),(0,False)): surf(M,lambda u,v,s=s:(P[int(round(u*k))][0]+N[int(round(u*k))][0]*s,P[int(round(u*k))][1]+N[int(round(u*k))][1]*s,17.4+(v-.5)*2*w),k,2,None,(1.0,.17),flip=fl)
    for z in (-w,w): surf(M,lambda u,v,z=z:(P[int(round(u*k))][0]+N[int(round(u*k))][0]*.055*v,P[int(round(u*k))][1]+N[int(round(u*k))][1]*.055*v,17.4+z),k,1,None,(1.0,.02),flip=z>0)
    for z in (-w+.09,w-.09): tube(M,[(P[i][0]+N[i][0]*.07,P[i][1]+N[i][1]*.07,17.4+z) for i in range(0,k+1)],.018,5,None,(1,1))
    for sx in ((-1,1) if part=='all' else (1,)): b(Q,sx*(hw+.60),1.35,17.4,.14,1.0,1.3,'tin',.04); [L_(Q,[(0,0),(.1,0),(.1,.06),(0,.08)],8,T(sx*(hw+.67),1.35+a*.33,17.4+c*.45)@Rz(-90*sx),'grey') for a in (-1,1) for c in (-1,1)]
blanket('TK_own_blanketU',2.2,True); blanket('TK_own_blanketF',2.2,False); belt('TK_own_beltU',2.2,True); belt('TK_own_beltF',2.2,False); belt('TK_own_beltO',2.2,False,'half')
blanket('TG_own_blanketU',3.0,True); belt('TG_own_beltU',3.0,True)
write('TR','tbeds.json'); luau(['tbeds.json'],'/tmp/beds/props.txt')
