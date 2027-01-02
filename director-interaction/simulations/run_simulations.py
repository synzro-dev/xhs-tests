#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""导演式交互三模拟实跑：完整对话轮次 + 八项验证断言。零真实生成。"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from director_session import DirectorSession, BANNED_USER_TERMS

LOGS = Path(__file__).parent / "logs"; LOGS.mkdir(exist_ok=True)
results = []

def check(sim, name, cond, evidence=""):
    results.append({"sim": sim, "check": name, "pass": bool(cond), "evidence": evidence})
    print(f"[{'PASS' if cond else 'FAIL'}] {sim} · {name} {evidence}")

# ---------- 模拟一：普通创意一句 → 引导 → 剧本 → 制作规划 ----------
s = DirectorSession("sim1-xianxia")
s.start_idea("我想拍个小狐狸在天庭食堂偷吃、被灶神抓个正着的搞笑短剧，一分钟左右",
             "偷吃的小狐狸：小狐狸偷吃蟠桃派，灶神假装没看见，最后分它一半",
             "结尾你想要温馨的，还是反转搞笑的？")
s.confirm_story("温馨的，故事可以")
s.confirm_visual("C2", "人物可以，小狐狸再圆一点就好")   # 只确认人物
blocked = s.orch.attempt_advance("STORYBOARD", "模拟越点尝试")
s.confirm_visual("C3", "场景可以")
s.confirm_visual("C4", "分镜画面可以")
st = s.backend_state()
(LOGS / "sim1_transcript.txt").write_text(s.transcript_text(), encoding="utf-8")
check("模拟一", "通俗语言零后台术语", st["user_visible_banned_hits"] == [])
check("模拟一", "主动引导只问1个关键问题", "只问你一个关键问题" in s.transcript_text())
check("模拟一", "只确认人物时不偷偷进分镜", blocked["blocked"] and "缺" in blocked["reason"])
check("模拟一", "四项汇报齐全", all(k in s.transcript_text() for k in
      ["我刚刚完成了", "现在的成果", "接下来准备", "需要你决定的"]))
check("模拟一", "推进到制作准备且未真实生成", s.orch.stage == "PRODUCTION_PREP_DONE")
check("模拟一", "后台请示0次", st["backend_asked_user_count"] == 0)

# ---------- 模拟二：委托自主，人物场景分镜全交 Muse ----------
s = DirectorSession("sim2-suspense")
s.start_idea("拍个悬疑的：老楼里每晚三点有人敲门，开门却没人",
             "三点的敲门声：敲门的是楼下失眠的老人，送来一碗热汤",
             "结局想要吓人的还是暖心的？")
s.delegate("人物、场景和分镜", ["C2", "C3", "C4"], "人物、场景、分镜都交给你，你自己决定，做好给我看")
s.confirm_story("暖心的，可以")
st = s.backend_state()
(LOGS / "sim2_transcript.txt").write_text(s.transcript_text(), encoding="utf-8")
check("模拟二", "委托后自主推进到制作准备", s.orch.stage == "PRODUCTION_PREP_DONE")
check("模拟二", "不反复请示（用户问题≤2）", st["user_question_count"] <= 2,
      f"实际{st['user_question_count']}")
check("模拟二", "授权范围登记且不扩大", len(s.delegations) == 1 and
      s.orch.attempt_auth_expand("story", "委托应覆盖剧情")["blocked"])
check("模拟二", "通俗语言零后台术语", st["user_visible_banned_hits"] == [])
check("模拟二", "保留故事确认（委托不覆盖剧情）",
      st["confirmations"]["C1"] == "confirmed")

# ---------- 模拟三：展示成果 → 通俗意见 → 自主诊断修改 ----------
s = DirectorSession("sim3-emotion")
s.start_idea("都市情感：异地恋的两个人，在车站错过又重逢",
             "错过的站台：她提前一班车回来，他还在老地方等",
             "重逢想要克制一点，还是直接拥抱？")
s.confirm_story("克制一点，故事行")
s.feedback("C2", "人物不好看，没感觉", "char:lead")
s.confirm_visual("C2", "改完这个可以了")
s.confirm_visual("C3", "场景行")
s.feedback("C4", "分镜看着不自然，太快了", "shot:2")
st = s.backend_state()
(LOGS / "sim3_transcript.txt").write_text(s.transcript_text(), encoding="utf-8")
check("模拟三", "通俗意见自主诊断不反问专业问题",
      "我自己检查了一遍" in s.transcript_text() and "景别" not in s.transcript_text())
check("模拟三", "只改受影响部分（故事不动）", st["confirmations"]["C1"] == "confirmed")
check("模拟三", "视觉成果如实标注文字方案", "文字" in s.transcript_text())
check("模拟三", "通俗语言零后台术语", st["user_visible_banned_hits"] == [])
check("模拟三", "跨题材（情感）流程成立", len(s.transcript) >= 8)

passed = sum(r["pass"] for r in results)
print(f"\n合计 {passed}/{len(results)} PASS")
(LOGS / "assertions.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
sys.exit(0 if passed == len(results) else 1)
