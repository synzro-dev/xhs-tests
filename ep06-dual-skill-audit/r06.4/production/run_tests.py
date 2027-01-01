#!/usr/bin/env python3
import pathlib,subprocess,sys,json,tempfile
here=pathlib.Path(__file__).parent; root=here.parent
card=str(here/"shot_card_structured.json")
v2=str(root/"compile-evidence/04-H3六段式输出-S03-重编译v2.txt")
old=str(root/"compile-evidence/02-H3六段式输出-S03.txt")
def entry(c,o,a="H3"):
    r=subprocess.run([sys.executable,str(here/"generate_entry.py"),c,o,a],capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip().splitlines()[-1]
tests=[]
tests.append(("H3 PASS入队",entry(card,v2,"H3")[0]==0))
tests.append(("H3 FAIL旧输出BLOCK",entry(card,old,"H3")[0]==1))
tests.append(("非H3已实现PASS",entry(card,v2,"OTHER")[0]==0))
tests.append(("非H3不存在BLOCK",entry(card,v2,"NOPE")[0]==1))
tests.append(("非H3未实现BLOCK",entry(card,v2,"STUB")[0]==1))
tests.append(("Universal FAIL BLOCK",entry(card,old,"OTHER")[0]==1))
# negative asset tests via temp files
tmp=pathlib.Path(tempfile.mkdtemp())
slash=tmp/"slash.md"; slash.write_text("资产 AST-CHAR-阿智/巴蒂/守卫")
tests.append(("斜线旧写法BLOCK",entry(str(slash),v2)[0]==1))
bad=json.loads(pathlib.Path(card).read_text()); bad["assets"][0]["registered_id"]="AST-CHAR-WRONG"
bp=tmp/"bad.json"; bp.write_text(json.dumps(bad,ensure_ascii=False))
tests.append(("错误ID BLOCK",entry(str(bp),v2)[0]==1))
extra=tmp/"extra.txt"; extra.write_text(pathlib.Path(v2).read_text()+" AST-PROP-UNAUTH")
tests.append(("未授权新增BLOCK",entry(card,str(extra))[0]==1))
miss=json.loads(pathlib.Path(card).read_text()); miss["assets"]=miss["assets"][:-1]
mp=tmp/"miss.json"; mp.write_text(json.dumps(miss,ensure_ascii=False))
tests.append(("遗漏授权/新增BLOCK",entry(str(mp),v2)[0]==1))
for n,ok in tests: print(n,"PASS" if ok else "FAIL")
print("异常/无结果: generate_entry run()捕获异常与空输出均BLOCK(代码路径)")
sys.exit(0 if all(ok for _,ok in tests) else 1)
