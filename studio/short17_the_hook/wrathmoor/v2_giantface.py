import numpy as np
rng=np.random.default_rng(3)
def cone(base,tip,r,sides=7,rounds=5,flat=1.):
    base,tip=np.array(base,float),np.array(tip,float); ax=tip-base; L=np.linalg.norm(ax); ax/=L; u=np.cross(ax,[0,0,1.]); u/=np.linalg.norm(u); w=np.cross(ax,u)
    P=[];N=[];T=[]; R=[(0,.86),(.25,1),(.6,.78),(.86,.42),(1,.06)]; off=rng.uniform(-.2,.2)
    for j in range(sides):
        a,b=[2*np.pi*(j+q)/sides+off for q in(0,1)]
        for (t0,r0),(t1,r1) in zip(R,R[1:]):
            q=[base+ax*L*t+(u*np.cos(x)+w*np.sin(x)*flat)*r*rr for t,rr,x in((t0,r0,a),(t0,r0,b),(t1,r1,b),(t1,r1,a))]
            n=np.cross(q[1]-q[0],q[2]-q[0]); m=(a+b)/2; out=u*np.cos(m)+w*np.sin(m)
            f=[(0,1,2),(0,2,3)]
            if n@out<0: n=-n; f=[(0,2,1),(0,3,2)]
            n/=np.linalg.norm(n)+1e-9; i=len(P); P+=q; N+=[n]*4; T+=[tuple(i+z for z in g) for g in f]
    return np.array(P),np.array(N),np.array(T)
def eye(s,open_=.5,kind=0):   # thin burning slit deep under the brow; w = 1 in the middle (white hot) .. 0 at the edge (amber)
    P=[];W=[];T=[];n=25
    for x in np.linspace(-1,1,n):
        X=.215*x*(1+.10*kind); hu=(.050+.085*kind)*(1-abs(x)**2.2)**.7; hd=(.036+.075*kind)*(1-abs(x)**2.6)**.7; c=.235+s*X*.42*(1-kind)
        for q,w in((hu,0),(hu*.45,1),(-hd*.45,1),(-hd,0)): P.append((s*.42+X,c+q,.875-.42*(abs(s*.42+X)-.42)*.6-.10*x*x*.5)); W.append(w*(1-abs(x)**4))
    for i in range(n-1):
        for j in range(3): a=i*4+j; T+=[(a,a+1,a+5),(a,a+5,a+4)]
    T=np.array(T); return np.array(P),np.tile([0,0,1.],(len(P),1)),np.concatenate([T,T[:,::-1]]),np.array(W)
def fang(base,tip,r,sides=14):
    base,tip=np.array(base,float),np.array(tip,float); L=np.linalg.norm(tip-base); P=[];N=[];T=[];W=[]; R=[(0,.92),(.12,1),(.3,.93),(.5,.74),(.7,.50),(.86,.27),(.96,.11),(1,.01)]
    for t,rr in R:
        c=base+(tip-base)*t+np.array([0,0,.10*L*np.sin(np.pi*t)*1.])
        for j in range(sides):
            a=2*np.pi*j/sides; k=1+.07*np.cos(3*a+base[0]*20)+.03*np.sin(5*a); P.append(c+np.array([np.cos(a)*r*rr*k,0,np.sin(a)*r*rr*k*.85])); N.append((np.cos(a),np.sign(tip[1]-base[1])*.3,np.sin(a))); W.append(t)
    for i in range(len(R)-1):
        for j in range(sides): a,b=i*sides+j,i*sides+(j+1)%sides; T+=[(a,b,b+sides),(a,b+sides,a+sides)]
    P=np.array(P);N=np.array(N);N/=np.linalg.norm(N,axis=1,keepdims=True);T=np.array(T); q=T[0]; f=np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]])
    return P,N,(T if f@N[q[0]]>0 else T[:,::-1]),np.array(W)
def parts(o,kind=0):
    my=-.30-.20*o; mh=.03+.42*o; mw=.60+.02*o; R=[]; e=lambda x:(1-min(.98,abs(x/mw))**3.2)**(1/3.2); cy=lambda x:my+kind*(.42*x*x-.06)-(1-kind)*.16*x*x
    if o>.15:
        g=min(1,o*1.25)
        for x,l,r in((-.40,.34,.090),(-.24,.17,.062),(-.08,.10,.045),(.10,.11,.048),(.26,.19,.066),(.41,.35,.092)): y=cy(x)+mh*e(x)+.05; R.append(('tu',)+fang((x,y,.66-.35*x*x),(x*.96,y-.06-l*g,.70-.35*x*x),r))
        for x,l,r in((-.44,.40,.108),(-.27,.19,.075),(-.10,.14,.062),(.07,.13,.060),(.24,.20,.078),(.43,.43,.112)): y=cy(x)-mh*e(x)-.05; R.append(('tl',)+fang((x,y,.66-.35*x*x),(x*1.0,y+.06+l*g,.72-.35*x*x),r))
    for s in(-1,1):
        R.append(('eye',)+eye(s,kind=kind))
        if kind:
            n=20; a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.concatenate([[(0,0,0)],np.stack([.075*np.cos(a),.085*np.sin(a),0*a],1)])+[s*.40,.235,.945]; T=np.array([(0,1+i,1+(i+1)%n) for i in range(n)]); R.append(('pupil',P,np.tile([0,0,1.],(n+1,1)),np.concatenate([T,T[:,::-1]]),np.zeros(n+1)))
    return R
