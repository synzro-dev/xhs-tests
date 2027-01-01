#!/usr/bin/env python3
"""外部可信启动器(最小机制): 生产部署时本文件与trusted_config.json置于Skill包外只读区,
启动前验证generate_entry.py SHA, 不匹配在执行Gate前BLOCK. 当前未部署到工作站: NOT_INTEGRATED."""
import hashlib,json,pathlib,subprocess,sys
here=pathlib.Path(__file__).parent
cfg=json.loads((here/"trusted_config.json").read_text())
entry=pathlib.Path(sys.argv[1])
actual=hashlib.sha256(entry.read_bytes()).hexdigest()
if actual!=cfg["generate_entry_sha256"]:
    print("BLOCKED: 入口SHA与外部固定值不匹配"); sys.exit(1)
print("LAUNCHER: 入口身份验证通过")
sys.exit(subprocess.run([sys.executable,str(entry)]+sys.argv[2:]).returncode)
