import os,json,glob
D="C:/Users/Admin/Downloads/roblox_studio_locker_man/"
m=[i for i in range(5093) if not os.path.exists(D+f"frames_rv2/{i:04d}.jpg")]
r=[]
for i in m:
    if r and i==r[-1][1]+1: r[-1][1]=i
    else: r.append([i,i])
print(len(m),len(r),[tuple(x) if x[0]!=x[1] else x[0] for x in r])
v=[json.load(open(D+f"fast_rv2_{k}.json",encoding="utf-8"))["artifacts"]["video"] for k in range(80)]; print(len(v))
