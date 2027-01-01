#!/usr/bin/env python3
"""NOT_INTEGRATED演示队列. 结构化Gate协议: JSON+gate名+status严格PASS+checks+输入hash绑定."""
import hashlib,json,subprocess,sys,pathlib
here=pathlib.Path(__file__).parent
def run_gate(cmd,expected_gate,input_path):
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
    except Exception as e:
        print("BLOCKED: gate异常",e); return False
    if r.returncode!=0:
        print("BLOCKED: gate非零退出",r.stdout.strip()); return False
    try: res=json.loads(r.stdout.strip().splitlines()[-1])
    except Exception:
        print("BLOCKED: gate结果非JSON",r.stdout.strip()[:200]); return False
    h=hashlib.sha256(pathlib.Path(input_path).read_bytes()).hexdigest()
    if res.get("gate")!=expected_gate: print("BLOCKED: gate名称错误",res.get("gate")); return False
    if res.get("status")!="PASS": print("BLOCKED: status非PASS",res.get("status")); return False
    schemas={"universal_gate":{"asset_auth":bool,"fails":list},"adapter_gate_h3":{"six_part":bool,"words":int,"fails":list}}
    schema=schemas.get(expected_gate)
    checks=res.get("checks")
    if schema is None: print("BLOCKED: 未定义gate schema"); return False
    if not isinstance(checks,dict) or set(checks.keys())!=set(schema.keys()):
        print("BLOCKED: 必需检查项缺失或未知检查项",checks); return False
    for k,typ in schema.items():
        if not isinstance(checks[k],typ) or (typ is int and isinstance(checks[k],bool)):
            print("BLOCKED: 检查项类型错误",k); return False
    if checks.get("fails"): print("BLOCKED: fails非空",checks["fails"]); return False
    if expected_gate=="universal_gate" and checks["asset_auth"] is not True:
        print("BLOCKED: asset_auth非true"); return False
    if expected_gate=="adapter_gate_h3" and (checks["six_part"] is not True or not 350<=checks["words"]<=500):
        print("BLOCKED: H3检查证据不成立",checks); return False
    if res.get("input_sha256")!=h: print("BLOCKED: 输入证据绑定错误"); return False
    print(f"{expected_gate} PASS (structured)"); return True
def main(card,out,adapter="H3"):
    print("STATUS: NOT_INTEGRATED")
    if not run_gate([sys.executable,str(here/"universal_gate.py"),card,out,str(here/"asset_registry.json")],"universal_gate",out):
        return 1
    reg=json.loads((here/"adapter_registry.json").read_text())["adapters"]
    e=next((a for a in reg if a["name"]==adapter),None)
    if not e or not e.get("enabled") or not e.get("implemented"):
        print(f"BLOCKED: Adapter {adapter} 未注册/未实现"); return 1
    gate=here/e["gate"]
    if not gate.exists(): print("BLOCKED: gate文件不存在"); return 1
    if not run_gate([sys.executable,str(gate),out],gate.stem,out): return 1
    print("QUEUED: 测试队列"); return 0
if __name__=="__main__":
    sys.exit(main(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else "H3"))
