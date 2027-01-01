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
def eye(s,open_=.5,kind=0):
    n=28; P=[];N=[];T=[]; a=np.linspace(0,np.pi,n)
    for sgn in(1,-1):
        for i,x in enumerate(a):
            X=.27*np.cos(x); Y=(.080 if sgn>0 else -.062)*np.sin(x)*(1+1.3*kind); r=.28*X*(-1 if s>0 else 1)*(1-1.6*kind)
            P.append((s*.42+X,.27+Y+s*X*.30*(1-kind),.93-.10*(s*X)/.25-.05*(X/.27)**2)); N.append((0,0,1))
    P=np.array(P);m=len(P)//2
    for i in range(m-1): T+=[(i,i+1,m+i),(i+1,m+i+1,m+i)]
    P=np.concatenate([P,P+[0,0,-.1]]); N=np.array(N+N,float); T=np.array(T); return P,N,np.concatenate([T,T[:,::-1]])
def parts(o,kind=0):
    my=-.24-.22*o; mh=.03+.43*o; mw=.68-.02*o; R=[]; amber=(246,176,84) if not kind else (250,226,180)
    if o>.15:
        for x,l,r in((-.44,.30,.085),(-.27,.17,.06),(.20,.15,.055),(.36,.32,.09),(.50,.16,.05)): y=my+mh*(1-abs(x/mw)**3)**(1/3)+.07+kind*(.42*x*x-.06); R.append(('tu',)+cone((x,y,.60),(x+.02*np.sign(x),y-.07-l*min(1,o*1.3),.66),r)+(amber,0))
        for x,l,r in((-.46,.40,.105),(-.24,.20,.085),(-.02,.12,.055),(.22,.17,.08),(.33,.24,.07),(.47,.36,.10)): y=my-mh*(1-abs(x/mw)**3)**(1/3)-.07+kind*(.42*x*x-.06); R.append(('tl',)+cone((x,y,.58),(x*.98,y+.07+l*min(1,o*1.3),.66),r)+(amber,0))
    for s in(-1,1):
        R.append(('eye',)+eye(s,kind=kind)+((255,240,196),1))
        if kind:   # round friendly pupils
            n=20; a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.concatenate([[(0,0,0)],np.stack([.085*np.cos(a),.10*np.sin(a),0*a],1)])+[s*.40,.27,1.0]; T=np.array([(0,1+i,1+(i+1)%n) for i in range(n)]); R.append(('pupil',P,np.tile([0,0,1.],(n+1,1)),np.concatenate([T,T[:,::-1]]),(52,34,70),1))
    return R
