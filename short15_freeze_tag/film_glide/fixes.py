import copy,math,sys
def rng(d):
    r={}
    for i,x in enumerate(d):
        a=r.setdefault(x['shot'],[i,i+1]); a[1]=i+1
    return r
# (kind, names, source shot, into shot). kind a = people, p = things, r = monster. moves on back and forth in time, so nobody stands dead
CARRY=[('a',['N2'],2,3),
 ('a',['K%d'%i for i in range(1,12)],21,20),('p',['cone%d'%i for i in range(1,12)],21,20),
 ('a',['Hero'],23,22),('p',['bowl','comic'],23,22),('p',['boots'],22,23),('p',['boots'],23,24),
 ('p',['circle'],31,32),('p',['stone','lizard'],32,33),('p',['circle'],32,33),
 ('a',['N%d'%i for i in range(4,15)],36,35),('p',['tally'],36,35),('p',['tally'],36,37),
 ('r',[],45,46),('a',['Mom'],63,64)]
def pre(d,cd,cb):
    r=rng(d)
    for kind,names,s,t in CARRY:
        sa,sb=r[s]; ta,tb=r[t]; n=sb-sa
        for f in range(ta,tb):
            j=(f-ta) if t>s else (tb-1-f); j%=2*n-2 if n>1 else 1; j=j if j<n else 2*n-2-j
            q=d[sb-1-j] if t>s else d[sa+j]
            if kind=='r': d[f]['rc']=copy.deepcopy(q['rc'])
            else:
                k='act' if kind=='a' else 'prop'
                for m in names:
                    if m in q[k]: d[f][k][m]=copy.deepcopy(q[k][m])
    # the stone slides in from the monster's hand
    a=r[32][0]
    for i in range(14):
        k=i/14; k=1-(1-k)**2.2
        for m in('stone','lizard'):
            if m in d[a+i]['prop']: d[a+i]['prop'][m][0][0]=round(4.4+(d[a+i]['prop'][m][0][0]-4.4)*k,3)
    # popcorn flies to him, later lands on the road
    a,b=r[36]
    for i in range(11):
        k=(i+1)/12; p=d[a+i]['prop'].get('popcorn')
        if p: q=p[0]; q[0]=round(q[0]-6*(1-k),3); q[2]=round(q[2]+5*(1-k),3); q[1]=round(q[1]+2.6*math.sin(math.pi*k)+.6*(1-k),3)
    a2=r[37][0]; p0=d[a2-1]['prop']['popcorn']
    for f in range(*r[37]):
        k=min(1,(f-a2+1)/12); p=copy.deepcopy(p0); p[0][0]=round(p[0][0]-2.2*k,3); p[0][2]=round(p[0][2]-1.2*k,3); p[0][1]=round(p[0][1]*(1-k*k)+.62*k*k,3); d[f]['prop']['popcorn']=p
    # the ice cream man runs in from the left
    a=r[53][0]
    for i in range(16):
        k=(i/16); k=1-(1-k)**2
        for pt in d[a+i]['act']['ConeM']['F'].values(): pt[0]=round(pt[0]+9*(1-k),3)
        for h in 'LR':
            for j in(0,1,2): d[a+i]['act']['ConeM'][h][j][0]=round(d[a+i]['act']['ConeM'][h][j][0]+9*(1-k),3)
