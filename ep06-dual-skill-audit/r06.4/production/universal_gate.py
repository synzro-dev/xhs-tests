#!/usr/bin/env python3
"""Universal Pre-generation Gate v2: 结构化源卡逐项解析, 注册表存在≠镜头授权."""
import json,pathlib,re,sys
def check(card_path,out_path,registry_path):
    raw=pathlib.Path(card_path).read_text(); out=pathlib.Path(out_path).read_text()
    reg={a["id"]:a for a in json.loads(pathlib.Path(registry_path).read_text())["assets"]}
    fails=[]
    if "/" in raw and "AST-" in raw and not raw.strip().startswith("{"):
        return ["斜线拼接资产ID旧写法已废除"]
    try: card=json.loads(raw)
    except Exception: return ["源卡非结构化JSON"]
    authorized=set(); seen_src=set(); seen_reg=set()
    for item in card.get("assets",[]):
        for k in ("source_id","registered_id","type","level"):
            if k not in item: fails.append(f"字段缺失{k}:{item}")
        sid,rid=item.get("source_id"),item.get("registered_id")
        if sid in seen_src: fails.append(f"重复映射源{sid}")
        if rid in seen_reg: fails.append(f"重复映射注册{rid}")
        seen_src.add(sid); seen_reg.add(rid); authorized.add(rid)
        if rid not in reg: fails.append(f"未映射/未注册{rid}")
        elif reg[rid]["source_id"]!=sid: fails.append(f"ID变更或错映射{sid}->{rid}")
        elif reg[rid]["type"]!=item.get("type"): fails.append(f"类型错误{rid}")
        if rid not in out: fails.append(f"输出遗漏资产{rid}")
    for oid in set(re.findall(r"AST-[A-Z]+-[A-Z]+",out)):
        if oid not in authorized: fails.append(f"未授权新增资产{oid}(注册表存在≠镜头授权)")
    subj=out.split("summary:")[0]
    if "city gate, market street and guard" in subj: fails.append("主体打包")
    if re.search(r"push\w* the basket[^.]*both hands",out): fails.append("双手推篮与持矛矛盾")
    return fails
if __name__=="__main__":
    f=check(sys.argv[1],sys.argv[2],sys.argv[3]); print("UNIVERSAL GATE",f or "PASS"); sys.exit(1 if f else 0)
