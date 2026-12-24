"""python make_reel.py 5,25,32 [193,194]: writes reel.json = the clips (and single missing pictures) to record again."""
import json, sys, os
R="C:/Users/Admin/Downloads/roblox_studio_locker_man/"
C=[round(c*30) for c in json.load(open(R+"source/cuts.json"))]
fix=[int(x) for x in sys.argv[1].split(",") if x]; miss=[int(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else []
G=[]
for n in fix:
    a,b=C[n-1],C[n]
    while a<b: e=min(b,a+70); G.append([a,e]); a=e
cov={i for a,b in G for i in range(a,b)}
for i in miss:
    if i in cov: continue
    if G and G[-1][1]==i and i not in C: G[-1][1]=i+1
    else: G.append([i,i+1])
json.dump(G,open(R+"reel.json","w")); print(len(G),"pieces",sum(b-a for a,b in G),"frames")
