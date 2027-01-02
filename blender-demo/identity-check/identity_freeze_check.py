#!/usr/bin/env python3
"""身份冻结属性校验：修改前后对比不可变属性，意外变化报警。
边界：这是事后校验+报警，不是强制冻结——不能阻止修改发生，
只能在修改后发现并报警。不得宣称具备强制冻结能力。"""
import json, sys

IMMUTABLE_KEYS = ["body_color", "height_m", "marker"]  # 本演示占位人物口径
# 真实人物口径（实验版02）：脸型五官/标志痣/发型发色/体型/年龄感/声线，改=换人须重新确认

def check(before: dict, after: dict) -> list:
    alarms = []
    for pid, b in before.items():
        a = after.get(pid)
        if a is None:
            alarms.append(f"ALARM {pid}: 人物消失")
            continue
        for k in IMMUTABLE_KEYS:
            if b["immutable"].get(k) != a["immutable"].get(k):
                alarms.append(f"ALARM {pid}.{k}: {b['immutable'].get(k)} -> {a['immutable'].get(k)} 不可变属性被改")
    return alarms

BASE = {
 "PersonA": {"immutable": {"body_color": [0.75,0.18,0.15], "height_m": 1.72, "marker": "red top"}},
 "PersonB": {"immutable": {"body_color": [0.15,0.30,0.70], "height_m": 1.72, "marker": "blue top"}},
}

if __name__ == "__main__":
    # 实跑1 正常：A位置变化（可变项），身份不变
    normal = json.loads(json.dumps(BASE))
    print("CASE normal (position change only):", check(BASE, normal) or "PASS 无报警")
    # 实跑2 故意篡改：A体色被改
    tampered = json.loads(json.dumps(BASE))
    tampered["PersonA"]["immutable"]["body_color"] = [0.1,0.8,0.1]
    r = check(BASE, tampered)
    print("CASE tampered:", r)
    assert r, "篡改未报警=校验失效"
    print("SELFTEST PASS")
