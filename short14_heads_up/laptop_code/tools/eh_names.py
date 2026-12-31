import re,glob
R="SHORT14_FOLDER/src/"
D="".join(open(f,encoding="utf-8").read() for f in glob.glob(R+"next/*.luau")+[R+x+".luau" for x in ("Film13","S13a","S13b","Act13","Places13","Cast13","Kit12","People","Clutch","Base")])
for pre in ("K","PE","PL","ST","KT","H"):
    d=set(re.findall(r"function "+pre+r"\.(\w+)",D))|set(re.findall(r"\b"+pre+r"\.(\w+)\s*(?:,[^=\n]{0,60})?=[^=]",D))|set(re.findall(r"\b"+pre+r"\.\w+, "+pre+r"\.(\w+)",D))
    if pre=="H": d={"E","P","tree","lamp","cob","leaves","LV","grass","tufts","flowers","hills","homes","house","puddle","sign"}
    for f in glob.glob(R+"next/*.luau"):
        s=open(f,encoding="utf-8").read(); u=set(re.findall(r"(?<![\w.])"+pre+r"\.(\w+)",s))-d
        if u: print(f[-15:],pre,sorted(u))
m=set(re.findall(r"E_(\w+) =",open(R+"EHProps.luau").read()))|set(re.findall(r'^"(\w+)"',open(R+"next/EHPropsB.json").read(),re.M))
for f in glob.glob(R+"next/*.luau"):
    s=open(f,encoding="utf-8").read(); u=set(re.findall(r'(?:K\.prop|(?<![\w.])E)\("(\w+)"',s))-m
    if u: print(f[-15:],"unknown props",sorted(u))
O=set(re.findall(r"\b[oO]\.(\w+)\s*(?:,[^=\n]{0,40})?=[^=]",D))|set(re.findall(r"function o\.(\w+)",D))
for f in glob.glob(R+"next/S13*.luau"):
    s=open(f,encoding="utf-8").read(); u=set(re.findall(r"(?<![\w])O\.(\w+)",s))-O
    if u: print(f[-15:],"O",sorted(u))
    print(f[-15:],"places",sorted(set(re.findall(r'K\.place\("(\w+)", "?(\w+)',s))))
print("B",sorted(set(re.findall(r"function PL\.B\.(\w+)",D)))); print("D",sorted(set(re.findall(r"\bD\.(\w+) = \{",D))))
print("faces used",sorted(set(re.findall(r'"(smile|joy|\w+)"(?=, [\d.]+, "|\)|\})',"".join(open(f,encoding="utf-8").read() for f in glob.glob(R+"next/S13*.luau"))))))