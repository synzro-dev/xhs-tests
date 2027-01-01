#!/usr/bin/env python3
"""生成入口演示队列. 状态: NOT_INTEGRATED(未接入真实工作站, 不得批准正式批量生成).
Adapter fail-closed: 未注册/未实现/异常/无结果一律BLOCK."""
import json,subprocess,sys,pathlib
here=pathlib.Path(__file__).parent
def run(cmd):
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
    except Exception as e:
        print("BLOCKED: gate执行异常",e); return 1
    print((r.stdout+r.stderr).strip())
    if not (r.stdout+r.stderr).strip():
        print("BLOCKED: 无门禁结果"); return 1
    return r.returncode
def main(card,out,adapter="H3"):
    print("STATUS: NOT_INTEGRATED 演示队列")
    if run([sys.executable,str(here/"universal_gate.py"),card,out,str(here/"asset_registry.json")])!=0:
        print("BLOCKED: universal gate fail"); return 1
    reg=json.loads((here/"adapter_registry.json").read_text())["adapters"]
    entry=next((a for a in reg if a["name"]==adapter),None)
    if not entry or not entry.get("enabled") or not entry.get("implemented"):
        print(f"BLOCKED: Adapter {adapter} 未注册/未启用/未实现"); return 1
    gate=here/entry["gate"]
    if not gate.exists():
        print(f"BLOCKED: Adapter gate不存在{gate.name}"); return 1
    if run([sys.executable,str(gate),out])!=0:
        print("BLOCKED: adapter gate fail"); return 1
    print("QUEUED: 测试队列(非真实生产)"); return 0
if __name__=="__main__":
    sys.exit(main(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else "H3"))
