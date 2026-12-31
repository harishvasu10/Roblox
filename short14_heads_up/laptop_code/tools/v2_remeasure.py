"""re-measures the parts with clips that were filmed again: flick4 + small5 + crops -> look/remeasure.txt"""
import os, subprocess, sys, time, json
R="SHORT14_FOLDER/"; os.environ["N"]=os.environ.get("N","3")
P=[(210,400),(460,518),(905,980),(1608,1690),(2070,2320),(2890,3110),(3110,3310),(3560,3610),(4050,4080),(4170,4210),(4380,4530),(4640,4720),(4900,5229)]
def run(*x): r=subprocess.run([sys.executable,*map(str,x)],capture_output=True,text=True,creationflags=0x4000); return r.stdout+r.stderr[-300:]
for a,b in P:
    f=run("v2_flick4.py",a+1,b-1); s=run("v2_small5.py",a,b); S=json.load(open(f"{R}look/small5_{a:04d}.json")); pick=[]
    for k in [int(k) for k,_ in sorted(S.items(),key=lambda k:-k[1][0])]:
        if all(abs(k-q)>4 for q in pick): pick.append(k)
        if len(pick)==8: break
    if pick: run("v2_small5crop.py",f"g_crop_{a:04d}.jpg",",".join(map(str,pick)))
    print(f"=== {a}-{b}",time.strftime("%H:%M"),"\n".join(x[:600] for x in f.splitlines()[:4]),"\n",s[:500],file=open(R+"look/remeasure.txt","a"),flush=True)
