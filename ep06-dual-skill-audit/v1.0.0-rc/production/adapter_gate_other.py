#!/usr/bin/env python3
"""占位程序: OTHER Adapter未实现, 明确BLOCK, 不冒充适配器能力."""
import json,sys
print(json.dumps({"gate":"adapter_gate_other","status":"FAIL","checks":{"implemented":False},"input_sha256":""}))
sys.exit(1)
