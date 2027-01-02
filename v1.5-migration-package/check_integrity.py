import os,re,sys
root=os.path.dirname(os.path.abspath(__file__))
missing=[];checked=0
for dp,_,fs in os.walk(os.path.join(root,'skills')):
    for f in fs:
        if not f.endswith(('.md','.yaml','.json','.csv')): continue
        p=os.path.join(dp,f); txt=open(p,encoding='utf-8',errors='ignore').read()
        for m in re.findall(r'(?:references|templates|evals)/[\w\-\.\u4e00-\u9fff]+\.(?:md|json|csv|yaml)',txt):
            checked+=1
            # resolve relative to skill root (ancestor containing SKILL.md) or file dir
            cands=[os.path.join(dp,m)]
            d=dp
            while d!=root and len(d)>len(root):
                cands.append(os.path.join(d,m)); d=os.path.dirname(d)
            if not any(os.path.exists(c) for c in cands): missing.append((os.path.relpath(p,root),m))
print(f"checked_refs={checked} missing={len(missing)}")
for a,b in missing: print("MISSING",a,"->",b)
print("PASS" if not missing else "FAIL")
sys.exit(0 if not missing else 2)
