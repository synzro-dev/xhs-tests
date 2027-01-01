#!/usr/bin/env python3
"""NOT_INTEGRATED. 入口独立复算证据, 不信Gate自报."""
import hashlib,json,re,subprocess,sys,pathlib
here=pathlib.Path(__file__).parent
VERSION="PROPOSED-R06.8.3"
# 可信根: 生产部署时入口文件须置于只读/签名部署区, 此常量随入口签名; 同目录可写区改gate+清单无法改此常量
TRUSTED_IDENTITIES_SHA256="8bc2131420c42931b9527ddab3186c7f9baaa7a126956f31b8fd6b66bdb0e981"
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def run_gate(cmd,expected,bindings):
    # gate identity pin
    import os
    if os.environ.get("GATE_ENV")=="test" and os.environ.get("PRODUCTION")=="1":
        print("BLOCKED: 测试身份进入生产配置"); return False
    if sha(here/"gate_identities.json")!=TRUSTED_IDENTITIES_SHA256:
        print("BLOCKED: 身份清单可信根校验失败"); return False
    ident=json.loads((here/"gate_identities.json").read_text())
    gate_file=pathlib.Path(cmd[1])
    if ident.get(expected)!=sha(gate_file):
        print("BLOCKED: Gate程序身份不匹配",expected); return False
    try: r=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
    except Exception as e: print("BLOCKED: 异常",e); return False
    if r.returncode!=0: print("BLOCKED: 非零",r.stdout.strip()); return False
    try: res=json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: print("BLOCKED: 非JSON"); return False
    if res.get("gate")!=expected or res.get("status")!="PASS": print("BLOCKED: gate/status",res.get("gate"),res.get("status")); return False
    if res.get("version")!=VERSION: print("BLOCKED: 版本",res.get("version")); return False
    if res.get("bindings")!=bindings: print("BLOCKED: bindings不一致",res.get("bindings"),bindings); return False
    schemas={"universal_gate":{"asset_auth":bool,"fails":list},"adapter_gate_h3":{"six_part":bool,"words":int,"fails":list}}
    schema=schemas.get(expected); checks=res.get("checks")
    if schema is None or not isinstance(checks,dict) or set(checks)!=set(schema):
        print("BLOCKED: checks schema",checks); return False
    for k,typ in schema.items():
        if not isinstance(checks[k],typ) or (typ is int and isinstance(checks[k],bool)):
            print("BLOCKED: 类型",k); return False
    if checks["fails"]: print("BLOCKED: fails",checks["fails"]); return False
    return True
def independent_universal(card,out):
    c=json.loads(pathlib.Path(card).read_text()); text=pathlib.Path(out).read_text()
    raw=json.loads((here/"asset_registry.json").read_text()).get("assets")
    if not isinstance(raw,list) or not raw: return False
    ids=set(); srcs=set()
    for a in raw:
        if not isinstance(a,dict) or set(a.keys())!={"id","source_id","type","level"}: return False
        if not all(isinstance(a[k],str) and a[k].strip() for k in a): return False
        if a["level"] not in ("L1","L2","L3"): return False
        if not re.fullmatch(r"AST-(CHAR|PROP|ANIMAL|SCENE)-[A-Z]+",a["id"]): return False
        if a["id"] in ids or a["source_id"] in srcs: return False
        ids.add(a["id"]); srcs.add(a["source_id"])
    reg={a["id"]:a for a in raw}
    seen=set()
    for a in c.get("assets",[]):
        rid=a.get("registered_id")
        if rid in seen: return False
        seen.add(rid)
        if rid not in reg: return False
        r=reg[rid]
        if r["source_id"]!=a.get("source_id") or r["type"]!=a.get("type") or r["level"]!=a.get("level"): return False
    cat={"CHAR":"character","PROP":"prop","ANIMAL":"animal","SCENE":"scene"}
    if not isinstance(c.get("assets"),list) or not c["assets"]: return False
    for a in c["assets"]:
        if not isinstance(a,dict) or set(a.keys())!={"source_id","registered_id","type","level"}: return False
        if not all(isinstance(a[k],str) and a[k].strip() for k in a): return False
        if a["level"] not in ("L1","L2","L3"): return False
        if not re.fullmatch(r"AST-(CHAR|PROP|ANIMAL|SCENE)-[A-Z]+",a["registered_id"]): return False
    for a in c.get("assets",[]):
        m=re.match(r"AST-(CHAR|PROP|ANIMAL|SCENE)-",a.get("registered_id",""))
        if not m or cat[m.group(1)]!=a.get("type"): return False
    auth={a["registered_id"] for a in c.get("assets",[])}
    raw=re.findall(r"AST-[A-Za-z0-9_-]+",text,flags=re.I)
    refs=set()
    for r in raw:
        if not re.fullmatch(r"AST-(CHAR|PROP|ANIMAL|SCENE)-[A-Z]+",r): return False
        refs.add(r)
    return refs==auth
def independent_h3(out):
    t=pathlib.Path(out).read_text()
    secs=["subject_definitions:","summary:","retention_analysis:","detailed_description:","overall_soundscape:","non_diegetic_music:"]
    idx=[t.find(s) for s in secs]
    if not(idx==sorted(idx) and all(i>=0 for i in idx)): return False
    w=len(re.findall(r"[A-Za-z']+",t[idx[3]:idx[4]]))
    return 350<=w<=500 and "VOICE_LOCK" in t and "non_diegetic_music: N/A" in t
def main(card,out,adapter="H3"):
    print("STATUS: NOT_INTEGRATED")
    bindings={"card":sha(card),"registry":sha(here/"asset_registry.json"),"output":sha(out)}
    if not run_gate([sys.executable,str(here/"universal_gate.py"),card,out,str(here/"asset_registry.json")],"universal_gate",bindings): return 1
    if not independent_universal(card,out): print("BLOCKED: 入口独立资产验证失败"); return 1
    reg=json.loads((here/"adapter_registry.json").read_text())["adapters"]
    e=next((a for a in reg if a["name"]==adapter),None)
    if not e or not e.get("enabled") or not e.get("implemented"):
        print(f"BLOCKED: Adapter {adapter} 未实现"); return 1
    b2={"output":sha(out),"adapter_config":sha(here/"adapter_registry.json")}
    if not run_gate([sys.executable,str(here/e["gate"]),out],"adapter_gate_h3",b2): return 1
    if adapter=="H3" and not independent_h3(out): print("BLOCKED: 入口独立H3验证失败"); return 1
    print("QUEUED: 测试队列"); return 0
if __name__=="__main__":
    sys.exit(main(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else "H3"))
