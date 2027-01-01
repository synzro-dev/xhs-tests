#!/usr/bin/env python3
import json,pathlib,re,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from gate_protocol import emit
def check(card_path,out_path,registry_path):
    raw=pathlib.Path(card_path).read_text(); out=pathlib.Path(out_path).read_text()
    reg={a["id"]:a for a in json.loads(pathlib.Path(registry_path).read_text())["assets"]}
    fails=[]
    if not raw.strip().startswith("{"): return ["源卡非结构化JSON/斜线旧写法"]
    try: card=json.loads(raw)
    except Exception: return ["源卡JSON无法解析"]
    assets=card.get("assets")
    if not assets: return ["assets不存在或为空"]
    authorized=set(); seen=set()
    for item in assets:
        if set(item.keys())!={"source_id","registered_id","type","level"}:
            fails.append(f"schema字段错误{item}"); continue
        sid,rid=item["source_id"],item["registered_id"]
        if rid in seen: fails.append(f"重复映射{rid}")
        seen.add(rid); authorized.add(rid)
        if rid not in reg: fails.append(f"未注册{rid}"); continue
        r=reg[rid]
        if r["source_id"]!=sid: fails.append(f"source_id不一致{sid}")
        if r["type"]!=item["type"]: fails.append(f"type错误{rid}")
        if r["level"]!=item["level"]: fails.append(f"level错误{rid}")
    refs=set(re.findall(r"AST-[A-Z]+-[A-Z]+",out))
    for oid in refs-authorized: fails.append(f"未授权新增{oid}")
    for rid in authorized-refs: fails.append(f"输出遗漏{rid}")
    if "city gate, market street and guard" in out.split("summary:")[0]: fails.append("主体打包")
    if re.search(r"push\w* the basket[^.]*both hands",out): fails.append("双手推篮矛盾")
    return fails
if __name__=="__main__":
    f=check(sys.argv[1],sys.argv[2],sys.argv[3])
    emit("universal_gate","PASS" if not f else "FAIL",{"asset_auth":not f,"fails":f},sys.argv[2])
    sys.exit(0 if not f else 1)
