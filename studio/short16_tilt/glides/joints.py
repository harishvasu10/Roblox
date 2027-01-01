exec(open('/tmp/gl/bake.py').read().split("for i,f,d,ang,_,_ in J:")[0]); exec(open('/tmp/gl/flow.py').read())
def depth(f,v,rd):
    P=[q[1] for q in people(f,rd).values() if inpic(v,q)]
    return min([np.linalg.norm(p-v[:3]) for p in P] or [25])
if __name__=='__main__':
  for i,f,d,ang,_,_ in J:
    if not 1743<=f<3567: continue
    la=sh[i-1][1]-sh[i-1][0]; lb=sh[i][1]-sh[i][0]; pre,post=int(.5*la),int(.5*lb)
    a0,b0=nat(i,f),nat(i+1,f); DR=(b0[3]-a0[3]+180)%360-180; P={}
    for g in range(f-pre,f+post+1):
        s=float(smooth((g-(f-pre))/(pre+post))); A,Bv=nat(i,g),nat(i+1,g); dy=DR+((Bv[3]-A[3]-DR+180)%360-180); v=A+(Bv-A)*s; v[3]=A[3]+dy*s; P[g]=v
    fl=[flow(P[g-1],P[g],30) for g in range(f-pre+1,f+post+1)]
    print('clip',sh[i][2],'pic',f,'win',pre+post,'dist %.0f turn %.0f'%(d,ang),'peak %.0f med %.0f'%(max(fl),np.median(fl)),'pops',pops(i,f,P[f],P[f-1]))
