#!/usr/bin/env python3
import json,pathlib,shutil,subprocess,sys,tempfile
here=pathlib.Path(__file__).parent; root=here.parent
card=here/"shot_card_structured.json"; v2=root/"compile-evidence/04-H3六段式输出-S03-重编译v2.txt"
tmp=pathlib.Path(tempfile.mkdtemp())
results=[]
def entry(c,o,a="H3",cwd=None):
    cmd=[sys.executable,str((cwd or here)/"generate_entry.py"),str(c),str(o),a]
    r=subprocess.run(cmd,capture_output=True,text=True)
    print("CMD"," ".join(cmd),"EXIT",r.returncode); print((r.stdout+r.stderr).strip())
    return r.returncode
def T(name,cond): results.append((name,cond)); print("ASSERT",name,"PASS" if cond else "FAIL")
T("正常H3入队",entry(card,v2)==0)
# forged six_part: text without six sections but gate would fail; entry independent also blocks via old/bad text
bad=tmp/"bad.txt"; bad.write_text("AST-CHAR-AZHI AST-CHAR-BATI AST-CHAR-GUARD AST-PROP-BASKET AST-PROP-SPEAR AST-ANIMAL-HEN AST-SCENE-GATE short")
T("无六段文本BLOCK",entry(card,bad)==1)
# unauthorized asset + legal mixed, lowercase prefix
mix=tmp/"mix.txt"; mix.write_text(v2.read_text()+" ast-char-azhi")
T("合法+小写前缀BLOCK",entry(card,mix)==1)
mix2=tmp/"mix2.txt"; mix2.write_text(v2.read_text()+" AST-PROP-UNAUTH")
T("合法+未授权BLOCK",entry(card,mix2)==1)
# category cross: card+registry both wrong type
prod2=tmp/"prod"; shutil.copytree(here,prod2)
reg=json.loads((prod2/"asset_registry.json").read_text())
for a in reg["assets"]:
    if a["id"]=="AST-CHAR-AZHI": a["type"]="prop"
(prod2/"asset_registry.json").write_text(json.dumps(reg,ensure_ascii=False))
c2=json.loads(card.read_text())
for a in c2["assets"]:
    if a["registered_id"]=="AST-CHAR-AZHI": a["type"]="prop"
cp=tmp/"card2.json"; cp.write_text(json.dumps(c2,ensure_ascii=False))
T("源卡注册表同错类别BLOCK",entry(cp,v2,cwd=prod2)==1)
# gate replacement identity
prod3=tmp/"prod3"; shutil.copytree(here,prod3)
(prod3/"adapter_gate_h3.py").write_text((prod3/"adapter_gate_h3.py").read_text()+"\n# tamper\n")
T("替换Gate程序身份BLOCK",entry(card,v2,cwd=prod3)==1)
# modified card/output old bindings: entry recomputes, gate emits new bindings; tamper registry after? simulate stale by modifying output asset
mod=tmp/"mod.txt"; mod.write_text(v2.read_text().replace("AST-ANIMAL-HEN","AST-ANIMAL-CAT"))
T("修改输出资产BLOCK",entry(card,mod)==1)
print("SUMMARY",sum(ok for _,ok in results),"/",len(results))
sys.exit(0 if all(ok for _,ok in results) else 1)
