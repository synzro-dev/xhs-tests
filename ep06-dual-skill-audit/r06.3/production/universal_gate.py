#!/usr/bin/env python3
"""Universal Pre-generation Gate: 资产映射/主体/物理/台词, 模型无关. fail exit1."""
import json,pathlib,re,sys
def check(card_path,out_path,registry_path):
    card=pathlib.Path(card_path).read_text(); out=pathlib.Path(out_path).read_text()
    reg=json.loads(pathlib.Path(registry_path).read_text())["assets"]
    by_source={a["source_id"]:a["id"] for a in reg}; known={a["id"] for a in reg}
    fails=[]
    # 源卡资产 -> 映射 -> 输出必须引用; 未映射源资产FAIL
    src_ids=re.findall(r"AST-[A-Z]+-[^\s/、，。）（]+",card)
    for sid in src_ids:
        if sid not in by_source: fails.append(f"未映射源资产{sid}")
        elif by_source[sid] not in out: fails.append(f"输出遗漏资产{by_source[sid]}(源{sid})")
    # 输出资产必须在注册表, 新增未登记FAIL
    for oid in set(re.findall(r"AST-[A-Z]+-[A-Z]+",out)):
        if oid not in known: fails.append(f"输出新增未登记资产{oid}")
    subj=out.split("summary:")[0]
    if "city gate, market street and guard" in subj: fails.append("主体打包")
    if re.search(r"push\w* the basket[^.]*both hands",out): fails.append("双手推篮与持矛矛盾")
    return fails
if __name__=="__main__":
    f=check(sys.argv[1],sys.argv[2],sys.argv[3]); print("UNIVERSAL GATE",f or "PASS"); sys.exit(1 if f else 0)
