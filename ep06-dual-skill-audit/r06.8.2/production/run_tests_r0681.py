#!/usr/bin/env python3
import hashlib,json,pathlib,shutil,subprocess,sys,tempfile,re
here=pathlib.Path(__file__).parent; root=here.parent
card=here/"shot_card_structured.json"; v2=root/"compile-evidence/04-H3六段式输出-S03-重编译v2.txt"
launcher=root/"trusted-launcher/launcher.py"; tmp=pathlib.Path(tempfile.mkdtemp()); results=[]
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    print("CMD"," ".join(map(str,cmd)),"EXIT",r.returncode); print((r.stdout+r.stderr).strip()); return r.returncode
def T(n,c): results.append((n,c)); print("ASSERT",n,"PASS" if c else "FAIL")
def copyprod(name):
    d=tmp/name; shutil.copytree(here,d); return d
T("正常入口启动器通过",run([sys.executable,launcher,here/"generate_entry.py",card,v2,"H3"])==0)
p=copyprod("p1"); (p/"generate_entry.py").write_text((p/"generate_entry.py").read_text()+"#tamper\n")
T("只替换入口BLOCK",run([sys.executable,launcher,p/"generate_entry.py",card,v2,"H3"])==1)
p=copyprod("p2"); (p/"generate_entry.py").write_text("#evil\n"); (p/"adapter_gate_h3.py").write_text("#evil\n"); (p/"gate_identities.json").write_text("{}")
T("同换入口Gate清单BLOCK",run([sys.executable,launcher,p/"generate_entry.py",card,v2,"H3"])==1)
# malicious universal + both wrong category, entry independent registry check
p=copyprod("p3")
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
reg=json.loads((p/"asset_registry.json").read_text())
for a in reg["assets"]:
    if a["id"]=="AST-CHAR-AZHI": a["type"]="prop"
(p/"asset_registry.json").write_text(json.dumps(reg,ensure_ascii=False))
c2=json.loads(card.read_text())
for a in c2["assets"]:
    if a["registered_id"]=="AST-CHAR-AZHI": a["type"]="prop"
cp=tmp/"card2.json"; cp.write_text(json.dumps(c2,ensure_ascii=False))
T("恶意Gate+双错类别入口独立BLOCK",run([sys.executable,p/"generate_entry.py",cp,v2,"H3"])==1)
print("SUMMARY",sum(ok for _,ok in results),"/",len(results))
sys.exit(0 if all(ok for _,ok in results) else 1)
