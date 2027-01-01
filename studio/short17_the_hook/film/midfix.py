# midfix.py (after linefix): nothing appears or vanishes in the middle of the picture
import json,copy,numpy as np
P='/tmp/f17/all.txt'; Q=[json.loads(l) for l in open(P)]; A={q['f']:q for q in Q}; V=lambda x:np.array(x,float); R3=lambda v:[round(float(x),3) for x in v]
C={c['n']:c for c in json.load(open('/mnt/project-files/short20/studio_brief/hook_full_clips.json'))}
def seen(f,p):
    c=A[f]['cam']; m=V(c['cf']); l=(V(p)-m[:3])@m[3:].reshape(3,3); t=np.tan(np.radians(c['fov']/2))
    return l[2]<-.5 and abs(l[0]/(-l[2]*t*.5625))<1.08 and abs(l[1]/(-l[2]*t))<1.08
def go(f0,k,n,d,mv=1,sh=0): # f0 = last (d=1) or first (d=-1) picture with it, n more pictures, moving on the same way
    m=A[f0]['mesh'][k]; q=A[f0-d]['mesh'].get(k,m); v=(V(m[1][:3])-V(q[1][:3]))*mv; last=0
    for i in range(1,n+1):
        g=f0+d*i
        if g not in A or k in A[g]['mesh']: break
        x=copy.deepcopy(m); x[1][:3]=R3(V(m[1][:3])+v*i); x[2]=round(x[2]*(1-i/(n+1)),3) if sh else x[2]; A[g]['mesh'][k]=x; last=int(seen(g,x[1][:3]))
    print(k,f0,'last seen' if last else 'ok',end='; ')
def who(f0,k,n):
    for i in range(1,n+1):
        if k in A[f0+i]['act']: break
        A[f0+i]['act'][k]=copy.deepcopy(A[f0]['act'][k])
if __name__=='__main__':
    for k in('an','wigMayor','fi'): go(659,k,12,1)
    who(659,'Mayor',12)
    for k in list(A[660]['mesh']):
        if k not in A[661]['mesh'] and k[:2]!='g_': go(660,k,12,1,1,int(k=='sna7'))
    go(661,'sna8',12,1,1,1)
    for f in(665,666,667):
        for k in list(A[f]['mesh']):
            if k[:2]=='lf' and k not in A[f+1]['mesh']: go(f,k,18,1,1,1)
    go(860,'ar',14,1,0)
    go(1005,'sk1',12,-1); go(1005,'sk2',12,-1)
    for f,k in((1127,'w1'),(1130,'w2'),(1134,'w3')): go(f,k,f-C[33]['startFrame'],-1)
    for f in range(C[33]['startFrame'],C[34]['endFrame']): # the hat flies above the two socks
        m=A[f]['mesh'].get('w2')
        if m and m[0]=='hat': m[1][1]=round(m[1][1]+3.2,3)
    who(2257,'M12',10); who(2258,'M13',10); who(2725,'Dad',14); who(3803,'Hero',8)
    for f,k in((3801,'pl4'),(3802,'pl3'),(3803,'pl2'),(3804,'pl1')): go(f,k,8,1,0)
    for c,p in((76,'fz'),(113,'dr')): # they grow out of the rope / the wound
        for k in {k for f in range(C[c]['startFrame'],C[c]['endFrame']) for k in A[f]['mesh'] if k[:2]==p}:
            fs=[f for f in range(C[c]['startFrame'],C[c]['endFrame']) if k in A[f]['mesh']]
            for i,f in enumerate(fs[:5]): A[f]['mesh'][k][2]=round(A[f]['mesh'][k][2]*(i+1)/6,3)
    # Dad's second sandwich and the half sandwich had the same name as a sail (s2): own names, sail stays, sandwich in his hand from the start of 30
    sw=copy.deepcopy(A[1065]['mesh']['s2']); sl={f:copy.deepcopy(A[f]['mesh']['s2']) for f in A if A[f]['mesh'].get('s2',[0])[0]=='sail2'}
    for a,b,nm,x in((1035,1163,'sw2',sw),(1361,1407,'hs2',None)):
        for f in range(a,b):
            m=A[f]['mesh']; o=m['s2']; m[nm]=copy.deepcopy(o if o[0]!='sail2' else x)
            if o[0]!='sail2': e=max(g for g in sl if g<f); m['s2']=copy.deepcopy(sl[max(e-(f-e),min(g for g in sl if g<=e and all(h in sl for h in range(g,e+1))))] if e-(f-e) in sl else sl[e])
    open(P,'w').write('\n'.join(json.dumps(q,separators=(',',':')) for q in Q)+'\n'); print('midfix ok')
