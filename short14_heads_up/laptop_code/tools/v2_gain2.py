"""python v2_gain2.py : look/gain_rows.json -> look/gain.json {picture: factor}. Inside each unbroken camera piece every picture gets the exposure level that most of its pictures have."""
import json, statistics as st
R=r"SHORT14_FOLDER"+"\\"
rows={r[0]:r for r in json.load(open(R+"look/gain_rows.json"))}
S=[c["startFrame"] for c in json.load(open(R+"kit/studio_brief/butterfingers_full_clips.json",encoding="utf-8"))]+[5070]
D=.0625
hard={0}
for f in S[1:-1]:
    r=rows[f]
    if r[4]-r[3]>.10 or abs(r[2])>.1: hard.add(f)
def tr(f):
    v=[rows[g][2] for g in range(f-4,f+5) if g!=f and g in rows and g not in hard]; return st.median(v) if v else 0
step={}
for f,r in rows.items():
    if f in hard: continue
    t=tr(f); d=r[2]-t; lo,hi=r[3]-t,r[4]-t
    if .045<=abs(d)<=.085 and (lo>.022 if d>0 else hi<-.022) and r[4]-r[3]<.075: step[f]=1 if d>0 else -1
for f in (1955,2542): step.pop(f,None) # smoke, not the exposure
if 2528 in step: step[2535]=1; step[2542]=-1
G={}; h=sorted(hard)+[5070]; amb=[]
for a,b in zip(h,h[1:]):
    q=[f for f in range(a+1,b) if f in step]
    if not q: continue
    bad=[(x,y) for x,y in zip(q,q[1:]) if step[x]==step[y]]
    s=0; lev={}
    for f in range(a,b): s+=step.get(f,0); lev[f]=s
    vals=sorted(set(lev.values())); ref=max(vals,key=lambda v:sum(x==v for x in lev.values()))
    if bad or len(vals)>2: amb.append((a,b,[(f,step[f]) for f in q]))
    for f,v in lev.items():
        if v!=ref and not(bad or len(vals)>2): G[f]=round(2.718281828**(-D*(v-ref)),4)
print("steps",len(step),"corrected pictures",len(G)); print("not clear:"); [print(x) for x in amb]
json.dump(G,open(R+"look/gain.json","w"))
