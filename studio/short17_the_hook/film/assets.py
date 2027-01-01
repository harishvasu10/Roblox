# python3 assets.py OUT.npz : town (studs), big sails, giant parts, props -> name|mat|r,g,b|em|pnut
import sys,os,numpy as np; H=5.6; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/../town']; os.environ.setdefault('PAL','5')
import ship as S; from PIL import Image
import decor
OUT=sys.argv[1]; TX=sys.argv[2]; o={}; cnt={}; KN={}
def put(name,mat,col,em,p,n,u,t):
    b0=f'{name}|{mat}|{col[0]},{col[1]},{col[2]}|{em}'
    def emit(p,n,u,t):
        k0=KN.get(b0,0); KN[b0]=k0
        key=f'{name}|{mat}|{col[0]},{col[1]},{col[2]}|{em}|{k0}'; KN[b0]+=1
        for q,v in zip('pnut',(p,n,u,t)): o[key+'|'+q]=np.asarray(v,'f4' if q!='t' else 'i4')
        cnt[name]=cnt.get(name,0)+len(t)
    def split(t):   # below 19000 triangles
        if len(t)<=19000: q,i=np.unique(t,return_inverse=True); emit(p[q],n[q],u[q],i.reshape(-1,3)); return
        c=p[t].mean(1); a=np.argmax(c.max(0)-c.min(0)); m=np.median(c[:,a]); split(t[c[:,a]<=m]); split(t[c[:,a]>m])
    split(np.asarray(t))
def groups(g,name,f):
    for (mat,em),k in g.items():
        p,n,u,c,t=[np.concatenate(k[i]) for i in range(5)]; ci=(c*255).round().astype(int); key=ci[:,0]*65536+ci[:,1]*256+ci[:,2]; tk=key[t[:,0]]
        for q in np.unique(tk): put(name,mat,(int(q)//65536,int(q)//256%256,int(q)%256),em,f(p),n,u,t[tk==q])
G=dict(S.P); 
for part,g in G.items():
    if part=='bigsail':
        # ropes of the sail stay with the town
        gs={k:v for k,v in g.items() if k[0]=='sail'}; gr={k:v for k,v in g.items() if k[0]!='sail'}
        f=lambda p:(p-np.array([0,30.4,41.95]))*H; groups(gs,'bigsail',f); groups({('sail_sewn',0):v for v in gs.values()},'bigsail2',f); groups(gr,'sailropes',lambda p:p*H)
    elif part=='sail2': groups(g,'sail2',lambda p:(p-np.array([0,18.4,68.7]))*H)
    else: groups(g,'town_'+part,lambda p:p*H)
import props
M_=props.make(); import props2; props2.make(); M_={k:v for k,v in S.P.items()}
for n,g in M_.items(): groups(g,n,lambda p:p)
# ---- giant
W=HERE+'/../wrathmoor/'; sys.path.insert(0,W+'v3'); import giantface as GF
def ramp(x,K): x=np.clip(x,0,1); k=np.array([a for a,_ in K]); c=np.array([b for _,b in K],float); return np.stack([np.interp(x,k,c[:,i]) for i in range(3)],-1)
for nm,BODY,GL in(('gpal',[(0,(24,13,36)),(.3,(58,38,78)),(.7,(94,68,116)),(1,(128,100,150))],[(0,(150,16,110)),(.45,(236,36,140)),(.66,(255,84,120)),(.85,(255,150,100)),(1,(255,205,140))]),('gpalk',[(0,(150,140,176)),(.3,(196,188,214)),(.7,(236,232,244)),(1,(252,250,255))],[(0,(236,170,70)),(.5,(255,204,104)),(1,(255,236,180))])):
    q=np.linspace(0,1,128); X,Y=np.meshgrid(q,q); a=np.clip((Y-.1)/.7,0,1)[...,None]; im=np.zeros((256,256,3)); im[:128,:128]=ramp(X,BODY)*(1-a)+ramp(Y,GL)*a; im[:128,128:]=ramp(X,GL); im[128:,:128]=ramp(X,[(0,(58,4,30)),(.6,(120,12,56)),(1,(232,60,110))])*Y[...,None]; im[128:,128:]=ramp(X,BODY)*.8+np.array([110,108,112])*.2 if nm=='gpalk' else ramp(X,[(0,(40,40,46)),(.5,(92,92,98)),(1,(134,134,140))]); Image.fromarray(im.clip(0,255).astype('u1')).save(f'{TX}/{nm}.png')
uvq=lambda x,y,q:np.stack([(np.clip(x,0,1)*.96+.02)/2+(q%2)*.5,1-((np.clip(y,0,1)*.96+.02)/2+(q//2)*.5)],1)
J=dict(SH=(-1.95,.80,-.75),EL=(-3.05,-.55,-.15),WR=(-3.0,-1.55,.75))
FIN=[((-3.52,-1.72,.98),(-3.98,-1.72,1.28),(-4.18,-2.02,1.52),(-4.22,-2.24,1.62)),((-3.38,-1.72,1.35),(-3.62,-1.62,1.86),(-3.70,-1.98,2.18),(-3.72,-2.24,2.28)),((-3.0,-1.70,1.45),(-3.02,-1.55,2.02),(-3.02,-1.95,2.38),(-3.02,-2.24,2.48)),((-2.62,-1.72,1.35),(-2.38,-1.62,1.86),(-2.28,-1.98,2.18),(-2.26,-2.24,2.28)),((-2.48,-1.76,1.0),(-2.02,-1.74,1.28),(-1.82,-2.02,1.52),(-1.78,-2.24,1.62))]
def cutspot(p,n,u,ex,t,f):  # cut the triangles exactly on f=0, so the edge of the grey spot is a clean line
    P=[p];N=[n];U=[u];X=[ex];c=len(p);mid={};nw=[];o=[];i_=[]
    def m(a,b):
        nonlocal c
        k=(min(a,b),max(a,b))
        if k not in mid:
            q=f[k[0]]/(f[k[0]]-f[k[1]]); L=lambda A:(A[k[0]]*(1-q)+A[k[1]]*q)[None]; v=L(n); P.append(L(p));N.append(v/np.linalg.norm(v));U.append(L(u));X.append(L(ex)); mid[k]=c;c+=1
        return mid[k]
    g=f[t]<0; k=g.sum(1); o+=t[k==0].tolist(); i_+=t[k==3].tolist()
    for tr,gi in zip(t[(k==1)|(k==2)],g[(k==1)|(k==2)]):
        lone=gi if gi.sum()==1 else ~gi; j=int(np.argmax(lone)); a,b,d=int(tr[j]),int(tr[(j+1)%3]),int(tr[(j+2)%3]); ab,ad=m(a,b),m(a,d); (i_ if gi[j] else o).append([a,ab,ad]); (o if gi[j] else i_).extend([[ab,b,d],[ab,d,ad]])
    return tuple(np.concatenate(A) for A in(P,N,U,X))+(np.array(o),np.array(i_))
def giant(k):
    z=np.load(W+'mesh3/'+k+'.npz'); hd=k[:4] in('head','kind'); c0=np.zeros(3)
    if k in('uarm',): c0=np.array(J['SH'])
    elif k=='farm': c0=np.array(J['EL'])
    elif k=='palm': c0=np.array(J['WR'])
    elif k[0]=='f': c0=np.array(FIN[int(k[1])][int(k[2])])
    p,n,t=z['p'],z['n'],z['t']; u=uvq(z['h'],z['c'],0); hot=z['c'][t].mean(1)>.42
    if hd: ip,i_n,it=z['ip'],z['i_n'],z['it']; g=uvq(.25+.35*z['ih']+.5*z['iv'],np.full(len(ip),.5),1); w=np.clip((.70-ip[:,2])*3,0,1)*(np.abs(ip[:,0])<.72)*(i_n[:,2]>-.2)>.5; sh=.35+.65*np.clip((ip[:,2]+.2)*1.6,0,1); g[w]=uvq(z['iv'],sh,2)[w]
    if k=='torso': # dull grey spot in his back, round the anchor
        A=np.array([.4,.55,-3.65]); d=np.linalg.norm(p-A,axis=1); wob=.70+.035*np.sin(9*p[:,0]+7*p[:,1])+.025*np.sin(17*p[:,1]-13*p[:,0]); p,n,u,ex,t0,ts=cutspot(p,n,u,np.stack([z['h'],z['c']],1),t,d-wob); u2=uvq(ex[:,0],np.full(len(p),.5),3); ho=ex[:,1][t0].mean(1)>.42; put('g_torso','gpal',(255,255,255),0,p,n,u,t0[~ho]); put('g_torso','gpal',(255,255,255),1,p,n,u,t0[ho]); put('g_spot','gpal',(255,255,255),0,p,n,u2,ts); put('g_spotok','gpal',(255,255,255),0,p,n,u,ts); return
    for sd,sx in((('',1),) if hd or k=='leg' else (('L',-1),('R',1))):   # L = side of -x in the mesh = his RIGHT hand when he looks at us (+z)
        m=np.array([1 if hd or k=='leg' or sx==-1 else -1,1,1.]); T=t if m[0]>0 else t[:,::-1]
        put('g_'+k+sd,'gpal',(255,255,255),0,(p-c0)*m,n*m,u,T[~hot])
        if hot.any(): put('g_'+k+sd,'gpal',(255,255,255),1,(p-c0)*m,n*m,u,T[hot])
        if hd: put('g_'+k,'gpal',(255,255,255),1,ip,i_n,g,it)
import glob
for f in sorted(glob.glob(W+'mesh3/*.npz')): giant(os.path.basename(f)[:-4])
def bins(name,mat,em,K,q,nb=5):   # colour steps from w (eyes: amber edge to white hot, teeth: orange root to pale tip)
    w=np.clip(q[4],0,1)[q[3]].mean(1); b=np.minimum((w*nb).astype(int),nb-1)
    for i in range(nb):
        if (b==i).any(): put(name,mat,tuple(int(round(x)) for x in ramp(np.array([(i+.5)/nb]),K)[0]),em,q[1],q[2],q[1][:,:2],q[3][b==i])
TK=[(0,(214,104,48)),(.35,(240,158,84)),(1,(255,226,170))]; EK=[(0,(255,150,60)),(.6,(255,226,150)),(1,(255,250,225))]
for i in range(6):
    for q in GF.parts(i/5,0):
        if q[0] in('tu','tl'): bins('g_teeth%d'%i,'paint',0,TK,q)
for q in GF.parts(0,0): bins('g_eyes','plain',1,EK,q) if q[0]=='eye' else None
for q in GF.parts(0,1):
    if q[0]=='eye': bins('g_eyesk','plain',1,EK,q)
    if q[0]=='pupil': put('g_eyesk','plain',(52,34,70),1,q[1],q[2],q[1][:,:2],q[3])
# shut eyes (he screams because it hurts): the same glowing eyes, squeezed to a thin line, a little bent; no tears
_all=np.concatenate([o[k] for k in o if k.startswith('g_eyes|') and k.endswith('|p')]); _a,_b=np.polyfit(abs(_all[:,0]),_all[:,1],1); _c=abs(_all[:,0]).mean()
for k in [k[:-2] for k in o if k.startswith('g_eyes|') and k.endswith('|p')]:
    p=o[k+'|p'].copy(); d=abs(p[:,0])-_c; l=_a*abs(p[:,0])+_b; p[:,1]=l+(p[:,1]-l)*.42-1.1*(d**2)+.03
    k2=k.replace('g_eyes|','g_lids|'); o[k2+'|p']=p
    for q in 'nut': o[k2+'|'+q]=o[k+'|'+q]
np.savez(OUT,**o); print(len(o)//4,'pieces',sum(cnt.values()),'triangles',len(cnt),'names'); print({k:v for k,v in cnt.items() if v>9000})
