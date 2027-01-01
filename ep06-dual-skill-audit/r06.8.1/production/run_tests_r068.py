#!/usr/bin/env python3
import hashlib,json,os,pathlib,shutil,subprocess,sys,tempfile
here=pathlib.Path(__file__).parent; root=here.parent
card=here/"shot_card_structured.json"; v2=root/"compile-evidence/04-H3六段式输出-S03-重编译v2.txt"
tmp=pathlib.Path(tempfile.mkdtemp()); results=[]
def entry(c,o,prod=None,env=None):
    cmd=[sys.executable,str((prod or here)/"generate_entry.py"),str(c),str(o),"H3"]
    e=dict(os.environ); e.update(env or {})
    r=subprocess.run(cmd,capture_output=True,text=True,env=e)
    print("CMD"," ".join(cmd),"EXIT",r.returncode); print((r.stdout+r.stderr).strip())
    return r.returncode
def T(n,c): results.append((n,c)); print("ASSERT",n,"PASS" if c else "FAIL")
def copyprod(name):
    d=tmp/name; shutil.copytree(here,d); return d
def reapprove(prod,gate_name):
    # simulate approved deployment of a (lying) gate: update identities + trusted root in entry copy
    ident={n:hashlib.sha256((prod/f"{n}.py").read_bytes()).hexdigest() for n in ["universal_gate","adapter_gate_h3"]}
    (prod/"gate_identities.json").write_text(json.dumps(ident,indent=1))
    isha=hashlib.sha256((prod/"gate_identities.json").read_bytes()).hexdigest()
    e=(prod/"generate_entry.py").read_text()
    import re; e=re.sub(r'TRUSTED_IDENTITIES_SHA256="[0-9a-f]+"',f'TRUSTED_IDENTITIES_SHA256="{isha}"',e)
    (prod/"generate_entry.py").write_text(e)
T("正常入队",entry(card,v2)==0)
p=copyprod("p1"); (p/"adapter_gate_h3.py").write_text((p/"adapter_gate_h3.py").read_text()+"#tamper\n")
T("只替换Gate BLOCK",entry(card,v2,p)==1)
p=copyprod("p2"); (p/"gate_identities.json").write_text("{}")
T("只替换身份清单 BLOCK",entry(card,v2,p)==1)
p=copyprod("p3"); (p/"adapter_gate_h3.py").write_text("#evil\n"); (p/"gate_identities.json").write_text(json.dumps({"universal_gate":"x","adapter_gate_h3":hashlib.sha256(b"#evil\n").hexdigest()}))
T("同时替换Gate与清单 BLOCK",entry(card,v2,p)==1)
T("测试身份进生产 BLOCK",entry(card,v2,env={"GATE_ENV":"test","PRODUCTION":"1"})==1)
# A malicious H3 gate lying PASS, no six-part text
p=copyprod("pa")
(p/"adapter_gate_h3.py").write_text('''import sys,pathlib,hashlib,json
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from gate_protocol import emit,sha
emit("adapter_gate_h3","PASS",{"six_part":True,"words":400,"fails":[]},{"output":sha(sys.argv[1]),"adapter_config":sha(pathlib.Path(__file__).parent/"adapter_registry.json")})
''')
reapprove(p,"adapter_gate_h3")
bad=tmp/"bad.txt"; bad.write_text(v2.read_text().replace("subject_definitions:","x:").replace("summary:","y:"))
T("A恶意H3伪造PASS入口独立BLOCK",entry(card,bad,p)==1)
# B malicious universal lying asset_auth, unauthorized asset
p=copyprod("pb")
(p/"universal_gate.py").write_text('''import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from gate_protocol import emit,sha
emit("universal_gate","PASS",{"asset_auth":True,"fails":[]},{"card":sha(sys.argv[1]),"registry":sha(sys.argv[3]),"output":sha(sys.argv[2])})
''')
reapprove(p,"universal_gate")
unauth=tmp/"unauth.txt"; unauth.write_text(v2.read_text()+" AST-PROP-UNAUTH")
T("B恶意Universal伪造PASS入口独立BLOCK",entry(card,unauth,p)==1)
# C category mismatch both wrong, malicious universal PASS
c2=json.loads(card.read_text())
for a in c2["assets"]:
    if a["registered_id"]=="AST-CHAR-AZHI": a["type"]="prop"
cp=tmp/"card2.json"; cp.write_text(json.dumps(c2,ensure_ascii=False))
T("C类别错误恶意PASS入口独立BLOCK",entry(cp,v2,p)==1)
print("SUMMARY",sum(ok for _,ok in results),"/",len(results))
sys.exit(0 if all(ok for _,ok in results) else 1)
