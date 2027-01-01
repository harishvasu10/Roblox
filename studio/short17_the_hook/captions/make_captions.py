# captions of Short 17 (The Hook): one word at a time (Gneef style). writes captions.json
import json,re
W=json.load(open('../voice/hook_word_times.json')); LOCK=open('../script/voice_LOCKED.txt').read()
COL={'narrator':'#ffffff','hero':'#ffd21a','dad':'#38c4ff','mayor':'#ff9200','giant':'#ff1414'}
CAP={'i',"i'm","i'd","i'll",'dad',"dad's",'hook!'}
Q=[('Hook','giant'),('Ow, ow, ow, don','dad'),('Hook','giant'),('Faster','mayor'),("My dad's still up",'hero'),("I'm fine",'dad'),('But I can only','dad'),('Now faster','mayor'),('Two more','dad'),('One more','dad'),("We don't go faster",'hero'),('He screams because','hero'),('Stop the town','hero'),('Faster','mayor'),("Don't pull",'hero'),("Please don",'dad'),('Hook','giant')]
n=lambda s:re.sub(r"[^a-z0-9']","",s.lower())
sp=[];qi=-1;inq=False
for tok in re.split(r'(")|\s+',LOCK):
    if tok is None or tok=='': continue
    if tok=='"':
        inq=not inq
        if inq: qi+=1
        continue
    sp.append((tok,Q[qi][1] if inq else 'narrator'))
assert qi+1==len(Q),(qi+1,len(Q))
a=[n(t) for t,_ in sp];b=[n(w[2]) for w in W]
import difflib
who=['narrator']*len(b)
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
    if op!='equal': print(op,a[i1:i2],b[j1:j2])
    for j in range(j1,j2): who[j]=sp[min(i1+(j-j1),i2-1 if i2>i1 else i1)][1]
o=[]
for i,(s,e,w) in enumerate(W):
    t=re.sub(r"[^A-Za-z0-9?'\-]",'',w).strip("'-")
    if not t: continue
    l=t.lower(); t=(l[0].upper()+l[1:]) if l in CAP else l
    if l=='60': t='sixty'
    if who[i]=='giant': t='HOOK'
    e2=W[i+1][0] if i+1<len(W) and W[i+1][0]-e<.35 else e+.12
    o.append({'text':t,'start':round(s,3),'end':round(e2,3),'speaker':who[i],'color':COL[who[i]]})
json.dump(o,open('captions.json','w'),indent=0); print(len(o)); print([(x['text'],x['speaker']) for x in o if x['speaker']!='narrator'])
