# python3 glide.py : same place = one gliding camera. Reads /tmp/bk/all_raw5.txt (film data), writes /tmp/f17/all.txt with glides + list of changed clips.
# Glide sits in the first N pictures of shot Y: camera arcs from the last view of the shot before round the people; people/things there go on from their last pose, leave only out of view.
import json,sys,numpy as np
G={4:{},5:{},9:{},10:{},12:{},13:{},15:{},18:{},19:{},21:{},22:{},23:{},26:{},27:{},28:{},29:{},30:{},35:{},36:{},40:{},42:{},46:{},47:{},49:{},50:{},51:{},53:{},54:{},57:{},64:{},65:{},67:{},70:{},71:{},72:{},73:{},74:{},82:{},83:{},84:{},85:{}}
# options per shot: N pictures, dir +1/-1 (which way round), up (extra height in the middle), hold (ids that may never be kept from the shot before)
try: exec(open('/mnt/project-files/short20/film/glide_opts.py').read())
except FileNotFoundError: pass
C=json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json'))
cl=lambda f:next(c['n'] for c in C if c['startFrame']<=f<c['endFrame'])
raw=[json.loads(l) for l in open('/tmp/bk/all_raw5.txt')]; A={int(q['f']):q for q in raw}; F=sorted(A); st={};en={}
for f in F: s=int(A[f]['shot']); st.setdefault(s,f); en[s]=f
PV={}
for Y,f in {1026:1500,1055:2950,1075:4119}.items(): # cuts inside one shot
    b=Y-1000; en[Y]=en[b]; st[Y]=f; en[b]=f-1; PV[Y]=b; PV[b+1]=Y; G.setdefault(Y,{})
pv=lambda Y: PV.get(Y,Y-1)
cp=lambda q:json.loads(json.dumps(q)); V=np.array
def fr(c): c=V(c,float); return c[:3],c[3:].reshape(3,3)
def pk(p,M): return [round(float(x),3) for x in p]+[round(float(x),4) for x in M.reshape(9)]
def quat(M):
    t=np.trace(M)
    if t>0: s=np.sqrt(t+1)*2; q=[s/4,(M[2,1]-M[1,2])/s,(M[0,2]-M[2,0])/s,(M[1,0]-M[0,1])/s]
    else:
        i=int(np.argmax(np.diag(M))); j,k=(i+1)%3,(i+2)%3; s=np.sqrt(max(1e-9,1+M[i,i]-M[j,j]-M[k,k]))*2; q=[0]*4; q[0]=(M[k,j]-M[j,k])/s; q[i+1]=s/4; q[j+1]=(M[j,i]+M[i,j])/s; q[k+1]=(M[k,i]+M[i,k])/s
    return V(q)/np.linalg.norm(q)
def mat(q): w,x,y,z=q; return V([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def slerp(A_,B_,s):
    a,b=quat(A_),quat(B_); d=a@b
    if d<0: b,d=-b,-d
    if d>.9995: q=a+(b-a)*s; return mat(q/np.linalg.norm(q))
    t=np.arccos(d); return mat((np.sin((1-s)*t)*a+np.sin(s*t)*b)/np.sin(t))
def mixf(a,b,s):
    p,M=fr(a);q,W=fr(b); return pk(p+(q-p)*s,slerp(M,W,s))
def mixp(a,b,s): return [round(float(x),3) for x in V(a)+(V(b,float)-V(a))*s]
def mixact(a,b,s):
    o=cp(b)
    for k in b['F']:
        if k in a['F']: o['F'][k]=mixf(a['F'][k],b['F'][k],s)
    if 'Torso' not in a['F'] or 'Torso' not in b['F']:
        for h in 'RL':
            for i in range(5): o[h][i]=mixp(a[h][i],b[h][i],s)
        return o
    (ca_,Ma_),(cb_,Mb_),(c_,M_)=fr(a['F']['Torso']),fr(b['F']['Torso']),fr(o['F']['Torso'])
    for h in 'RL': # arms go along with the turning body
        for i in range(5):
            u,w=V(a[h][i],float),V(b[h][i],float); lu,lw=(Ma_.T@(u-ca_),Mb_.T@(w-cb_)) if i<3 else (Ma_.T@u,Mb_.T@w); l=M_@(lu+(lw-lu)*s)+(c_ if i<3 else 0)
            o[h][i]=[round(float(x),4) for x in l]
    return o
def rs(P,n): P=V(P,float); t=np.linspace(0,1,len(P)); return np.stack([np.interp(np.linspace(0,1,n),t,P[:,i]) for i in range(3)],1)
def look(d): # rotation that looks along d (camera -Z)
    z=-d/np.linalg.norm(d); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); return np.stack([x,np.cross(z,x),z],1)
def cam(ca,cb,s,o,vel,k):
    pa,Ma=fr(ca['cf']);pb,Mb=fr(cb['cf']); 
    def piv(c,p,M):
        P=V(c['P'],float); d=(P-p)@-M[:,2]; d=np.clip(d if d>2 else 14,6,90); return p-M[:,2]*d
    A0=piv(ca,pa,Ma);B0=piv(cb,pb,Mb); da=pa-A0;db=pb-B0; ra,rb=np.linalg.norm(da),np.linalg.norm(db)
    aa,ab=np.arctan2(da[0],da[2]),np.arctan2(db[0],db[2]); ea,eb=np.arcsin(da[1]/ra),np.arcsin(db[1]/rb); t=(ab-aa+np.pi)%(2*np.pi)-np.pi
    if o.get('dir') and np.sign(t)!=o['dir']: t+=2*np.pi*o['dir']
    a=aa+t*s; e=ea+(eb-ea)*s+np.radians(o.get('up',0))*np.sin(np.pi*s); r=np.exp(np.log(ra)*(1-s)+np.log(rb)*s)*(1+o.get('far',0)*np.sin(np.pi*s)); pv=A0+(B0-A0)*s
    off=V([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)])*r; p=pv+off+vel*(1-s)*4*(1-np.exp(-k/4)); La,Lb,L=look(-da),look(-db),look(-off)
    M=L@slerp(La.T@Ma,Lb.T@Mb,s); c=cp(cb); c['cf']=pk(p,M); c['C']=c['cf'][:3]; c['P']=mixp(ca['P'],cb['P'],s); c['fov']=round(ca['fov']+(cb['fov']-ca['fov'])*s,3); return c,abs(np.degrees(t))
def seen(c,p,m=2.5):
    q,M=fr(c['cf']); l=(V(p,float)-q)@M; z=-l[2]; t=np.tan(np.radians(c['fov']/2))
    return z>-m and abs(l[0])<max(z,0)*t*.5625+m*1.2 and abs(l[1])<max(z,0)*t+m*1.2
gp=lambda k:k.startswith('g_')
def pts(kind,v): return [v['F']['Torso'][:3]] if kind=='act' else [v[1][:3]] if kind=='mesh' else v[0][::max(1,len(v[0])//8)]+[v[0][-1]]
def mg(kind,k): return 30 if gp(k) else 3.2 if kind=='act' else 6 if kind=='mesh' and k in('bn','wall','br','ld1') else 1.5
def vis(c,kind,k,v): return any(seen(c,p,mg(kind,k)) for p in pts(kind,v))
def low(r): return min((fr(r['F'][z])[0]+fr(r['F'][z])[1]@(V([x,-1,y*.5])*(r.get('z') or 1)*V([.5,1,1])))[1] for z in('RL','LL') if z in r['F'] for x in(-1,1) for y in(-1,1))
def tr(kind,w,q):
    if kind=='act':
        for z in w['F'].values(): z[:3]=mixp(z[:3],V(z[:3])+q,1)
        for h in 'RL':
            for j in range(3): w[h][j]=mixp(w[h][j],V(w[h][j])+q,1)
    elif kind=='mesh': w[1][:3]=mixp(w[1][:3],V(w[1][:3])+q,1)
    else: w[0]=[mixp(p,V(p)+q,1) for p in w[0]]
def armout(r): # arms that go through the own body while the pose changes are pushed out
    c,M=fr(r['F']['Torso']); z=r.get('z') or 1; hx,hy,hz=z*1.,z*1.,z*.5; hc,hM=fr(r['F']['Head']) if 'Head' in r['F'] else (c+99,M)
    def push(p,sg):
        l=M.T@(p-c); m=.42*z; d=p*0
        if abs(l[1])<hy+.1 and abs(l[0])<hx+m and abs(l[2])<hz+m:
            o=l.copy(); a=hz+m-abs(l[2]); b=hx+m-abs(l[0])
            if a<=b or l[0]*sg<0: o[2]=-(hz+m) if l[2]<.2 else hz+m
            else: o[0]=np.sign(l[0])*(hx+m)
            d=M@(o-l)
        l=p+d-hc; m=1.02*z; n=np.linalg.norm(l)
        if n<m: l2=l+hM[:,2]*-.3*z; d=d+l2/max(np.linalg.norm(l2),.01)*m-l
        return d
    for h,sg in(('R',1),('L',-1)):
        P=[V(r[h][j],float) for j in range(3)]
        for it in range(3):
            P[1]=P[1]+push(P[1],sg); P[2]=P[2]+push(P[2],sg)
            for t in(.33,.67): d=push(P[1]*(1-t)+P[2]*t,sg); P[1]=P[1]+d*(1-t)*1.3; P[2]=P[2]+d*t*1.3
        for j in(1,2): r[h][j]=mixp(P[j],P[j],1)
def ao(z,s,a=None,b=None):
    ao0(z,s)
    for h in 'RL': # arms keep their length
        q=z.get('z') or 1; P=[V(z[h][j],float) for j in range(3)]; n=lambda r,i:np.linalg.norm(V(r[h][i+1],float)-V(r[h][i],float))/(r.get('z') or 1)
        l=[(n(a,i)*(1-s)+n(b,i)*s)*q if a else .8*q for i in(0,1)]; f=-fr(z['F']['Torso'])[1][:,2]*.25-V([0,.2,0])
        for i in(0,1):
            d=P[i+1]-P[i]; m=np.linalg.norm(d); d=d+f*max(0,1-m/l[i])*l[i]; P[i+1]=P[i]+d/max(np.linalg.norm(d),1e-6)*l[i]
            if i==0: P[2]=P[2]
        for j in(1,2): z[h][j]=mixp(P[j],P[j],1)
def ao0(z,s):
    z0=cp(z); armout(z); wt=min(1,4*s*(1-s)*1.4)
    for h in 'RL':
        for j in(1,2): z[h][j]=mixp(z0[h][j],z[h][j],wt)
OUT={}; CAR=set(); ss=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1)); ch=set(); log=[]
r_=.22; _u=np.linspace(0,1,2001); _w=np.where(_u<r_,.5-.5*np.cos(np.pi*_u/r_),np.where(_u>1-r_,.5-.5*np.cos(np.pi*(1-_u)/r_),1.)); _s=np.cumsum(_w); _s=(_s-_s[0])/(_s[-1]-_s[0]); sz=lambda x:float(np.interp(x,_u,_s)) # even turn: no fast middle
def move(q,v,keep=()):
    for a in q['act'].values():
        for z in a['F'].values(): z[:3]=mixp(z[:3],V(z[:3])+v,1)
        for h in 'RL':
            for j in range(3): a[h][j]=mixp(a[h][j],V(a[h][j])+v,1)
    for k,m in (q['mesh'] or {}).items():
        if m[0] not in('bigsail','bigsail2','sail2') and not gp(k): m[1][:3]=mixp(m[1][:3],V(m[1][:3])+v,1)
    for r in (q['rope'] or {}).values(): r[0]=[mixp(p,V(p)+v,1) for p in r[0]]
    for k in('C','P'): q['cam'][k]=mixp(q['cam'][k],V(q['cam'][k])+v,1)
    q['cam']['cf'][:3]=mixp(q['cam']['cf'][:3],V(q['cam']['cf'][:3])+v,1)
for Y,o in sorted(G.items(),key=lambda t:st[t[0]]): # crowd of shot Y already stands there in the shot before
    if o.get('replace'):
        cr={k:v for k,v in A[st[Y]]['act'].items() if k[0]=='M' and k!='Mayor'}
        for f in F:
            if st[pv(Y)]<=f<=en[pv(Y)]:
                for k in [k for k in A[f]['act'] if k[0]=='M' and k!='Mayor']: A[f]['act'].pop(k)
                A[f]['act'].update(cp(cr))
DK={} # sitting people that hung in the air: down to the deck
for f in F:
    for a_,b_,ks in((220,313,['O1','O2','O3','O4']),(470,536,['K%d'%i for i in range(1,7)])):
        if a_<=f<=b_:
            for k in ks:
                if k in A[f]['act']:
                    w=A[f]['act'][k]; DK.setdefault((a_,k),low(w)-{'O1':.52,'O2':.48,'O3':.51,'O4':.54}.get(k,.48)); d=DK[(a_,k)]+.02-low(w)
                    if -.75<d<-.05: tr('act',w,V([0,d,0]))
                    ch.add(cl(f))
for f in range(2526,2556): # clip 70: the camera keeps Dad and the breaking ladder in the picture (was empty rock at the end)
    u=min(1,(f-2526)/17); u=u*u*(3-2*u); p_=V([15.,15.,-38.5])*(1-u)+V([31.,21.,-17.])*u; P_=V([11.4,11.,-62.])*(1-u)+V([13.5,8.6,-52.])*u; c_=A[f]['cam']; c_['cf']=pk(p_,look(P_-p_)); c_['C']=c_['cf'][:3]; c_['P']=[round(float(x),3) for x in P_]; c_['fov']=46; ch.add(70)
    for k in list(A[f]['act']):
        if k!='Dad': A[f]['act'].pop(k)
for f in range(594,703): # the rolling hat passes behind the boy, not over his legs
    if 'ha' in (A[f]['mesh'] or {}): A[f]['mesh']['ha'][1][2]=round(A[f]['mesh']['ha'][1][2]+11,3); ch.add(cl(f))
#SHIFT
for Y,o in sorted(G.items(),key=lambda t:st[t[0]]): # whole shot moved, so that it joins the shot before
    w=o.get('shift')
    for k,(who,part) in o.get('precarry',{}).items(): # a thing of this shot is already in the hand / on the body in the shot before
        b0=A[st[Y]]; fp=lambda W,part=part:(V(W[part][2]) if part in 'RL' else fr(W['F'][part])[0], fr(W['F']['Torso' if part in 'RL' else part])[1])
        for kind in('mesh','rope'):
            if k not in (b0[kind] or {}): continue
            p0,M0=fp(b0['act'][who],'R' if part=='L' else part)
            for f in F:
                if not st[pv(Y)]<=f<=en[pv(Y)] or who not in A[f]['act']: continue
                p1,M1=fp(A[f]['act'][who]); R_=(lambda t:V([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]]))(np.radians(o.get('tilt',0) if part!='Torso' else 0))@M1@M0.T; z=cp(b0[kind][k]); ch.add(cl(f)); A[f][kind]=A[f][kind] or {}
                if kind=='mesh': q,M=fr(z[1]); z[1]=pk(R_@(q-p0)+p1,R_@M)
                else: z[0]=[[round(float(x),3) for x in R_@(V(q)-p0)+p1] for q in z[0]]
                A[f][kind][k]=z
    if isinstance(w,str): w=V(A[en[pv(Y)]]['act'][w]['F']['Torso'][:3])-V(A[st[Y]]['act'][w]['F']['Torso'][:3]); w[1]=0; print('shift',Y,w)
    if w is not None:
        for f in F:
            if st[Y]<=f<=en[Y] and o.get('only') in (None,cl(f)): move(A[f],V(w,float))
for Y,o in sorted(G.items(),key=lambda t:st[t[0]]):
    f0,e=st[Y],en[pv(Y)]; n=next(c['endFrame'] for c in C if c['startFrame']<=f0<c['endFrame'])-f0; a=cp(OUT.get(e,A[e])); v=(fr(a['cam']['cf'])[0]-fr(OUT.get(e-1,A[e-1])['cam']['cf'])[0])
    t=cam(a['cam'],A[f0]['cam'],0,o,v*0,0)[1]; dc=np.linalg.norm(fr(a['cam']['cf'])[0]-fr(A[f0]['cam']['cf'])[0])
    N=o.get('N') or int(min(np.clip(max(16,t/4.2,dc/2.6),16,36),n-3)); X=[f for f in F if f0<=f<=en[Y]]; B={f:cp(A[f]) for f in X}
    for i,f in enumerate(X[:N]): B[f]['cam'],_=cam(a['cam'],A[f]['cam'],(sz if o.get('ez') else ss)((i+1)/(N+1)),o,v,i+1)
    if o.get('rise'): # giant comes up from below during the glide
        for i,f in enumerate(X[:N]):
            for k,m in B[f]['mesh'].items():
                if gp(k): m[1][1]=round(m[1][1]-o['rise']*(1-ss((i+1)/(N+1))),3)
    fl=[]
    for kind in('act','mesh','rope'):
        ax,bx=a[kind] or {},A[f0][kind] or {}
        for k in sorted(ax,key=lambda k:min([np.linalg.norm(V(pts(kind,ax[k])[0])-V(pts(kind,z)[0])) for z in bx.values()]+[999])): # the same thing under another name: carry it on
            if kind=='mesh' and k not in bx and not gp(k):
                ds=lambda j:np.linalg.norm(V(pts('mesh',bx[j])[0])-V(pts('mesh',ax[k])[0]))
                w=sorted([j for j in bx if j not in ax and bx[j][0]==ax[k][0] and ds(j)<4],key=ds)
                if w: ax[w[0]]=ax.pop(k)
        for k in sorted(set(ax)|set(bx)):
            if k in o.get('enter',{}) and k in bx:
                off,n1=o['enter'][k]
                for i,f in enumerate(X[:n1]): tr(kind,B[f][kind][k],V(off,float)*(1-ss((i+1)/n1)))
                fl.append(f'enters {k}'); continue
            if k in o.get('skip',[]) or k in o.get('carry',{}) and k not in A[f0][kind]: continue
            if k in ax and k in bx:
                pa,pb=pts(kind,ax[k]),pts(kind,bx[k]); d=max(np.linalg.norm(V(p)-V(q)) for p,q in zip(pa,pb)); same=kind=='act' or ax[k][-3 if kind=='rope' else 0 ]==bx[k][-3 if kind=='rope' else 0] or (kind=='rope' and len(ax[k][0])==len(bx[k][0]))
                if k not in o.get('to',{}) and d<=o.get('walk',7) or kind=='rope' or kind!='act' and d<14 and k not in o.get('keep',[]) or gp(k) and d<40 or k=='bs':
                    L=min(N,o.get('pose',14))
                    for i,f in enumerate(X[:L]):
                        s=ss((i+1)/(L+1)); 
                        if k not in B[f][kind]: continue
                        if kind=='act':
                            b_=cp(B[f][kind][k]); z=mixact(ax[k],B[f][kind][k],s); dy=low(ax[k])*(1-s)+low(B[f][kind][k])*s-low(z)
                            if abs(dy)>.03: tr('act',z,V([0,dy,0]))
                            ao(z,s,ax[k],b_)
                            g=o.get('bulge',{}).get(k)
                            if g:
                                q=fr(B[f]['cam']['cf'])[0]-V(z['F']['Torso'][:3]); q[1]=0; q=q/np.linalg.norm(q)*g*np.sin(np.pi*s)
                                for y in z['F'].values(): y[:3]=mixp(y[:3],V(y[:3])+q,1)
                                for h in 'RL':
                                    for j in range(3): z[h][j]=mixp(z[h][j],V(z[h][j])+q,1)
                            B[f][kind][k]=z
                        elif kind=='mesh' and ax[k][0]==bx[k][0]: B[f][kind][k][1]=mixf(ax[k][1],B[f][kind][k][1],s)
                        elif kind=='rope': B[f][kind][k][0]=[mixp(p,q,s) for p,q in zip(rs(ax[k][0],len(B[f][kind][k][0])),B[f][kind][k][0])]
                    continue
                if kind=='act' and k[0] in 'MK' and k!='Mayor' and o.get('free')=='swap':
                    sn=lambda c,w:seen(c,w['F']['Head'][:3],.7) or seen(c,w['F']['Torso'][:3],.7)
                    T=next((i for i,f in enumerate(X) if not sn(B[f]['cam'],ax[k]) and not(k in B[f]['act'] and sn(B[f]['cam'],B[f]['act'][k]))),None)
                    
                    if T is None:
                        s2=lambda c,w:seen(c,w['F']['Head'][:3],0)
                        T=next((i for i,f in enumerate(X) if not s2(B[f]['cam'],ax[k]) and not(k in B[f]['act'] and s2(B[f]['cam'],B[f]['act'][k]))),None)
                        if T is None: T=next((i for i,f in enumerate(X) if not s2(B[f]['cam'],ax[k])),0); fl.append('POP')
                    fl.append(f'swap {k} {T}')
                    for f in X[:T]: B[f]['act'][k]=cp(ax[k])
                    continue
                if kind=='act' and k[0] in 'MK' and k!='Mayor' and o.get('free')==True:
                    v0=[f for f in X[:1] if seen(B[f]['cam'],ax[k]['F']['Head'][:3],.8)]
                    fl.append(f'free {k}'+(' VISIBLE' if v0 or seen(a['cam'],bx[k]['F']['Head'][:3],.8) else '')); continue
                if kind=='act' and (k[0] in 'MK' and k!='Mayor' or k in o.get('anchor',[]) or k in o.get('to',{})) and k not in (o.get('free') or []):
                    q=V(ax[k]['F']['Torso'][:3])-V(bx[k]['F']['Torso'][:3])+V(o.get('to',{}).get(k,[0,0,0]),float); q[1]=0
                    for i,f in enumerate(X):
                        w=B[f][kind].get(k)
                        if not w: continue
                        for z in w['F'].values(): z[:3]=mixp(z[:3],V(z[:3])+q,1)
                        for h in 'RL':
                            for j in range(3): w[h][j]=mixp(w[h][j],V(w[h][j])+q,1)
                        if i<14: B[f][kind][k]=mixact(ax[k],w,ss((i+1)/15)); ao(B[f][kind][k],ss((i+1)/15),ax[k],w)
                    fl.append(f'stands {k}'); continue
                T=next((i for i,f in enumerate(X) if not vis(B[f]['cam'],kind,k,ax[k]) and not(k in B[f][kind] and vis(B[f]['cam'],kind,k,B[f][kind][k]))),None)
                if T is None: T=next((i for i,f in enumerate(X) if not vis(B[f]['cam'],kind,k,ax[k])),len(X)); fl.append(f'POPJUMP {k} {d:.0f} at {T}')
                if k=='Mayor': TM=T
                if k in('mhMayor','wigMayor'): T=TM
                for f in X[:T]: B[f][kind][k]=cp(ax[k])
            elif k in ax and kind=='act' and k in o.get('leave',[]): # runs on out of the picture
                n_=int(k[1:]); m='M%d'%(n_+1 if n_%2 else n_-1); m=m if m in ax else 'M%d'%(n_-1 if n_>1 else 2)
                r0=ax[k]; r1=cp(ax[m]); tp=lambda r:V(r['F']['Torso'][:3],float); x0=tp(r0)[0]; side=o.get('side',{}).get(k,(1 if x0>4 else -1)*(1.7 if abs(x0)<5 else .9)); sp=o.get('speed',.8); pos=V([0,0,0.]); an=np.arctan2(side,1)
                q=tp(r0)-tp(r1); q[1]=0; fl.append(f'leaves {k} with {m}')
                def mv(r,q):
                    for z in r['F'].values(): z[:3]=mixp(z[:3],V(z[:3])+q,1)
                    for h in 'RL':
                        for j in range(3): r[h][j]=mixp(r[h][j],V(r[h][j])+q,1)
                    return r
                zr=(r0.get('z') or 1)/(r1.get('z') or 1); c1=tp(r1)
                for y in r1['F'].values(): y[:3]=mixp(c1+(V(y[:3])-c1)*zr,c1+(V(y[:3])-c1)*zr,1)
                for h in 'RL':
                    for j in range(3): r1[h][j]=mixp(c1+(V(r1[h][j],float)-c1)*zr,c1+(V(r1[h][j],float)-c1)*zr,1)
                r1['z']=r0.get('z'); r1['o']=cp(r0.get('o')); r1['s']=cp(r0.get('s')); mv(r1,q); tr('act',r1,V([0,low(r0)-low(r1),0]))
                for i,f in enumerate(X):
                    u=(i+1)/6; sw=.5-.5*np.cos(np.pi*u); r=mixact(r0,r1,sw); ao(r,sw,r0,r1); th=an*ss((i+1)/9); pos=pos+V([np.sin(th),0,np.cos(th)])*sp*min(1,(i+1)/5)
                    if fr(B[f]['cam']['cf'])[0][2]<tp(r0)[2]+pos[2]-3: break
                    Y_=V([[np.cos(th),0,np.sin(th)],[0,1,0],[-np.sin(th),0,np.cos(th)]]); c0=tp(r0); rt=lambda y:Y_@(V(y,float)-c0)+c0
                    for z in r['F'].values(): q_,M_=fr(z); z[:]=pk(rt(q_),Y_@M_)
                    for h in 'RL':
                        r[h]=[mixp(rt(r[h][j]),rt(r[h][j]),1) if j<3 else (mixp(Y_@V(r[h][j],float),Y_@V(r[h][j],float),1) if j<5 else r[h][j]) for j in range(len(r[h]))]
                    B[f]['act'][k]=mv(r,pos)
            elif k in ax:
                T=next((i for i,f in enumerate(X) if not (seen(B[f]['cam'],ax[k]['F']['Head'][:3],1) or seen(B[f]['cam'],ax[k]['F']['Torso'][:3],1) if kind=='act' and o.get('free')==True else vis(B[f]['cam'],kind,k,ax[k]))),None)
                if T is None: fl.append(f'STAYS {kind} {k}'); T=len(X)
                for f in X[:T]:
                    if k not in B[f][kind]: 
                        if not isinstance(B[f][kind],dict): B[f][kind]={}
                        B[f][kind][k]=cp(ax[k])
            else:
                if vis(a['cam'],kind,k,bx[k]):
                    if o.get('pre')!='all' and k not in o.get('pre',[]) and kind=='act' and k[0] in 'MK' and k!='Mayor':
                        T=next((i for i,f in enumerate(X) if not(k in B[f][kind] and vis(B[f]['cam'],kind,k,B[f][kind][k]))),len(X)); fl.append(f'hid {k} {T}')
                        for f in X[:T]: B[f][kind].pop(k,None)
                        continue
                    fl.append(f'POPIN {kind} {k}')
                    if k in o.get('pre',[]) or o.get('pre')=='all':
                        for f in F:
                            if st[pv(Y)]<=f<=e and k not in (OUT.get(f,A[f])[kind] or {}): OUT.setdefault(f,cp(A[f])); OUT[f][kind]=OUT[f][kind] or {}; OUT[f][kind][k]=cp(bx[k]); ch.add(cl(f))
    for k,(who,part) in o.get('carry',{}).items(): # a thing from the shot before stays in the hand (R/L) or on the body part of a person
        for kind in('mesh','rope'):
            if k not in (a[kind] or {}): continue
            W=a['act'][who]; p0=V(W[part][0]) if part in 'RL' else fr(W['F'][part])[0]; M0=np.eye(3) if part in 'RL' else fr(W['F'][part])[1]
            for f in X:
                w=B[f]['act'].get(who)
                if not w or k in B[f][kind]: continue
                p1=V(w[part][0]) if part in 'RL' else fr(w['F'][part])[0]; M1=np.eye(3) if part in 'RL' else fr(w['F'][part])[1]; R_=M1@M0.T; z=cp(a[kind][k])
                if kind=='mesh': q,M=fr(z[1]); z[1]=pk(R_@(q-p0)+p1,R_@M)
                else: z[0]=[[round(float(x),3) for x in R_@(V(q)-p0)+p1] for q in z[0]]
                B[f][kind][k]=z; CAR.add((f,k))
    for k,n0 in o.get('late',{}).items():
        for f in X[:n0]:
            for kind in('mesh','rope'): (B[f][kind] or {}).pop(k,None)
    OUT.update(B); ch|={cl(f) for f in X if json.dumps(B[f])!=json.dumps(A[f])}; g=[x for x in fl if ' g_' in x]; fl=[x for x in fl if ' g_' not in x]+([g[0]+f' +{len(g)}'] if g else [])
    log.append(f'shot {Y} clip {cl(f0)} turn {t:.0f} move {dc:.0f} N {N}/{n} '+'; '.join(fl))
print('\n'.join(log)); print('changed clips',sorted(ch),sum(c['endFrame']-c['startFrame'] for c in C if c['n'] in ch))
open('/tmp/f17/all.txt','w').write('\n'.join(json.dumps(OUT.get(f,A[f]),separators=(',',':')) for f in F)+'\n')
json.dump({'shots':sorted(G),'clips':sorted(ch)},open('/tmp/f17/glide.json','w'))
