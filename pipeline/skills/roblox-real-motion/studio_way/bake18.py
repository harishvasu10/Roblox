"""one mesh per picture: washing line, flags, hair, skirt (v2 of the (*18*) sample). python bake18.py FILM_IN FILM_OUT OUTDIR HAIRDIR MESHES.LUAU SET_V1.npz
Writes OUTDIR/s18w_*.mesh (version 2.00) and FILM_OUT = film with "flip" per picture: [file, texture, frame(12), size, middle(3)]. Needs rig.py and wind.py next to it or on the path."""
import sys,json,re,os,struct,numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/../../imzuppo_style/skill']
from rig import *; import wind as W
V=np.dtype([('p','<f4',3),('n','<f4',3),('u','<f4',2),('t','i1',4),('c','u1',4)]); WD=dict(direction=(.55,0,-1.),seed=3); SP=10.5
def write(fn,P,N,U,F):
    c=(P.min(0)+P.max(0))/2; a=np.zeros(len(P),V); a['p']=P-c; a['n']=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); a['u']=U; a['t']=(0,0,-127,127); a['c']=255
    open(fn,'wb').write(b'version 2.00\n'+struct.pack('<HBBII',12,40,12,len(P),len(F))+a.tobytes()+np.asarray(F,'<u4').tobytes()); return [round(float(x),5) for x in c]
def load(p):
    b=open(p,'rb').read(); i=b.index(b'\n')+1
    if b[:12]==b'version 1.00': t=b[i:].decode().split('\n',1); q=np.array([float(x) for x in t[1].replace('[','').replace(']',',').strip().strip(',').split(',')]).reshape(-1,9)[:,:8].copy(); q[:,:3]*=.5; return q[:,:3],q[:,3:6],q[:,6:8],np.arange(len(q)).reshape(-1,3)
    h,vs,fs,nv,nf=struct.unpack_from('<HBBII',b,i); i+=h; q=np.frombuffer(b,np.uint8,nv*vs,i).reshape(nv,vs)[:,:32].copy().view('<f4').astype(float); f=np.frombuffer(b,np.uint8,nf*fs,i+nv*vs).reshape(nf,fs)[:,:12].copy().view('<u4').astype(int); return q[:,:3],q[:,3:6],q[:,6:8],f
# ---- texture sheet s18w_cloth.png: 4 x 2 tiles. 0..5 cloth colours, 6 rope, 7 wood
TILE=[(238,140,112),(250,222,130),(128,204,198),(250,247,238),(48,88,150),(226,96,88),(31,158,152),(214,170,110)]
def tuv(i,u,v): return np.stack([(i%4+.04+.92*np.clip(u,0,1))/4,(i//4+.04+.92*np.clip(v,0,1))/2],-1)
def sheet(out,tx):
    from PIL import Image; a=np.asarray(Image.open(tx).convert('RGB').resize((256,256)),float); a=a/a.mean(); im=np.zeros((512,1024,3)); [im.__setitem__((slice(i//4*256,i//4*256+256),slice(i%4*256,i%4*256+256)),(1+(a-1)*.6)*np.array(c)*.90) for i,c in enumerate(TILE)]; Image.fromarray(im.clip(0,255).astype('uint8')).save(out)
class Mesh:
    def __init__(s): s.p,s.n,s.u,s.f,s.k=[],[],[],[],0
    def add(s,p,n,u,f): s.p.append(p); s.n.append(n); s.u.append(u); s.f.append(np.asarray(f)+s.k); s.k+=len(p)
    def grid(s,P,N,tile,th=.05): # both sides of a cloth with a little thickness
        ny,nx=P.shape[:2]; i=np.arange(ny*nx).reshape(ny,nx); a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(); f=np.r_[np.c_[a,b,c],np.c_[b,d,c]]; v,u=np.meshgrid(np.linspace(0,1,ny),np.linspace(0,1,nx),indexing='ij'); uv=tuv(tile,u,v).reshape(-1,2); p,n=P.reshape(-1,3),N.reshape(-1,3)
        g=np.cross(p[f[0,1]]-p[f[0,0]],p[f[0,2]]-p[f[0,0]]); o=1 if g@n[f[0,0]]>0 else -1; s.add(p+n*o*th/2,n*o,uv,f); s.add(p-n*o*th/2,-n*o,uv,f[:,::-1])
        if th>.03: # edge band
            e=np.r_[i[0],i[1:,-1],i[-1,-2::-1],i[-2:0:-1,0]]; q=np.r_[e,e[:1]]; m=len(q); A,B=p[q]+n[q]*th/2,p[q]-n[q]*th/2; c=p.mean(0); nn=p[q]-c; nn-=(nn*n[q]).sum(1,keepdims=True)*n[q]; j=np.arange(m-1); ff=np.r_[np.c_[j,j+1,j+m],np.c_[j+1,j+m+1,j+m]]; P2=np.r_[A,B]; s.add(P2,np.r_[nn,nn],np.r_[uv[q],uv[q]],np.r_[ff,ff[:,::-1]])
    def tube(s,L,r,tile,k=6):
        L=np.array(L); d=np.gradient(L,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); a=np.cross(d,(0,1.,0)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(a,d); t=np.arange(k)*2*pi/k; n=a[:,None]*np.cos(t)[:,None]+b[:,None]*np.sin(t)[:,None]; p=L[:,None]+n*r; m=len(L); i=np.arange(m*k).reshape(m,k); j=np.roll(i,-1,1); f=np.r_[np.c_[i[:-1].ravel(),j[:-1].ravel(),i[1:].ravel()],np.c_[j[:-1].ravel(),j[1:].ravel(),i[1:].ravel()]]; q=p.reshape(-1,3); nn=n.reshape(-1,3); g=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); f=f if g@nn[f[0,0]]>0 else f[:,::-1]; s.add(q,nn,np.repeat(tuv(tile,np.array([.5]),np.array([.5])),len(q),0),f)
    def box(s,c,h,tile):
        for ax in range(3):
            for sg in(1,-1): n=np.zeros(3); n[ax]=sg; a=np.roll(np.eye(3)[ax],1); b=np.cross(n,a); c0=np.array(c)+n*h; q=np.array([c0+(x*a+y*b)*h for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]); s.add(q,np.repeat(n[None],4,0),np.repeat(tuv(tile,np.array([.5]),np.array([.5])),4,0),[(0,1,2),(0,2,3)])
    def save(s,fn): return write(fn,*[np.concatenate(x) for x in(s.p,s.n,s.u,s.f)])
def flagcloth(TL,TR,TIP,n,t0=0.,ny=6,nx=5,warm=3.): # many triangle flags at once: [pictures, flags, ny, nx, 3]. Top edge fixed on the cord
    v=np.linspace(0,1,ny); u=np.linspace(0,1,nx); K=len(TL); edge=TL[:,None]+(TR-TL)[:,None]*u[None,:,None]; X=edge[:,None]*(1-.97*v[None,:,None,None])+TIP[:,None,None]*(.97*v[None,:,None,None]); O=X.copy(); top=X[:,0].copy(); S=(slice(None),); a=slice(0,-1); b=slice(1,None); al=slice(None); sub=14; dt=1/30/sub
    ln=[((al,al,a),(al,al,b)),((al,a,al),(al,b,al)),((al,a,a),(al,b,b)),((al,a,b),(al,b,a))]; ln=[(A,B,np.linalg.norm(X[B]-X[A],axis=-1,keepdims=True)) for A,B in ln]; l2=[((al,slice(0,-2),al),(al,slice(2,None),al)),((al,al,slice(0,-2)),(al,al,slice(2,None)))]; l2=[(A,B,np.linalg.norm(X[B]-X[A],axis=-1,keepdims=True)) for A,B in l2]
    def nor(X): g=np.cross(np.gradient(X,axis=2),np.gradient(X,axis=1)); return g/np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-9)
    out,no=[],[]
    for f in range(-int(warm*30),n):
        if f>=0: out.append(X.copy()); no.append(nor(X))
        w=W.wind(t0+f/30,X,SP,**WD)
        for _ in range(sub):
            N=nor(X); rel=w-(X-O)/dt; ps=(rel*N).sum(-1,keepdims=True); acc=np.array((0,-W.G,0))+.62/.7*ps*np.abs(ps)*N+.25*(rel-ps*N)/.7; Y=X+(X-O)*.9985+np.clip(acc,-400,400)*dt*dt; O=X; X=Y; X[:,0]=top
            for _k in range(4):
                for A,B,l in ln+[q for q in l2 if _k==0]:
                    d=X[B]-X[A]; m=np.maximum(np.linalg.norm(d,axis=-1,keepdims=True),1e-9); c=d*(m-l)/m*(.5*.55 if l.shape==ln[0][2].shape or 1 else .1); D=np.zeros_like(X); D[A]+=c; D[B]-=c; X=X+D
                X[:,0]=top
    return np.array(out),np.array(no)
def flagmesh(M_,P,N,tile):
    for k in range(len(P)): M_.grid(P[k],N[k],tile[k],.02)
def main(film,out,OD,HD,ML,SV,tx):
    D=json.load(open(film)); FR=D['frames']; A=D['first']; os.makedirs(OD,exist_ok=True); ix=lambda f:f-A; [F.__setitem__('flip',[]) for F in FR]; I=[0,0,0,1,0,0,0,1,0,0,0,1]; sheet(OD+'/s18w_cloth.png',tx)
    st=[F['f'] for F in FR if F['place']=='street']; yd=[F['f'] for F in FR if F['place']=='yard']
    # washing line: the rope sags and swings, every towel is real cloth on pegs
    x0,x1,y0,zz=1583.,1601.5,7.62,8.; rope=lambda x:y0-.55*4*((x-x0)/(x1-x0))*(1-(x-x0)/(x1-x0)); T=[]; n=len(yd)
    sway=np.array([[W.wind(yd[0]/30+i/30-.12*j,np.array([x0+(x1-x0)/2,7.,zz]),SP,**WD) for j in range(6)] for i in range(n)]).mean(1); sway=np.c_[sway[:,0]*.010,np.abs(sway[:,2])*.006-.02,sway[:,2]*.030]
    for i,(c,w,h) in enumerate([(3,2.3,3.0),(6,2.0,2.2),(1,2.4,2.9),(5,1.9,2.3),(2,2.4,3.1),(3,2.0,2.4)]):
        xc=1584.6+i*2.9-(.25 if i==5 else 0); P,N=W.cloth((xc-w/2,rope(xc-w/2)-.05,zz),(xc+w/2,rope(xc+w/2)-.05,zz),h,(n-1)/30,t0=yd[0]/30,nx=13,ny=15,pins=[1,11],weight=1.,speed=SP,**WD); T.append((c,xc,w,P,N))
    bell=lambda x:4*((x-x0)/(x1-x0))*(1-(x-x0)/(x1-x0))
    for j,f in enumerate(yd):
        m=Mesh(); xs=np.linspace(x0,x1,40); m.tube([(x+sway[j,0]*bell(x),rope(x)+sway[j,1]*bell(x),zz+sway[j,2]*bell(x)) for x in xs],.04,3)
        for c,xc,w,P,N in T:
            o=sway[j]*bell(xc); m.grid(P[j]+o,N[j],c,.05)
            for col in(1,11): m.box(P[j][0,col]+sway[j]*bell(P[j][0,col,0])+[0,.04,0],np.array([.055,.17,.075]),7)
        fn=f's18w_wash_{f}'; FR[ix(f)]['flip'].append([fn,'s18w_cloth',I,1.,m.save(f'{OD}/{fn}.mesh')])
    # flags over the street: my two lines + every flag that was a fixed part of the town
    TL,TR,TP,ti=[],[],[],[]; col={str(c).replace(' ','')[1:-1]:i for i,c in enumerate(TILE)}; z=np.load(SV)
    for k in sorted(z.files):
        if k.endswith('|p') and '|cloth|' in k and k.startswith('town_'):
            p=z[k].reshape(-1,3,3)[::2]; TL+=list(p[:,0]); TR+=list(p[:,1]); TP+=list(p[:,2]); ti+=[col[k.split('|')[2]]]*len(p)
    for j,zf in enumerate((-66,-52)):
        for i in range(13): k=(i+1)/14; sl=atan2(-2.4*4*(1-2*k),28.8); c=np.array([-14.4+28.8*k,15.2-2.4*4*k*(1-k)-j*.4,zf+4*k]); d=np.array([cos(sl),sin(sl),4/28.8]); d/=np.linalg.norm(d); TL.append(c-d*.8); TR.append(c+d*.8); TP.append(c-[0,2.,0]); ti.append((i+j)%5)
    TL,TR,TP=map(np.array,(TL,TR,TP)); P,N=flagcloth(TL,TR,TP,len(st),t0=st[0]/30); print('flags',len(TL),'longest stretch',round(float(np.linalg.norm(P[:,:,-1].mean(2)-P[:,:,0].mean(2),axis=-1).max()),2))
    for j,f in enumerate(st): m=Mesh(); flagmesh(m,P[j],N[j],ti); fn=f's18w_flags_{f}'; FR[ix(f)]['flip'].append([fn,'s18w_cloth',I,1.,m.save(f'{OD}/{fn}.mesh')])
    # hair of everybody and mom's skirt: late, swings out, and the same wind
    src=open(ML,encoding='utf-8').read(); g=re.search(r'\bskirtM=\{p=\{([^}]*)\},n=\{([^}]*)\},u=\{([^}]*)\},f=\{([^}]*)\}',src); sk=[np.array([float(x) for x in q.split(',') if x]) for q in g.groups()]; sk=(sk[0].reshape(-1,3),sk[1].reshape(-1,3),sk[2].reshape(-1,2),sk[3].astype(int).reshape(-1,3)-1)
    L=lambda a:np.block([[np.array(a[3:]).reshape(3,3),np.array(a[:3])[:,None]],[np.zeros((1,3)),np.ones((1,1))]]); rep={}
    for who,(file,at,k,ln,most,hz) in dict(boy=('hair1_hero.mesh',(-.06,1.05,0),1.03,.95,30,2.2),brock=('hh_d_curls.mesh',(.0023,.92,.0673),1,.75,24,2.6),mom=('hair_mom.mesh',(0,.85,0),1.03,1.1,20,2.0),skirt=(None,(0,0,0),1,1.45,13,1.9)).items():
        body='mom' if who=='skirt' else who; fs=[F['f'] for F in FR if body in F['act']]; run=[]
        for f in fs: a=FR[ix(f)]['act'][body]; m=L(a['at']); z_=a['z']; run.append(m@M(0,.58*z_,0) if who=='skirt' else parts(m,a['q'],z_)['head'])
        run=np.array(run); z_=FR[ix(fs[0])]['act'][body]['z']
        if who=='skirt': p,n_,u,t=sk; top=p[:,1].max(); low=p[:,1].min(); w=np.clip((top-p[:,1])/(top-low),0,1)**1.3; ph=np.arange(8)*pi/4; R=np.c_[np.sin(ph)*.7,np.full(8,top),np.cos(ph)*.45]; H_=np.tile((0,-1.,0),(8,1)); ln=top-low
        else:
            p,n_,u,t=load(HD+'/'+file); p=p*k*1.04+np.array(at); ph=np.arange(8)*pi/4; hi,lo=p[:,1].max(),p[:,1].min(); R=np.c_[np.sin(ph)*.35,np.full(8,hi-.25),np.cos(ph)*.35]; H_=np.c_[np.sin(ph)*.45,np.full(8,-1.),np.cos(ph)*.45]; d=np.linalg.norm(p-[at[0],hi-.25,0],axis=1); w=np.clip((d-.30)/(d.max()-.30),0,1)**1.15
            if who=='brock': w=np.clip((np.linalg.norm((p-[0,.8,0])*[1,1,1],axis=1)-.60)/.45,0,1)
        tn=W.hair(run[:,:3,3],run[:,:3,:3],R*z_,H_,length=ln*z_,hz=hz,damp=.20,most=most,inward=4,speed=SP,blow=1.1,gain=2.0 if who!='brock' else 2.6,t0=fs[0]/30,**WD)
        az=np.arctan2(p[:,0],p[:,2]); b=np.maximum(np.cos(az[:,None]-ph[None]),0)**3; rad0=np.hypot(p[:,0],p[:,2]); b+=.25*np.exp(-(rad0/.25)**2)[:,None]; b/=b.sum(1,keepdims=True); big=0
        for j,f in enumerate(fs):
            dp=np.zeros_like(p)
            for g_ in range(8):
                a=tn[j,g_]; m=np.linalg.norm(a)
                if m<1e-6: continue
                e=a/m; q=p-R[g_]; dp+=(b[:,g_]*1)[:,None]*(q*(cos(m)-1)+np.cross(e,q)*sin(m)+np.outer(q@e,e)*(1-cos(m)))
            q=p+dp*w[:,None]; r_=np.hypot(q[:,0],q[:,2]); inn=r_<rad0-.02; s=np.where(inn,(rad0-.02)/np.maximum(r_,1e-6),1); low_=q[:,1]<1.45 if who!='skirt' else q[:,1]<9; s=np.where(low_,s,1); q[:,0]*=s; q[:,2]*=s; big=max(big,np.linalg.norm(q-p,axis=1).max())
            fn=f's18w_{who}_{f}'; c=write(f'{OD}/{fn}.mesh',q,n_,u,t); m=run[j]; FR[ix(f)]['flip'].append([fn,'mom_skirt' if who=='skirt' else who+'_hair',[round(float(v),4) for v in(*m[:3,3],*m[:3,:3].ravel())],z_,c])
        rep[who]=(len(fs),round(float(big),2),round(float(np.degrees(np.linalg.norm(tn,axis=2)).mean()),1))
    print(rep); json.dump(D,open(out,'w'),separators=(',',':'))
if __name__=='__main__': main(*sys.argv[1:8])
