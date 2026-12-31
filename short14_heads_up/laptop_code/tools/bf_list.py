"""python bf_list.py : CHECKS.md, one line per clip. Bodies / feet / head line come from look/check_final.txt (measured in Studio, every 4th picture); the look column is from the scene sheets (start, middle, end)."""
import json, re
R="SHORT14_FOLDER/"
J=json.load(open(R+"kit/studio_brief/butterfingers_full_clips.json",encoding="utf-8")); S=[c["startFrame"] for c in J]+[5070]
rows={}
for l in open(R+"look/check_final.txt",encoding="utf-8-sig"):
    m=re.match(r"(\d+) +(\d+)x +(\d+) - (\d+) (.*)",l.strip())
    if m: rows.setdefault(int(m[1]),[]).append(m[5])
HOLD={146,147,148,151,152}
FEET={4:"jump/fall, meant",5:"jump/fall, meant",14:"stand on the stage",15:"stand on the stage",104:"running",105:"running",115:"climbing, meant",116:"climbing, meant",137:"jump out of the box, meant",138:"jump, meant",148:"Rosie is pulled away, meant"}
WEAK={13:"white hands of Dad are bright in the day light",56:"cloud is made of balls",57:"cloud is made of balls",70:"six pictures stand almost still",72:"cloud is made of balls",73:"cloud is made of balls",77:"cloud is made of balls",
 109:"seen from low, faces turned up",115:"hero's back covers part of the monster",116:"hero's back covers part of the monster",137:"people very small for one second"}
o=["# Butterfingers review v1: checks per clip","Bodies, feet and head line: measured in Studio on every 4th picture, limit 0.3 stud for arms, 0.22 for bodies. Look: start, middle and end seen on the scene sheets.","Not measured: crowd people against each other in the ring beyond their standing places, hair, hats and skirts.","","| clip | pictures | bodies | feet | his head | remark |","|---|---|---|---|---|---|"]
for n in range(1,156):
    r=rows.get(n,[]); b=[x for x in r if " in " in x]; f=[x for x in r if "feet" in x]; h=[x for x in r if "his head" in x]
    bt="clear" if not b else ("holding hands, meant" if n in HOLD else "; ".join(b))
    ft="on the ground" if not f else FEET.get(n,"small step or lean: "+"; ".join(f))
    ht="outside the picture, meant" if h else "on the line, or not in this clip"
    o.append(f"| {n} | {S[n-1]}-{S[n]-1} | {bt} | {ft} | {ht} | {WEAK.get(n,'good')} |")
open(R+"CHECKS.md","w",encoding="utf-8").write("\n".join(o)+"\n"); print("lines",len(o)-6,{n:rows[n] for n in rows if any(' in ' in x for x in rows[n])})
