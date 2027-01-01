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
    if not isinstance(res.get("checks"),dict) or not res["checks"]: print("BLOCKED: checks缺失"); return False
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
