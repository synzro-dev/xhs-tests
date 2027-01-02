"""身份校验真实工程测试（在 Blender 后台运行）。
从真实 .blend 读取 PersonA/PersonB 的 identity_freeze 自定义属性与坐标，
实际移动 PersonA 后保存副本、重新打开校验（位置变化不报警）；
再故意篡改 PersonA 不可变属性 body_color，保存副本、重新打开校验（必须报警并指出人物与属性）。
边界：事后校验+报警，不是强制冻结，不能阻止修改发生。
用法: blender -b <room_demo_v4.blend> --python identity_real_test.py -- <out_dir>
"""
import bpy, json, os, sys

OUT = sys.argv[sys.argv.index("--") + 1]
os.makedirs(OUT, exist_ok=True)
IMMUTABLE_KEYS = ["body_color", "height_m", "marker"]

def snapshot():
    data = {}
    for pid in ("PersonA", "PersonB"):
        o = bpy.data.objects[pid]
        ident = json.loads(o["identity_freeze"])
        # 交叉核对：躯干材质实际颜色 vs 身份记录 body_color
        torso = bpy.data.objects.get(pid + "_torso")
        mat_color = None
        if torso and torso.data.materials:
            bsdf = torso.data.materials[0].node_tree.nodes["Principled BSDF"]
            mat_color = [round(c, 4) for c in bsdf.inputs["Base Color"].default_value[:3]]
        data[pid] = {
            "location": [round(c, 4) for c in o.location],
            "immutable": ident["immutable"],
            "mutable": ident.get("mutable", []),
            "torso_material_color": mat_color,
        }
    return data

def check(before, after):
    alarms = []
    for pid, b in before.items():
        a = after.get(pid)
        if a is None:
            alarms.append(f"ALARM {pid}: 人物消失")
            continue
        for k in IMMUTABLE_KEYS:
            if b["immutable"].get(k) != a["immutable"].get(k):
                alarms.append(
                    f"ALARM {pid}.{k}: {b['immutable'].get(k)} -> {a['immutable'].get(k)} 不可变属性被改")
    return alarms

log = []
def say(s):
    print(s); log.append(s)

# 1) 修改前真实数据
before = snapshot()
say("BEFORE " + json.dumps(before, ensure_ascii=False))

# 2) 实际移动 PersonA（+0.6 x, -0.4 y），PersonB 不动，保存副本
a = bpy.data.objects["PersonA"]
a.location.x += 0.6
a.location.y -= 0.4
moved_path = os.path.join(OUT, "identity_test_moved.blend")
bpy.ops.wm.save_as_mainfile(filepath=moved_path)
say(f"MOVED PersonA -> {[round(c,4) for c in a.location]} saved {moved_path}")

# 3) 重新打开副本再读（证明数据来自工程文件，非内存模拟）
bpy.ops.wm.open_mainfile(filepath=moved_path)
after_move = snapshot()
say("AFTER_MOVE " + json.dumps(after_move, ensure_ascii=False))
assert after_move["PersonA"]["location"] != before["PersonA"]["location"], "A位置未变，测试无效"
assert after_move["PersonB"]["location"] == before["PersonB"]["location"], "B被误动"
alarms1 = check(before, after_move)
say("CASE normal_move: " + ("; ".join(alarms1) if alarms1 else "PASS 无报警（位置变化不触发身份报警）"))
assert not alarms1, "正常移动误报警"

# 4) 负向：故意篡改 PersonA 不可变属性 body_color（身份记录与材质同步改，模拟真实换人式改动）
o = bpy.data.objects["PersonA"]
ident = json.loads(o["identity_freeze"])
ident["immutable"]["body_color"] = [0.1, 0.8, 0.1]
o["identity_freeze"] = json.dumps(ident, ensure_ascii=False)
torso = bpy.data.objects["PersonA_torso"]
bsdf = torso.data.materials[0].node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.1, 0.8, 0.1, 1)
tampered_path = os.path.join(OUT, "identity_test_tampered.blend")
bpy.ops.wm.save_as_mainfile(filepath=tampered_path)
say(f"TAMPERED PersonA.immutable.body_color -> [0.1,0.8,0.1] saved {tampered_path}")

bpy.ops.wm.open_mainfile(filepath=tampered_path)
after_tamper = snapshot()
say("AFTER_TAMPER " + json.dumps(after_tamper, ensure_ascii=False))
alarms2 = check(before, after_tamper)
say("CASE tampered: " + ("; ".join(alarms2) if alarms2 else "NO ALARM 校验失效"))
assert any("PersonA.body_color" in x for x in alarms2), "篡改未准确报警"
assert not any("PersonB" in x for x in alarms2), "B误报警"
say("IDENTITY_REAL_TEST PASS normal_no_alarm + tamper_alarm(PersonA.body_color)")

with open(os.path.join(OUT, "identity_real_test.log"), "w", encoding="utf-8") as f:
    f.write("\n".join(log) + "\n")
