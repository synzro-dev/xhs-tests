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
    if set(card.keys())!={"shot","assets"}: return ["顶层schema错误"]
    assets=card.get("assets")
    if not isinstance(assets,list) or not assets: return ["assets不存在或为空"]
    authorized=set(); seen=set()
    for item in assets:
        if set(item.keys())!={"source_id","registered_id","type","level"}:
            fails.append(f"schema字段错误{item}"); continue
        sid,rid=item["source_id"],item["registered_id"]
        if not all(isinstance(item[k],str) for k in item): fails.append(f"字段类型错误{item}"); continue
        if item["type"] not in ("character","prop","animal","scene"): fails.append(f"type枚举错误{rid}")
        cat={"CHAR":"character","PROP":"prop","ANIMAL":"animal","SCENE":"scene"}
        m=re.match(r"AST-(CHAR|PROP|ANIMAL|SCENE)-",rid)
        if m and cat[m.group(1)]!=item["type"]: fails.append(f"类别与type交叉错误{rid}")
        if rid in reg:
            rm=re.match(r"AST-(CHAR|PROP|ANIMAL|SCENE)-",rid)
            if rm and cat[rm.group(1)]!=reg[rid]["type"]: fails.append(f"注册表类别交叉错误{rid}")
        if item["level"] not in ("L1","L2","L3"): fails.append(f"level枚举错误{rid}")
        if not re.fullmatch(r"AST-(CHAR|PROP|ANIMAL|SCENE)-[A-Z]+",rid): fails.append(f"registered_id格式错误{rid}")
        if rid in seen: fails.append(f"重复映射{rid}")
        seen.add(rid); authorized.add(rid)
        if rid not in reg: fails.append(f"未注册{rid}"); continue
        r=reg[rid]
        if r["source_id"]!=sid: fails.append(f"source_id不一致{sid}")
        if r["type"]!=item["type"]: fails.append(f"type错误{rid}")
        if r["level"]!=item["level"]: fails.append(f"level错误{rid}")
    raw_refs=re.findall(r"AST-[A-Za-z0-9_-]+",out,flags=re.I)
    refs=set()
    for r in raw_refs:
        if not re.fullmatch(r"AST-(CHAR|PROP|ANIMAL|SCENE)-[A-Z]+",r):
            fails.append(f"疑似资产ID格式异常{r}")
        else: refs.add(r)
    for oid in refs-authorized: fails.append(f"未授权新增{oid}")
    for rid in authorized-refs: fails.append(f"输出遗漏{rid}")
    if "city gate, market street and guard" in out.split("summary:")[0]: fails.append("主体打包")
    if re.search(r"push\w* the basket[^.]*both hands",out): fails.append("双手推篮矛盾")
    return fails
if __name__=="__main__":
    f=check(sys.argv[1],sys.argv[2],sys.argv[3])
    from gate_protocol import sha
    emit("universal_gate","PASS" if not f else "FAIL",{"asset_auth":not f,"fails":f},
         {"card":sha(sys.argv[1]),"registry":sha(sys.argv[3]),"output":sha(sys.argv[2])})
    sys.exit(0 if not f else 1)
