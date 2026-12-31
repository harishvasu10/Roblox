# captions of Short 14: one word at a time (Gneef style). writes captions.json (also for render.mjs on the PC)
import json,re
W=json.load(open('../studio_brief/heads_up_words_exact.json'))
COL={'narrator':'#ffffff','hero':'#ffd21a','sam':'#38c4ff','bell':'#ff4f9e','penny':'#9dff6e','grimthumb':'#ff9200'}
CAP={'lily','jake','sam','penny',"penny's",'grimthumb','bell',"bell's",'mrs','friday','monday','peeker','i',"i'm","i've","i'd","i'll",'max'}
o=[]
for i,w in enumerate(W):
    t=re.sub(r"[^A-Za-z0-9?'\-]",'',w['word']).strip("'-") 
    if not t: continue
    l=t.lower(); t=(l[0].upper()+l[1:]) if l in CAP else l
    e=W[i+1]['start'] if i+1<len(W) and W[i+1]['start']-w['end']<.35 else w['end']+.12
    o.append({'text':t,'start':round(w['start'],3),'end':round(e,3),'speaker':w['speaker'],'color':COL[w['speaker']]})
json.dump(o,open('captions.json','w'),indent=0); print(len(o),[x['text'] for x in o if x['text'][0].isupper() and x['text']!='I'][:60],{x['speaker'] for x in o})
