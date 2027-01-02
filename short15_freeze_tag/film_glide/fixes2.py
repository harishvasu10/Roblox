import copy,math,sys
import numpy as np
from fixes import rng
def tv(v,dx,dz):
    v[0]=round(v[0]+dx,3); v[2]=round(v[2]+dz,3)
def shper(a,dx,dz):
    for c in a['F'].values(): tv(c,dx,dz)
    for h in 'LR':
        for j in(0,1,2): tv(a[h][j],dx,dz)
def shrc(r,dx,dz):
    for k in('root','B','face','Lsh','Rsh','coat','hat','rack'):
        v=r.get(k)
        if isinstance(v,list) and len(v) in(3,12) and all(isinstance(q,(int,float)) for q in v): tv(v,dx,dz)
    for h in 'LR':
        if r.get(h) and r[h].get('at'): tv(r[h]['at'],dx,dz)
def shprop(p,dx,dz):
    if isinstance(p,list) and p and isinstance(p[0],list) and len(p[0])==12:
        tv(p[0],dx,dz)
        for k in('from','to'):
            if len(p)>1 and k in p[1]: tv(p[1][k],dx,dz)
def shcam(c,dx,dz):
    tv(c['cf'],dx,dz)
    if c.get('P'): c['P']=[c['P'][0]+dx,c['P'][1],c['P'][2]+dz]
def shot(d,r,s,dx,dz,cam=True,only=None):
    for f in range(*r[s]):
        x=d[f]
        for n,a in x['act'].items():
            if only is None or n in only: shper(a,dx,dz)
        if only is None:
            if x.get('rc'): shrc(x['rc'],dx,dz)
            for p in x['prop'].values(): shprop(p,dx,dz)
            for v in x['stream'].values():
                for q in v[0]: tv(q,dx,dz)
        if cam: shcam(x['cam'],dx,dz)
def lk(C,P):
    C=np.array(C,float);P=np.array(P,float); z=C-P;z/=np.linalg.norm(z); x=np.cross([0,1,0],z);x/=np.linalg.norm(x); y=np.cross(z,x); return [round(float(v),4) for v in list(C)+list(np.stack([x,y,z],1).ravel())]
def e(k): return k*k*(3-2*k)
def setcam(d,r,s,C0,C1,P0,P1,f0,f1):
    a,b=r[s]
    for f in range(a,b):
        k=(f-a)/(b-1-a); m=lambda u,v:[u[i]+(v[i]-u[i])*k for i in range(3)]
        C,P=m(C0,C1),m(P0,P1); c=d[f]['cam']; c['cf']=lk(C,P); c['P']=P; c['fov']=f0+(f1-f0)*k; c['roll']=0
def carry(d,r,kind,names,s,t):
    sa,sb=r[s]; ta,tb=r[t]; n=sb-sa
    for f in range(ta,tb):
        j=(f-ta) if t>s else (tb-1-f); m=2*n-2; j%=m; j=j if j<n else m-j
        if kind=='a' and any(('ice' in (d[g]['act'].get(q_,{}).get('o') or {})) for q_ in names for g in(sa,sb-1)): j=0
        q=d[sb-1-j] if t>s else d[sa+j]
        if kind=='r': d[f]['rc']=copy.deepcopy(q['rc']); continue
        k='act' if kind=='a' else 'prop'
        for m_ in names:
            if m_ in q[k]: d[f][k][m_]=copy.deepcopy(q[k][m_])
def ren(d,r,s,mp):
    for f in range(*r[s]): d[f]['act']={mp.get(n,n):a for n,a in d[f]['act'].items()}
IN={}   # shot -> {name:(dx,dz)}: comes in from there
CONE={}
OUT={}  # shot -> {name:(dx,dz)}: goes away in the next shot
def pre(d):
    r=rng(d); K=lambda a,b:['K%d'%i for i in range(a,b)]; S=lambda s,dx,dz,**k:shot(d,r,s,dx,dz,**k)
    # street 1-3: he stays where the hook ends
    S(2,0,-11); S(3,3.3,-11); carry(d,r,'a',['N2'],2,3)
    ice=[n for n,a in d[102]['act'].items() if 'ice' in (a.get('o') or {})]; print('ice at the end of the hook',ice)
    for t in(2,3): carry(d,r,'a',ice,1,t) if t==2 else carry(d,r,'a',ice,2,3)
    OUT[1]={'Hero':(-10,-32)}; IN[2]={'N2':(-12,-3)}
    # field: nearest child gets the same name
    A=d[r[20][1]-1]['act'];B=d[r[21][0]]['act']; a=[n for n in A if n!='Hero']; b=[n for n in B if n!='Hero']
    from scipy.optimize import linear_sum_assignment as H
    M=[[math.dist(A[i]['F']['Torso'][:3],B[j]['F']['Torso'][:3])**2 for j in b] for i in a]; i,j=H(M); ren(d,r,20,{a[p]:b[q] for p,q in zip(i,j)}); IN[21]={n:(-9,0) for q,n in enumerate(b) if q not in j}
    x=d[r[21][0]]; hd={}
    for i_ in range(1,12):
        c=x['prop'].get('cone%d'%i_)
        if c: hd[i_]=min('LR',key=lambda h:math.dist(x['act']['K%d'%i_][h][2],c[0][:3]))
    CONE.update({'cone%d'%i_:('K%d'%i_,h) for i_,h in hd.items()})
    for f in range(*r[20]):
        for i_,h in hd.items():
            if 'K%d'%i_ in d[f]['act']: d[f]['prop']['cone%d'%i_]=copy.deepcopy(x['prop']['cone%d'%i_])
    carry(d,r,'a',['Hero'],23,22); carry(d,r,'p',['bowl','comic'],23,22); carry(d,r,'p',['boots'],22,23); carry(d,r,'p',['boots'],23,24)
    a=r[24][0]; c0=copy.deepcopy(d[a-1]['prop']['comic'])
    for q in range(*r[24]):
        k=min(1,(q-a+1)/11); c=copy.deepcopy(c0); c[0][1]=round(c0[0][1]*(1-k*k)+.16*k*k,3); c[0][2]=round(c0[0][2]-2.6*k,3); d[q]['prop']['comic']=c
    carry(d,r,'p',['circle'],31,32); carry(d,r,'p',['circle','stone','lizard'],32,33)
    a=r[32][0]
    for i in range(14):
        k=1-(1-i/14)**2.2
        for m in('stone','lizard'):
            if m in d[a+i]['prop']: d[a+i]['prop'][m][0][0]=round(4.4+(d[a+i]['prop'][m][0][0]-4.4)*k,3)
    for s in(33,32,31,30): carry(d,r,'a',['Mom'],s+1,s); carry(d,r,'p',['towel'],s+1,s)
    for s in(35,36,37): S(s,0,-14.5); carry(d,r,'a',['Mom'],s-1,s); carry(d,r,'p',['towel'],s-1,s)
    IN[36]={'N%d'%i:((14 if d[r[36][0]]['act']['N%d'%i]['F']['Torso'][0]>0 else -14),-1) for i in range(4,15)}
    a,b=r[36]
    for i in range(11):
        k=(i+1)/12; q=d[a+i]['prop']['popcorn'][0]; q[0]-=6*(1-k); q[2]+=5*(1-k); q[1]+=2.6*math.sin(math.pi*k)+.6*(1-k)
    a2=r[37][0]; p0=copy.deepcopy(d[a2-1]['prop']['popcorn'])
    for f in range(*r[37]):
        k=min(1,(f-a2+1)/12); p=copy.deepcopy(p0); p[0][0]-=2.2*k; p[0][2]-=1.2*k; p[0][1]=p[0][1]*(1-k*k)+.62*k*k; d[f]['prop']['popcorn']=p
    carry(d,r,'p',['tally'],36,37)
    a=r[36][0]
    for i in range(16): k=1-(1-(i+1)/16)**2.4; d[a+i]['prop']['tally'][0][1]+=11*(1-k)
    lr=d[a-1]['prop'].get('lockring')
    for i in range(10):
        if lr: q=copy.deepcopy(lr); q[1]['k']=q[1]['k']*(1-(i+1)/11); d[a+i]['prop']['lockring']=q
    # 34: from him to Mom in the window and back, unhurried
    a,b=r[34]
    for q in range(a,b):
        C=np.array(d[q]['cam']['cf'][:3]); i=q-a; g=lambda u0,u1: e(min(1,max(0,(i-u0)/(u1-u0)))); P=np.array([14.6,6.1,-68.2])
        P=P*(1-g(36,62))+np.array([-3.6,5.2,-55.2])*g(36,62)
        c=d[q]['cam']; c['cf']=lk(C,P); c['P']=[float(z) for z in P]; c['roll']=0
    # 46: he and the boy stay, Mom comes from the front side
    S(46,-5.5,-10.5,cam=False,only=['Mom'])
    for f in range(*r[46]): shprop(d[f]['prop']['blanket'],-5.5,-10.5)
    h1=d[r[45][1]-1]['act']['Hero']['F']['Torso']; h2=d[r[46][0]]['act']['Hero']['F']['Torso']; S(46,h1[0]-h2[0],h1[2]-h2[2],cam=False,only=['Hero']); carry(d,r,'r',[],45,46)
    setcam(d,r,46,(-7.6,9.4,-91),(-4,8.6,-93),(1.6,4.7,-57),(1.0,4.7,-57),41,38)
    IN[46]={'Mom':(9,0)}
    # 49: beside the handcart
    a,b=r[49]
    for q in range(a,2718):
        k=(q-a)/(2717-a); m_=d[q]['act']['Mom']['F']['Torso'][2]*.55+d[q]['act']['Hero']['F']['Torso'][2]*.45; C=[4.6-.8*k,7.2,m_-17.5]; P=[.1,4.3,m_]; c=d[q]['cam']; c['cf']=lk(C,P); c['P']=P; c['fov']=40-3*k; c['roll']=0
    # 51: Mom, then the clock over the same street
    a,b=r[51]
    for q in range(a,b):
        k=min(1,max(0,(44-d[q]['cam']['fov'])/33)); k=e(k); C=[-1.5+(4-(-1.5))*(q-a)/(b-1-a),8.6,-90-5*(q-a)/(b-1-a)]; P1=np.array([1.2,4.4,-55.]);P2=np.array([0,19.8,111.]); D=lambda P:(P-np.array(C))/np.linalg.norm(P-np.array(C)); v=D(P1)*(1-k)+D(P2)*k; P=list(np.array(C)+v/np.linalg.norm(v)*(35 if k<.5 else 200)); c=d[q]['cam']; c['cf']=lk(C,P); c['P']=[float(z) for z in P]; c['fov']=math.exp(math.log(34)*(1-k)+math.log(9.2)*k); c['roll']=0
    for q in range(2781,r[50][1]): # stays inside the room
        c=d[q]['cam']; C=np.array(c['cf'][:3]); P=np.array(c['P']); s=(-14-P[2])/(C[2]-P[2])
        if s<1: c['fov']=2*math.degrees(math.atan(math.tan(math.radians(c['fov']/2))/s)); c['cf']=lk(P+(C-P)*s,P)
    # 53 the ice cream man runs in
    IN[53]={'ConeM':(5.5,0)}
    IN[55]={'RC':(17,2)}
    A=d[r[54][1]-1]['act'];B=d[r[55][0]]['act']; a=sorted(A);b=sorted(B); i,j=H([[math.dist(A[p]['F']['Torso'][:3],B[q]['F']['Torso'][:3])**2 for q in b] for p in a]); ren(d,r,54,{a[p]:b[q] for p,q in zip(i,j)})
    # statues beyond the bakery, filmed the other way round
    a,b=r[56]; L=[copy.deepcopy(d[f]['cam']) for f in range(a,b)]
    for i in range(b-a): d[a+i]['cam']=copy.deepcopy(L[b-a-1-i])
    S(56,0,25.5)
    for f in range(*r[56]): d[f]['cam']['cf'][0]+=1.7; d[f]['cam']['P'][0]+=.6; P=d[f]['cam']['P']; d[f]['cam']['cf']=lk(d[f]['cam']['cf'][:3],P)
    for t in(57,58): carry(d,r,'a',K(1,12),t-1,t)
    IN[57.5]={'RC':(-13,6)}
    # the clock seen from Mom's place
    setcam(d,r,59,(6.6,7.6,-84),(7.4,7.6,-86.5),(0,19.8,111),(0,19.8,111),9.5,7.2)
    carry(d,r,'a',['Mom'],60,59); carry(d,r,'a',['Hero'],60,59)
    # two drops on her back, seen from the side
    setcam(d,r,62,(11.4,6.8,-59),(11.4,6.6,-52),(1.6,4.2,-54.4),(1.6,4.2,-54.4),68,66); carry(d,r,'p',['pearl'],61,62)
    # 63-66: he watches from behind; Mom stays there
    S(64,0,-8)
    for q in range(*r[64]): shrc(d[q]['rc'],0,-6)
    S(65,0,-10); S(66,0,-36)
    for t in(64,65,66): carry(d,r,'a',['Mom'],t-1,t)
    carry(d,r,'r',[],64,63)
    for q in range(*r[63]): # he comes nearer behind them
        k=(q-r[63][0])/(r[63][1]-r[63][0]); w=k**1.3; shrc(d[q]['rc'],1.5*(1-w),13*(1-w)); d[q]['rc']['walk']=[round(-13*(1-w)*.92,3),round(min(.8,1.3*13*.33/47*4*w),3)]
    a=r[64][0]; q_=copy.deepcopy(d[a-1]['prop']['frostflower'])
    for i in range(10): z=copy.deepcopy(q_); z[1]['k']*=1-(i+1)/11; d[a+i]['prop']['frostflower']=z
    a=r[73][0]; q_=copy.deepcopy(d[a-1]['prop']['lockring'])
    for i in range(10): z=copy.deepcopy(q_); z[1]['k']*=1-(i+1)/11; d[a+i]['prop']['lockring']=z
    # ten to six: same statues as before, he stands behind them in the row
    for s in(68,69): S(s,0,0)
    for s in range(70,75): S(s,0,11.6); carry(d,r,'a',K(1,12),s-1,s)
    for s in range(70,75):
        for q in range(*r[s]):
            c=d[q]['cam']; x_=c['cf'][0]
            if x_>1: c['cf']=lk([1+(x_-1)*.3]+c['cf'][1:3],c['P'])
    # freezer
    S(80,0,10)
    for f in range(*r[79]):
        x=d[f]['act']; x['N9'],x['N14']=x['N14'],x['N9']
    carry(d,r,'a',['Grandpa'],80,79); carry(d,r,'p',['peas'],80,79)
    a,b=r[79]
    for f in range(a,b): d[f]['act']['Grandpa']=copy.deepcopy(d[r[80][0]]['act']['Grandpa']); d[f]['prop']['peas']=copy.deepcopy(d[r[80][0]]['prop']['peas']); d[f]['place'][2]=copy.deepcopy(d[f]['place'][2] or {}); 
    carry(d,r,'a',['N4','N8','N10','N11','N12','N13','N14'],79,80)
    setcam(d,r,80,(-6.2,6.9,19),(-7,6.8,21.5),(3.2,4.7,21.8),(3.4,4.7,21.9),81,78)
    for q in range(r[79][0],r[80][1]):
        z=d[q]['act'].get('N4'); z and shper(z,-.6*(z['F']['Torso'][0]+8.6),0)
    a=r[85][0]; c0=copy.deepcopy(d[a-1]['prop']['book'])
    for q in range(*r[85]):
        k=min(1,(q-a+1)/11); c=copy.deepcopy(c0); c[0][1]=round(c0[0][1]*(1-k*k)+.16*k*k,3); c[0][2]=round(c0[0][2]-2.6*k,3); d[q]['prop']['book']=c
    # last street take
    ren(d,r,82,{'N5':'N9'}); S(82,0,-55); IN[82]={'RC':(12.5,1)}
    carry(d,r,'a',['N4','N5','N6','N7','N8'],81,82); S(83,0,-24); carry(d,r,'a',['N4','N5','N6','N7','N8','N9'],82,83); carry(d,r,'r',[],82,83)
    IN[83]={'Hero':(-13,0),'K1':(13,0),'K2':(-13,3),'K3':(9,0)}
    return IN,OUT
