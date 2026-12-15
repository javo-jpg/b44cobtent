import sys, os, json
sys.path.insert(0,'/home/claude/dic')
from content import *
OUT='/home/claude/b44cobtent/2026-12'
only=sys.argv[1:] 
man=[]
with R() as r:
    for p in P:
        d=f"{OUT}/{p['date'][5:]}_{p['id']}"
        files=[]
        for i,h in enumerate(p['slides'],1):
            f=f"{d}/{p['id']}_{i}.jpg"; files.append(f)
            if not only or p['id'] in only: r.shot(h,f)
        man.append({k:v for k,v in p.items() if k!='slides'}|{'files':files})
    for k,h in SN.items():
        if not only or k in only: r.shot(h,f"{OUT}/stories/{k}.jpg")
json.dump(man,open('/home/claude/dic/manifest.json','w'),ensure_ascii=False,indent=1)
print(len(man),'pieces',sum(len(m['files']) for m in man),'slides',len(SN),'stories')
