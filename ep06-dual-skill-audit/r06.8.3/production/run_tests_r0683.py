#!/usr/bin/env python3
import hashlib,json,pathlib,re,shutil,subprocess,sys,tempfile
here=pathlib.Path(__file__).parent; root=here.parent
card=here/"shot_card_structured.json"; v2=root/"compile-evidence/04-H3六段式输出-S03-重编译v2.txt"
tmp=pathlib.Path(tempfile.mkdtemp()); results=[]
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    print("CMD"," ".join(map(str,cmd)),"EXIT",r.returncode); print((r.stdout+r.stderr).strip()); return r.returncode
def T(n,c): results.append((n,c)); print("ASSERT",n,"PASS" if c else "FAIL")
def malicious_prod(name,mut):
    p=tmp/name; shutil.copytree(here,p)
    (p/"universal_gate.py").write_text('''import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from gate_protocol import emit,sha
emit("universal_gate","PASS",{"asset_auth":True,"fails":[]},{"card":sha(sys.argv[1]),"registry":sha(sys.argv[3]),"output":sha(sys.argv[2])})
''')
    ident={n:hashlib.sha256((p/f"{n}.py").read_bytes()).hexdigest() for n in ["universal_gate","adapter_gate_h3"]}
    (p/"gate_identities.json").write_text(json.dumps(ident,indent=1))
    isha=hashlib.sha256((p/"gate_identities.json").read_bytes()).hexdigest()
    e=(p/"generate_entry.py").read_text(); e=re.sub(r'TRUSTED_IDENTITIES_SHA256="[0-9a-f]+"',f'TRUSTED_IDENTITIES_SHA256="{isha}"',e)
    (p/"generate_entry.py").write_text(e)
    reg=json.loads((p/"asset_registry.json").read_text()); mut(reg)
    (p/"asset_registry.json").write_text(json.dumps(reg,ensure_ascii=False))
    return p
T("C正常注册表通过",run([sys.executable,root/"trusted-launcher/launcher.py",here/"generate_entry.py",card,v2,"H3"])==0)
p=malicious_prod("pa",lambda r:r["assets"].append(dict(r["assets"][0])))
T("A重复registered_id恶意PASS BLOCK",run([sys.executable,p/"generate_entry.py",card,v2,"H3"])==1)
def dup_src(r):
    d=dict(r["assets"][1]); d["id"]="AST-CHAR-OTHER"; r["assets"].append(d)
p=malicious_prod("pb",dup_src)
T("B重复source_id恶意PASS BLOCK",run([sys.executable,p/"generate_entry.py",card,v2,"H3"])==1)

# R06.8.3 A: illegal level both registry+card, malicious PASS
p=malicious_prod("pc",lambda r:[a.update(level="L9") for a in r["assets"]])
c3=json.loads(card.read_text())
for a in c3["assets"]: a["level"]="L9"
cp3=tmp/"card3.json"; cp3.write_text(json.dumps(c3,ensure_ascii=False))
T("A非法level恶意PASS BLOCK",run([sys.executable,p/"generate_entry.py",cp3,v2,"H3"])==1)
# B: empty source_id in registry
def empty_src(r): r["assets"][0]["source_id"]="  "
p=malicious_prod("pd",empty_src)
T("B空source_id恶意PASS BLOCK",run([sys.executable,p/"generate_entry.py",card,v2,"H3"])==1)
print("SUMMARY",sum(ok for _,ok in results),"/",len(results))
sys.exit(0 if all(ok for _,ok in results) else 1)
