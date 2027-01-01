#!/usr/bin/env python3
"""生成前门禁执行器 fail-closed: 任一P0失败 exit 1, 生成入口必须检查退出码.
与结构编译验证器(verify_compile.py)分开; 成片QC另行判定."""
import pathlib,re,sys
def check(path):
    t=pathlib.Path(path).read_text(); fails=[]
    secs=["subject_definitions:","summary:","retention_analysis:","detailed_description:","overall_soundscape:","non_diegetic_music:"]
    idx=[t.find(s) for s in secs]
    if not(idx==sorted(idx) and all(i>=0 for i in idx)): fails.append("P0六段顺序")
    det=t[idx[3]:idx[4]] if all(i>=0 for i in idx) else ""
    w=len(re.findall(r"[A-Za-z']+",det))
    if not 350<=w<=500: fails.append(f"P0词数{w}")
    if re.findall(r"<d>\[Chinese\](.*?)</d>",t)!=["通融一下？","不行。","鸡蛋，活的。"]: fails.append("P0台词逐字")
    for aid in ["AST-CHAR-AZHI","AST-CHAR-BATI","AST-CHAR-GUARD","AST-PROP-BASKET","AST-ANIMAL-HEN"]:
        if aid not in t: fails.append(f"P0资产ID缺失{aid}")
    subj=t.split("summary:")[0]
    if not re.search(r"Subject \d+ \[AST-CHAR-GUARD\]",subj): fails.append("P0守卫非独立主体")
    if "city gate, market street and guard" in subj: fails.append("P0主体打包")
    if re.search(r"push\w* the basket[^.]*both hands",t): fails.append("P0双手推篮与持矛矛盾")
    if "VOICE_LOCK" not in t: fails.append("P0 VOICE_LOCK")
    if "non_diegetic_music: N/A" not in t: fails.append("P0 music字段")
    return fails
if __name__=="__main__":
    f=check(sys.argv[1])
    print("GATE FAIL:",f) if f else print("GATE PASS")
    sys.exit(1 if f else 0)
