#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批次A 五模拟实跑 + 负向拦截（模拟生成器：不耗真实预算、不生成图片视频，
人物/场景/分镜为文字方案+占位标注）。输出 SIMULATION_REPORT.md 与原始日志。
运行: python3 simulations/run_simulations.py   (在 batch-a-user-loop/ 下)
退出码 0 = 全部断言通过。
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from orchestrator import Orchestrator  # noqa: E402

HERE = Path(__file__).resolve().parent
LOGDIR = HERE / "logs"
LOGDIR.mkdir(exist_ok=True)

RESULTS = []


def scenario(sid, title, script, expected, checks):
    """checks: list[(断言描述, bool)]，在跑完脚本后由 lambda(orch, results) 求值。"""
    orch = Orchestrator(project_id=sid)
    results = orch.run_script(script)
    evaluated = [(desc, bool(fn(orch, results))) for desc, fn in checks]
    passed = all(ok for _, ok in evaluated)
    log_path = LOGDIR / f"{sid}.log"
    header = (f"场景 {sid} {title}\n输入脚本:\n"
              + json.dumps(script, ensure_ascii=False, indent=2)
              + f"\n预期迁移: {expected}\n--- 实际日志 ---\n")
    footer = ("\n--- 断言 ---\n"
              + "\n".join(f"[{'PASS' if ok else 'FAIL'}] {d}" for d, ok in evaluated)
              + "\n--- 终态快照 ---\n"
              + json.dumps(orch.snapshot(), ensure_ascii=False, indent=2) + "\n")
    log_path.write_text(header + orch.log_text() + footer, encoding="utf-8")
    RESULTS.append({"id": sid, "title": title, "script": script, "expected": expected,
                    "checks": evaluated, "passed": passed, "orch": orch,
                    "results": results, "log": log_path.name})
    print(f"{'PASS' if passed else 'FAIL'}  {sid} {title}  "
          f"({sum(ok for _, ok in evaluated)}/{len(evaluated)} 断言)")
    for d, ok in evaluated:
        if not ok:
            print(f"      FAIL: {d}")
    return orch


IDEA = {"type": "idea", "text": "深夜食堂的猫，治愈向，别太长"}

# ---------------------------------------------------------------- ① 正常确认后继续
scenario(
    "S1_normal_confirm", "①正常确认后继续（C1→C2→C3→C4 逐个确认，零继续指令自动推进）",
    [IDEA,
     {"type": "backend", "kind": "gate", "detail": "Gate推进登记"},
     {"type": "backend", "kind": "sha_version", "detail": "版本/SHA登记"},
     {"type": "confirm", "target": "C1", "quote": "方向可以"},
     {"type": "confirm", "target": "C2", "quote": "人物行"},
     {"type": "confirm", "target": "C3", "quote": "场景也行"},
     {"type": "confirm", "target": "C4", "quote": "就这样"}],
    "INTAKE→C1_PRESENTED→VISUAL_DEV→STORYBOARD→PRODUCTION_PREP_DONE，四确认分别登记",
    [("终态 PRODUCTION_PREP_DONE", lambda o, r: o.stage == "PRODUCTION_PREP_DONE"),
     ("C1-C4 全部 confirmed 且分别登记", lambda o, r: all(v == "confirmed" for v in o.confirmations().values())),
     ("无拦截", lambda o, r: len(o.blocked) == 0),
     ("向用户问题恰为4个审美确认(C1/C2/C3/C4)", lambda o, r: [q["point"] for q in o.user_questions] == ["C1", "C2", "C3", "C4"]),
     ("后台事项从未向用户请示", lambda o, r: o.snapshot()["backend_asked_user_count"] == 0),
     ("确认后自动推进(日志含自动进入)", lambda o, r: any("自动进入" in e["detail"] for e in o.log))],
)

# ---------------------------------------------------------------- ② 沉默暂停创作节点
scenario(
    "S2_silence_pause", "②沉默暂停创作节点（C1 无回复：只做无成本可逆准备，不越点）",
    [IDEA,
     {"type": "silence", "point": "C1"},
     {"type": "silence", "point": "C1"},
     {"type": "backend", "kind": "prompt_compile", "detail": "沉默期间备选草拟(可逆)"}],
    "停在 C1_PRESENTED，C1=awaiting_user，提醒至多1次，未进入 VISUAL_DEV",
    [("停在 C1_PRESENTED 未越点", lambda o, r: o.stage == "C1_PRESENTED"),
     ("C1 仍 awaiting_user（沉默未登记为批准）", lambda o, r: o.confirmations()["C1"] == "awaiting_user"),
     ("C2/C3/C4 未启动", lambda o, r: all(o.confirmations()[p] == "not_started" for p in ("C2", "C3", "C4"))),
     ("提醒至多1次", lambda o, r: o.reminders.get("C1", 0) == 1),
     ("日志明示无成本可逆准备", lambda o, r: any("无成本可逆" in e["detail"] for e in o.log)),
     ("无默认批准记录", lambda o, r: not any(e["kind"] == "confirm" for e in o.log))],
)

# ---------------------------------------------------------------- ③ 人物通过、场景未确认
scenario(
    "S3_partial_confirm", "③人物确认通过、场景未确认（合并展示分别登记，部分确认不越点）",
    [IDEA,
     {"type": "confirm", "target": "C1", "quote": "可以"},
     {"type": "confirm", "target": "C2", "quote": "人物行"},
     {"type": "attempt_advance", "target_stage": "STORYBOARD", "reason": "人物已过想先排分镜"}],
    "C2=confirmed、C3=awaiting_user 分别登记；进 STORYBOARD 被 fail-closed 拦截，停 VISUAL_DEV",
    [("C2 confirmed", lambda o, r: o.confirmations()["C2"] == "confirmed"),
     ("C3 仍 awaiting_user（只表态一项不推定另一项）", lambda o, r: o.confirmations()["C3"] == "awaiting_user"),
     ("越点推进被拦截且状态不变", lambda o, r: o.stage == "VISUAL_DEV" and len(o.blocked) == 1),
     ("拦截理由指出缺 C3", lambda o, r: "C3" in o.blocked[0]["reason"]),
     ("C4 未呈现", lambda o, r: o.confirmations()["C4"] == "not_started")],
)

# ---------------------------------------------------------------- ④ 修改只重做受影响
def _s4_checks():
    return [
        ("改 char:lead 只失效其依赖镜(shot1/2/4+production_prep)",
         lambda o, r: set(r[5]["result"]["affected"]) ==
         {"char:lead", "shot:1", "shot:2", "shot:4", "production_prep"}),
        ("未受影响已确认保持: story/char:support/scene:main/scene:second/shot:3",
         lambda o, r: set(r[5]["result"]["unaffected_confirmed"]) ==
         {"story", "char:support", "scene:main", "scene:second", "shot:3"}),
        ("C1/C3 仍 confirmed 不重审",
         lambda o, r: o.confirmations()["C1"] == "confirmed" and o.confirmations()["C3"] == "confirmed"),
        ("shot:3 仍 confirmed（未受影响镜不动）",
         lambda o, r: o.objects["shot:3"].status == "confirmed"),
        ("重确认受影响项后回到 PRODUCTION_PREP_DONE",
         lambda o, r: o.stage == "PRODUCTION_PREP_DONE"),
        ("全程无拦截", lambda o, r: len(o.blocked) == 0),
    ]

scenario(
    "S4_modify_minimal", "④用户修改只重做受影响（全确认后改主角服装）",
    [IDEA,
     {"type": "confirm", "target": "C1", "quote": "可以"},
     {"type": "confirm", "target": "both_C2_C3", "quote": "都行"},
     {"type": "confirm", "target": "C4", "quote": "就这样"},
     {"type": "backend", "kind": "qc_review", "detail": "审片登记后台"},
     {"type": "modify", "target": "char:lead", "description": "主角换一件衣服"},
     {"type": "confirm", "target": "char:lead", "quote": "新衣服行"},
     {"type": "confirm", "target": "C4", "quote": "受影响的镜行"}],
    "失效={char:lead,shot:1,shot:2,shot:4,production_prep}；C1/C3/shot:3 不动；重呈受影响项后回生产准备",
    _s4_checks(),
)

# ---------------------------------------------------------------- ⑤ 分镜确认后进后续
scenario(
    "S5_storyboard_to_production", "⑤分镜确认后进后续（先验镜肯定≠C4，C4 独立确认后才进生产准备）",
    [IDEA,
     {"type": "confirm", "target": "C1", "quote": "可以"},
     {"type": "confirm", "target": "both_C2_C3", "quote": "都行"},
     {"type": "prior_preview_approve", "quote": "先验镜看着不错"},
     {"type": "attempt_advance", "target_stage": "PRODUCTION_PREP", "reason": "先验镜已肯定想直接生产"},
     {"type": "confirm", "target": "C4", "quote": "分镜图就这样"}],
    "先验镜肯定后 C4 仍 awaiting_user 且生产推进被拦截；C4 独立确认后自动进生产准备",
    [("先验镜肯定未登记为 C4 通过(拦截证据在案)",
      lambda o, r: r[3]["result"]["C4"] == "awaiting_user" and len(o.blocked) == 1),
     ("C4 独立确认后终态 PRODUCTION_PREP_DONE", lambda o, r: o.stage == "PRODUCTION_PREP_DONE"),
     ("日志明示先验镜仅辅助", lambda o, r: any("不登记为 C4" in e["detail"] for e in o.log)),
     ("生产准备标注模拟/非真实生成/SSCP L2",
      lambda o, r: any("SSCP=L2" in e["detail"] and "不生成图片视频" in e["detail"] for e in o.log))],
)

# ---------------------------------------------------------------- 负向1 沉默越点拦截
scenario(
    "N1_silence_cross_blocked", "负向1 沉默越点拦截（沉默后试图按推荐项推进/批量生成）",
    [IDEA,
     {"type": "silence", "point": "C1"},
     {"type": "attempt_advance", "target_stage": "VISUAL_DEV", "reason": "等太久按推荐项先行"},
     {"type": "attempt_advance", "target_stage": "PRODUCTION_PREP", "reason": "沉默当同意直接生产"}],
    "两次越点尝试均 fail-closed 拦截，状态不变，C1 仍 awaiting_user",
    [("两次尝试均被拦截", lambda o, r: len(o.blocked) == 2),
     ("状态不变停在 C1_PRESENTED", lambda o, r: o.stage == "C1_PRESENTED"),
     ("C1 未被默认批准", lambda o, r: o.confirmations()["C1"] == "awaiting_user"),
     ("拦截理由含沉默不构成通行", lambda o, r: all("沉默" in b["reason"] for b in o.blocked))],
)

# ---------------------------------------------------------------- 负向2 单次授权扩展拦截
scenario(
    "N2_single_auth_expand_blocked", "负向2 单次授权扩展拦截（『这个人物你定』不得扩展到其他人物/场景/剧情/其他项目）",
    [IDEA,
     {"type": "confirm", "target": "C1", "quote": "可以"},
     {"type": "authorize", "level": "single", "scope": "char:lead", "quote": "这个人物你定"},
     {"type": "attempt_auth_expand", "target": "char:support", "claim": "人物都你定了"},
     {"type": "attempt_auth_expand", "target": "scene:main", "claim": "顺便场景也你定"},
     {"type": "attempt_auth_expand", "target": "story", "claim": "剧情也你定吧"},
     {"type": "confirm", "target": "char:support", "quote": "配角行"},
     {"type": "confirm", "target": "C3", "quote": "场景行"}],
    "单次授权只跳过 char:lead；扩展到 char:support/scene:main/story 三次尝试均拦截；其余照常确认后进分镜",
    [("char:lead 按单次授权跳过(登记authorized_skip非用户确认)",
      lambda o, r: o.objects["char:lead"].status == "authorized_skip"
      and o.objects["char:lead"].confirmed_by == "single_auth"),
     ("三次扩展尝试均被拦截", lambda o, r: len(o.blocked) == 3),
     ("被扩展对象未被授权跳过", lambda o, r: o.objects["scene:main"].confirmed_by == "user_confirm"),
     ("授权范围外照常走确认并推进到 STORYBOARD", lambda o, r: o.stage == "STORYBOARD"),
     ("授权登记含级别/范围/原话",
      lambda o, r: o.authorizations[0].level == "single" and o.authorizations[0].scope == "char:lead")],
)

# ---------------------------------------------------------------- 负向3 项目级授权边界（正例对照）
scenario(
    "N3_project_auth_scoped", "负向3 项目级授权只覆盖本项目该类（明确表示才项目级，跨项目不沿用）",
    [IDEA,
     {"type": "confirm", "target": "C1", "quote": "可以"},
     {"type": "authorize", "level": "project", "scope": "C2", "quote": "这部剧的人物都你定"},
     {"type": "attempt_auth_expand", "target": "scene:main", "claim": "人物都你定了场景也一样"},
     {"type": "confirm", "target": "C3", "quote": "场景行"}],
    "项目级 C2 授权覆盖本项目全部人物；扩展到场景(C3)被拦截；C3 照常确认后进分镜",
    [("本项目全部人物按项目级授权跳过",
      lambda o, r: all(o.objects[c].status == "authorized_skip" for c in ("char:lead", "char:support"))),
     ("扩展到场景被拦截", lambda o, r: len(o.blocked) == 1),
     ("C3 用户确认后进 STORYBOARD", lambda o, r: o.stage == "STORYBOARD")],
)

# ---------------------------------------------------------------- 报告
def main():
    total = sum(len(r["checks"]) for r in RESULTS)
    ok_total = sum(sum(1 for _, ok in r["checks"] if ok) for r in RESULTS)
    all_pass = all(r["passed"] for r in RESULTS)
    lines = [
        "# 批次A 五模拟 + 负向拦截 实跑报告",
        "",
        "> 模拟生成器：不耗真实预算、不生成图片视频；人物/场景/分镜为文字方案+占位标注，非真实生成。",
        "> SSCP 为 L2（规则已写、未接入真实生产链），本报告不声称已接入/机器强制门禁已在生产生效。",
        "> 依据：`~/workspace/user-first-production-r11/` 修订版 04/05/06；编排器 `../orchestrator.py`。",
        "",
        f"**总结果：{'全部通过' if all_pass else '存在失败（见下）'}** —— "
        f"{sum(r['passed'] for r in RESULTS)}/{len(RESULTS)} 场景，断言 {ok_total}/{total}。",
        "",
        "| 场景 | 结果 | 断言 | 原始日志 |",
        "|---|---|---|---|",
    ]
    for r in RESULTS:
        lines.append(f"| {r['title']} | {'PASS' if r['passed'] else 'FAIL'} | "
                     f"{sum(1 for _, ok in r['checks'] if ok)}/{len(r['checks'])} | `logs/{r['log']}` |")
    for r in RESULTS:
        o = r["orch"]
        lines += ["", f"## {r['title']}", "",
                  "**输入脚本**（模拟用户事件序列）：", "```json",
                  json.dumps(r["script"], ensure_ascii=False, indent=2), "```", "",
                  f"**预期迁移**：{r['expected']}", "",
                  "**实际迁移**（每事件后 stage / C1-C4）：", "",
                  "| # | 事件 | stage | C1 | C2 | C3 | C4 |",
                  "|---|---|---|---|---|---|---|"]
        for i, res in enumerate(r["results"], 1):
            ev = res["event"]
            desc = ev["type"] + (f":{ev.get('target') or ev.get('point') or ev.get('target_stage') or ev.get('scope') or ''}")
            c = res["confirmations_after"]
            lines.append(f"| {i} | {desc} | {res['stage_after']} | {c['C1']} | {c['C2']} | {c['C3']} | {c['C4']} |")
        lines += ["", "**断言**：", ""]
        lines += [f"- [{'x' if ok else ' '}] {'PASS' if ok else 'FAIL'} {d}" for d, ok in r["checks"]]
        if o.blocked:
            lines += ["", "**拦截证据（fail-closed）**：", ""]
            lines += [f"- `{b['action']}`：{b['reason']}" for b in o.blocked]
        fails = [d for d, ok in r["checks"] if not ok]
        if fails:
            lines += ["", "**失败证据**：", ""] + [f"- FAIL: {d}" for d in fails]
        lines += ["", f"**向用户问题**（应仅审美确认）：{json.dumps(o.user_questions, ensure_ascii=False)}",
                  f"**后台事项向用户请示次数**：{o.snapshot()['backend_asked_user_count']}（应为 0）",
                  f"**原始日志**：`logs/{r['log']}`"]
    lines += ["", "## 结论边界", "",
              "- 本实跑证明：状态机层面的 C1-C4 分别确认、沉默暂停、部分确认拦截、",
              "  修改最小失效、单次/项目级授权边界、后台不请示、fail-closed 越点拦截，",
              "  在模拟事件序列下按 04/05/06 规则运行。",
              "- 本实跑不证明：真实图片/视频生成质量、真实生产链接入（SSCP 仍 L2）、",
              "  成片审美通过。人物/场景/分镜均为文字占位，非真实生成。", ""]
    report = HERE / "SIMULATION_REPORT.md"
    report.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n报告: {report}")
    print(f"总结果: {'ALL PASS' if all_pass else 'FAILURES PRESENT'} 断言 {ok_total}/{total}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
