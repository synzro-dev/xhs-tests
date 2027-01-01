#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess,sys,tempfile
here=pathlib.Path(__file__).parent; root=here.parent
sys.path.insert(0,str(here))
from generate_entry import run_gate
card=str(here/"shot_card_structured.json"); v2=str(root/"compile-evidence/04-H3六段式输出-S03-重编译v2.txt")
old=str(root/"compile-evidence/02-H3六段式输出-S03.txt")
def entry(c,o,a="H3"):
    return subprocess.run([sys.executable,str(here/"generate_entry.py"),c,o,a],capture_output=True,text=True).returncode
h=hashlib.sha256(pathlib.Path(v2).read_bytes()).hexdigest()
tmp=pathlib.Path(tempfile.mkdtemp())
def fake(name,body):
    p=tmp/name; p.write_text(body); return [sys.executable,str(p)]
tests=[]
tests.append(("H3 PASS入队",entry(card,v2)==0))
tests.append(("H3 FAIL BLOCK",entry(card,old)==1))
tests.append(("OTHER未实现BLOCK",entry(card,v2,"OTHER")==1))
tests.append(("不存在Adapter BLOCK",entry(card,v2,"NOPE")==1))
tests.append(("FAIL但exit0 BLOCK",not run_gate(fake("f1.py",f"import json;print(json.dumps({{'gate':'f1','status':'FAIL','checks':{{'x':1}},'input_sha256':'{h}'}}))"),"f1",v2)))
tests.append(("伪造PASS错hash BLOCK",not run_gate(fake("f2.py","import json;print(json.dumps({'gate':'f2','status':'PASS','checks':{'x':1},'input_sha256':'bad'}))"),"f2",v2)))
tests.append(("空JSON BLOCK",not run_gate(fake("f3.py","print('{}')"),"f3",v2)))
tests.append(("错gate名 BLOCK",not run_gate(fake("f4.py",f"import json;print(json.dumps({{'gate':'wrong','status':'PASS','checks':{{'x':1}},'input_sha256':'{h}'}}))"),"f4",v2)))
tests.append(("缺checks BLOCK",not run_gate(fake("f5.py",f"import json;print(json.dumps({{'gate':'f5','status':'PASS','input_sha256':'{h}'}}))"),"f5",v2)))
tests.append(("非JSON BLOCK",not run_gate(fake("f6.py","print('PASS')"),"f6",v2)))
# asset negatives
def card_variant(mut):
    d=json.loads(pathlib.Path(card).read_text()); mut(d)
    p=tmp/"c.json"; p.write_text(json.dumps(d,ensure_ascii=False)); return str(p)
tests.append(("assets空BLOCK",entry(card_variant(lambda d:d.update(assets=[])),v2)==1))
tests.append(("level错误BLOCK",entry(card_variant(lambda d:d["assets"][0].update(level="L9")),v2)==1))
tests.append(("type错误BLOCK",entry(card_variant(lambda d:d["assets"][0].update(type="prop")),v2)==1))
tests.append(("重复映射BLOCK",entry(card_variant(lambda d:d["assets"].append(dict(d["assets"][0]))),v2)==1))
slash=tmp/"s.md"; slash.write_text("AST-CHAR-阿智/巴蒂")
tests.append(("斜线旧写法BLOCK",entry(str(slash),v2)==1))

# R06.6 strict schema negatives (correct hash, forged PASS)
def fake_gate(name,checks,gate="universal_gate"):
    body=f"import json;print(json.dumps({{'gate':'{gate}','status':'PASS','checks':{checks!r},'input_sha256':'{h}'}}))"
    return fake(name,body)
tests.append(("正确hash伪造PASS空洞checks BLOCK",not run_gate(fake_gate("g1.py",{"x":1}),"universal_gate",v2)))
tests.append(("缺必需检查项 BLOCK",not run_gate(fake_gate("g2.py",{"asset_auth":True}),"universal_gate",v2)))
tests.append(("检查false BLOCK",not run_gate(fake_gate("g3.py",{"asset_auth":False,"fails":[]}),"universal_gate",v2)))
tests.append(("类型错误 BLOCK",not run_gate(fake_gate("g4.py",{"asset_auth":"yes","fails":[]}),"universal_gate",v2)))
tests.append(("未知检查项 BLOCK",not run_gate(fake_gate("g5.py",{"asset_auth":True,"fails":[],"extra":1}),"universal_gate",v2)))
tests.append(("H3证据words假 BLOCK",not run_gate(fake_gate("g6.py",{"six_part":True,"words":10,"fails":[]},gate="adapter_gate_h3"),"adapter_gate_h3",v2)))
# asset format negatives
for label,suffix in [("大小写错误"," AST-CHAR-azhi"),("尾缀异常"," AST-CHAR-AZHI2"),("未知格式"," AST-UNKNOWN-XXX")]:
    ep=tmp/"e.txt"; ep.write_text(pathlib.Path(v2).read_text()+suffix)
    tests.append((label+" BLOCK",entry(card,str(ep))==1))
for n,ok in tests: print(n,"PASS" if ok else "FAIL")
sys.exit(0 if all(ok for _,ok in tests) else 1)
