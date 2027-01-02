#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Muse 导演式交互层（副本/隔离，零真实生成）
在批次A编排器之上加一层「导演式交互」：
- 七阶段主动引导（创意讨论/剧本/人物视觉/场景空间/导演分镜/视频制作/成片审查）
- 面向用户只说通俗语言：内部编号/版本/拦截术语只进后台日志，用户可见文本过禁用词检查
- 每阶段四项汇报：完成什么 / 成果展示 / 下一步 / 谁来决定
- 两种工作方式可混合：参与确认 / 委托 Muse 自主（授权范围登记，不扩大）
- 用户通俗反馈（不好看/没感觉/不自然）→ Muse 自主七维诊断并修改，不反问专业问题
诚实标注：人物/场景/分镜为文字方案占位，非真实图片；视频制作阶段未获生成授权，
本层只做到制作规划与准备，不生成图片/视频。
"""
from __future__ import annotations
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "batch-a-user-loop"))
from orchestrator import Orchestrator  # noqa: E402

# 用户可见文本禁用词（后台保留，绝不展示给用户）
BANNED_USER_TERMS = ["G0", "G1", "G2", "G3", "G4", "SHA", "commit", "Commit",
                     "FAIL_CLOSED", "fail-closed", "状态机", "注册表", "信封",
                     "C1", "C2", "C3", "C4", "SSCP", "Gate", "gate", "BLOCKED",
                     "authorized_skip", "invalidated", "PROPOSED", "L2", "L3"]
STAGES = ["创意讨论", "剧本创作", "人物与视觉形象", "场景与空间", "导演分镜", "视频制作", "成片审查"]
POINT_STAGE = {"C1": "剧本创作", "C2": "人物与视觉形象", "C3": "场景与空间", "C4": "导演分镜"}
POINT_PLAIN = {"C1": "故事", "C2": "人物形象", "C3": "场景", "C4": "分镜画面"}
# 通俗反馈 → 七维诊断（表演/构图/运镜/空间/情绪/衔接/整体观感）
FEEDBACK_DIAGNOSIS = {
    "不好看": [("构图", "画面重心偏散，人物被背景抢戏"), ("整体观感", "色彩太灰、缺少亮点")],
    "没感觉": [("情绪", "关键瞬间停留太短，情绪没递到观众"), ("衔接", "镜头之间跳得太快")],
    "不自然": [("表演", "动作太僵，像在摆姿势"), ("空间", "人物站位和场景关系别扭")],
    "太快": [("衔接", "节奏太赶"), ("运镜", "镜头移动太急")],
    "看不懂": [("空间", "人物位置关系交代不清"), ("衔接", "缺少过渡画面")],
}


class DirectorSession:
    def __init__(self, project_id: str):
        self.orch = Orchestrator(project_id)
        self.transcript: list[dict] = []   # {speaker: user|muse, text}
        self.backend_notes: list[str] = [] # 后台记录，用户不可见
        self.delegations: list[dict] = []

    # ---------- 通俗语言守门 ----------
    def _say(self, text: str) -> str:
        hits = [t for t in BANNED_USER_TERMS if t in text]
        assert not hits, f"用户可见文本含后台术语 {hits}: {text}"
        self.transcript.append({"speaker": "muse", "text": text})
        return text

    def user_says(self, text: str):
        self.transcript.append({"speaker": "user", "text": text})

    def _report(self, done: str, show: str, next_step: str, who: str) -> str:
        return self._say(f"我刚刚完成了：{done}\n现在的成果：{show}\n接下来准备：{next_step}\n需要你决定的：{who}")

    # ---------- 阶段1-2 创意讨论+剧本 ----------
    def start_idea(self, idea: str, story_pitch: str, key_question: str):
        self.user_says(idea)
        self.orch.user_idea(idea, key_questions=[key_question])
        self.backend_notes.append("后台：创意已登记，编剧岗完善故事方案（文字）")
        return self._report(
            "把你的想法整理成了一个完整故事",
            f"《{story_pitch}》（这是文字版故事方案，先看故事对不对味）",
            "你点头后，我来设计人物长什么样、故事发生的地方长什么样",
            f"只问你一个关键问题：{key_question} 故事方向喜不喜欢也告诉我一声就行")

    def confirm_story(self, quote: str = "故事可以，就这样"):
        self.user_says(quote)
        self.orch.confirm("C1", quote)
        self.backend_notes.append("后台：故事已确认，自动推进人物/场景方案，分别登记")
        return self._report(
            "故事定下来了，人物和场景的样子也设计好了",
            "人物形象方案和场景方案（目前是文字描述版，真实图片要等你批准生成后才做）",
            "你看过人物和场景后，我来排每个镜头怎么拍",
            "人物长相气质对不对、场景氛围对不对，分别告诉我就行，可以只说其中一个")

    # ---------- 委托自主 ----------
    def delegate(self, plain_scope: str, points: list[str], quote: str):
        """用户委托某几类事项给 Muse：按项目级授权登记，范围外不扩大。"""
        self.user_says(quote)
        for p in points:
            self.orch.authorize("project", p, quote)
        self.delegations.append({"scope": plain_scope, "points": points, "quote": quote})
        self.backend_notes.append(f"后台：委托登记 {plain_scope}，不扩大到其他事项/项目")
        return self._say(f"好，{plain_scope}交给我，我自己定、自己检查，做好了统一给你看。"
                         f"故事方向和最后成片还是你说了算，中途想改随时说。")

    # ---------- 确认人物/场景/分镜 ----------
    def confirm_visual(self, point: str, quote: str):
        self.user_says(quote)
        self.orch.confirm(point, quote)
        name = POINT_PLAIN[point]
        nxt = {"C2": "场景你还没表态，我先停在这里等你看场景，不会偷偷往下拍",
               "C3": "人物和场景都定下来了，我来排分镜，也就是每个镜头拍什么、摄影机放哪",
               "C4": "镜头排法你认可了，接下来是制作准备；真正生成视频前我会再单独请你批准"}[point]
        return self._report(f"{name}定下来了", f"{name}方案保持这个版本，后面不会无故改动",
                            nxt, "暂时没有，你等着看下一份成果就行")

    # ---------- 通俗反馈自主诊断修改 ----------
    def feedback(self, point: str, quote: str, target_object: str):
        self.user_says(quote)
        diag = []
        for kw, dims in FEEDBACK_DIAGNOSIS.items():
            if kw in quote:
                diag += dims
        if not diag:
            diag = [("整体观感", "先按你的感觉整体调整一版")]
        self.backend_notes.append(f"后台七维诊断 {point}: {diag}")
        self.orch.modify(target_object, f"用户反馈「{quote}」→ 自主诊断修改")
        dims_plain = "、".join(d for d, _ in diag)
        fixes = "；".join(f for _, f in diag)
        return self._report(
            f"听懂了，我自己检查了一遍，问题主要出在{dims_plain}上",
            f"具体是：{fixes}。我已经按这个方向改了一版（文字方案），只动受影响的部分，故事和其他定好的东西不动",
            "改好的版本给你看，你只管说感觉对不对",
            "不用你懂专业词，就说现在这个感觉行不行")

    # ---------- 状态（后台） ----------
    def backend_state(self) -> dict:
        s = self.orch.snapshot()
        s["delegations"] = self.delegations
        s["user_visible_banned_hits"] = [
            t for m in self.transcript if m["speaker"] == "muse"
            for t in BANNED_USER_TERMS if t in m["text"]]
        return s

    def transcript_text(self) -> str:
        return "\n".join(("用户：" if m["speaker"] == "user" else "Muse：") + m["text"]
                         for m in self.transcript)
