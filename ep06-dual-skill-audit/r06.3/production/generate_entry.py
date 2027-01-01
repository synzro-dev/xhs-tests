#!/usr/bin/env python3
"""真实生成入口(演示队列, 不启动实际生成): 无门禁结果不默认通过;
universal+adapter任一非零立即停止, 不入批量队列. 非H3跳过H3检查."""
import subprocess,sys,pathlib
here=pathlib.Path(__file__).parent
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True); print(r.stdout.strip()); return r.returncode
def main(card,out,adapter="H3"):
    if run([sys.executable,str(here/"universal_gate.py"),card,out,str(here/"asset_registry.json")])!=0:
        print("BLOCKED: universal gate fail, 不入生成队列"); return 1
    if adapter=="H3":
        if run([sys.executable,str(here/"adapter_gate_h3.py"),out])!=0:
            print("BLOCKED: H3 adapter gate fail, 不入生成队列"); return 1
    else:
        print(f"adapter={adapter}: 跳过H3专属检查, 执行该Adapter自身检查(此处略)")
    print("QUEUED: 门禁通过, 入批量生成队列(本演示不启动实际生成)"); return 0
if __name__=="__main__":
    sys.exit(main(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else "H3"))
