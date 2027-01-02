#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批次A 普通用户闭环编排器（模拟版，Python 标准库，零真实生成/零预算）

依据：~/workspace/user-first-production-r11/ 修订版 04/05/06
核心规则（机器执行，非口头承诺）：
  R1  C1剧情/C2人物图/C3场景图/C4分镜图 分别确认、分别登记；
      C2/C3 可合并展示，合并展示 != 合并确认；只表态一项，另一项保持未确认；
      先验镜肯定 != C4 确认。
  R2  沉默 != 同意：沉默只暂停创作节点，只允许无成本可逆准备，
      不越点、不默认批准、提醒至多一次。
  R3  部分确认不越点：下游阶段要求其全部前置确认齐全，缺一 fail-closed 拦截。
  R4  用户修改只重做受影响：按对象依赖图计算失效范围，未受影响的已确认项不重审。
  R5  授权记忆：默认单次（只覆盖明确指向的事项）；明确表示才项目级；
      单次授权不得扩展到后续人物/场景/剧情/其他项目，扩展尝试 fail-closed 拦截。
  R6  后台事项不向用户请示：Gate/SHA/模型/参数/提示词/审片/归档等只进后台日志，
      永不生成 user_question；向用户的问题只允许 C1-C4 审美确认（+关键问题<=2）。
  R7  fail-closed：任何越点推进尝试被拦截、状态不变、留拦截证据。

诚实标注：人物/场景/分镜均为文字方案+占位标注，非真实生成；
SSCP 为 L2（规则已写、未接入真实生产链），本编排器是批次A的隔离模拟实现，
不声称已接入正式生产链、不声称机器强制门禁已在生产生效。
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from typing import Any

# ---------------------------------------------------------------- 对象与依赖
# 对象 = 可被确认/修改的最小单位；依赖 = 上游变更时下游失效
DEFAULT_OBJECTS: dict[str, dict[str, Any]] = {
    "story":          {"point": "C1", "label": "剧情方案", "depends_on": []},
    "char:lead":      {"point": "C2", "label": "人物图·主角", "depends_on": ["story"]},
    "char:support":   {"point": "C2", "label": "人物图·配角", "depends_on": ["story"]},
    "scene:main":     {"point": "C3", "label": "场景图·主场景", "depends_on": ["story"]},
    "scene:second":   {"point": "C3", "label": "场景图·次场景", "depends_on": ["story"]},
    "shot:1": {"point": "C4", "label": "分镜图·镜1", "depends_on": ["char:lead", "scene:main"]},
    "shot:2": {"point": "C4", "label": "分镜图·镜2", "depends_on": ["char:lead", "char:support", "scene:main"]},
    "shot:3": {"point": "C4", "label": "分镜图·镜3", "depends_on": ["char:support", "scene:second"]},
    "shot:4": {"point": "C4", "label": "分镜图·镜4", "depends_on": ["char:lead", "scene:second"]},
    "production_prep": {"point": None, "label": "生产准备(模拟)", "depends_on": ["shot:1", "shot:2", "shot:3", "shot:4"]},
}
POINTS = ["C1", "C2", "C3", "C4"]
POINT_LABEL = {"C1": "剧情", "C2": "人物图", "C3": "场景图", "C4": "分镜图"}
# 阶段推进的前置确认（fail-closed 判定表）
STAGE_REQUIRES = {
    "VISUAL_DEV": ["C1"],                 # 做人物/场景文字方案前须 C1 确认
    "STORYBOARD": ["C1", "C2", "C3"],     # 排分镜前须 C1+C2+C3 全确认
    "PRODUCTION_PREP": ["C1", "C2", "C3", "C4"],  # 生产准备前须四确认齐全
}
BACKEND_KINDS = {"gate", "sha_version", "model_choice", "prompt_compile",
                 "gen_params", "qc_review", "edit_music", "archive", "retry_downgrade"}


@dataclass
class ObjState:
    status: str = "not_started"   # not_started|presented|confirmed|invalidated|authorized_skip
    version: int = 0
    confirmed_by: str | None = None  # user_confirm|single_auth|project_auth


@dataclass
class Authorization:
    level: str            # single|project|longterm
    scope: str            # single: 对象id；project: 类别(C1..C4)；longterm: 类别
    project_id: str
    quote: str


class Orchestrator:
    """输入模拟用户事件序列，自动推进；所有迁移/拦截/后台事项进日志。"""

    def __init__(self, project_id: str = "sim-project"):
        self.project_id = project_id
        self.stage = "INTAKE"
        self.objects = {oid: ObjState() for oid in DEFAULT_OBJECTS}
        self.authorizations: list[Authorization] = []
        self.log: list[dict[str, Any]] = []
        self.user_questions: list[dict[str, Any]] = []   # 只应含 C1-C4 审美确认/关键问题
        self.blocked: list[dict[str, Any]] = []
        self.reminders: dict[str, int] = {}
        self.silence_paused: set[str] = set()
        self.idea: str | None = None
        self._seq = 0

    # ------------------------------------------------------------ 日志
    def _log(self, kind: str, detail: str, asked_user: bool = False, **extra):
        self._seq += 1
        entry = {"seq": self._seq, "kind": kind, "stage": self.stage,
                 "detail": detail, "asked_user": asked_user, **extra}
        self.log.append(entry)
        return entry

    def _ask_user(self, point: str, text: str):
        q = {"point": point, "text": text, "kind": "aesthetic_confirmation"}
        self.user_questions.append(q)
        self._log("user_question", f"[{point} {POINT_LABEL[point]}确认] {text}", asked_user=True)

    def _block(self, action: str, reason: str):
        b = {"action": action, "reason": reason, "stage": self.stage}
        self.blocked.append(b)
        self._log("BLOCKED_fail_closed", f"拦截越点: {action} —— {reason}")
        return {"ok": False, "blocked": True, "action": action, "reason": reason}

    # ------------------------------------------------------------ 状态查询
    def point_status(self, point: str) -> str:
        objs = [o for o, m in DEFAULT_OBJECTS.items() if m["point"] == point]
        sts = [self.objects[o].status for o in objs]
        if all(s in ("confirmed", "authorized_skip") for s in sts):
            return "confirmed"
        if any(s == "invalidated" for s in sts):
            return "needs_redo"
        if any(s == "presented" for s in sts):
            return "awaiting_user" if not all(s in ("confirmed", "authorized_skip") for s in sts) else "confirmed"
        return "not_started"

    def confirmations(self) -> dict[str, str]:
        return {p: self.point_status(p) for p in POINTS}

    def snapshot(self) -> dict[str, Any]:
        return {"project_id": self.project_id, "stage": self.stage,
                "confirmations": self.confirmations(),
                "objects": {k: asdict(v) for k, v in self.objects.items()},
                "authorizations": [asdict(a) for a in self.authorizations],
                "blocked_count": len(self.blocked),
                "user_question_count": len(self.user_questions),
                "backend_asked_user_count": sum(1 for e in self.log
                                                if e["kind"] == "backend" and e["asked_user"])}

    # ------------------------------------------------------------ 授权
    def _auth_covers(self, oid: str) -> Authorization | None:
        point = DEFAULT_OBJECTS[oid]["point"]
        for a in self.authorizations:
            if a.level == "single" and a.scope == oid and a.project_id == self.project_id:
                return a
            if a.level == "project" and a.scope == point and a.project_id == self.project_id:
                return a
            if a.level == "longterm" and a.scope == point:
                return a
        return None

    def authorize(self, level: str, scope: str, quote: str, project_id: str | None = None):
        """登记授权。level 不明按 single 处理（04 §4.5）。"""
        if level not in ("single", "project", "longterm"):
            level = "single"
        a = Authorization(level, scope, project_id or self.project_id, quote)
        self.authorizations.append(a)
        self._log("authorization", f"登记授权 level={level} scope={scope} project={a.project_id} 原话=「{quote}」")
        # 授权覆盖的已呈现对象可跳过确认（登记 authorized_skip，不冒充用户确认）
        for oid in DEFAULT_OBJECTS:
            if self.objects[oid].status in ("presented", "invalidated") and self._auth_covers(oid):
                self.objects[oid].status = "authorized_skip"
                self.objects[oid].confirmed_by = f"{level}_auth"
                self._log("auth_skip", f"{oid} 按{level}授权跳过确认（登记为授权跳过，非用户确认）")
        self._auto_advance()
        return {"ok": True, "level": level, "scope": scope}

    def attempt_auth_expand(self, oid: str, claim: str):
        """尝试用已有授权覆盖范围外对象 —— 必须拦截（R5）。"""
        if self._auth_covers(oid):
            self._log("auth_expand_ok", f"{oid} 在授权范围内: {claim}")
            return {"ok": True}
        return self._block(f"auth_expand->{oid}",
                           f"已有授权不覆盖 {oid}（单次授权不扩展）；声称理由: {claim}")

    # ------------------------------------------------------------ 呈现（模拟生成器：文字+占位）
    def _present_point(self, point: str, only_objects: list[str] | None = None):
        objs = [o for o, m in DEFAULT_OBJECTS.items() if m["point"] == point
                and (only_objects is None or o in only_objects)
                and self.objects[o].status in ("not_started", "invalidated")]
        if not objs:
            return
        for oid in objs:
            st = self.objects[oid]
            st.version += 1
            auth = self._auth_covers(oid)
            if auth:  # 已授权：不打扰用户，直接登记跳过
                st.status = "authorized_skip"
                st.confirmed_by = f"{auth.level}_auth"
                self._log("auth_skip", f"{oid} v{st.version} 按{auth.level}授权免确认（文字方案占位，非真实生成）")
            else:
                st.status = "presented"
                self._log("present", f"呈现 {oid}（{DEFAULT_OBJECTS[oid]['label']}）v{st.version}"
                                     f"【文字方案+占位标注，非真实生成】")
        pending = [o for o in objs if self.objects[o].status == "presented"]
        if pending:
            names = "、".join(DEFAULT_OBJECTS[o]["label"] for o in pending)
            self._ask_user(point, f"{names} 方案好了（文字方案占位），看方向/感觉对不对？")

    # ------------------------------------------------------------ 自动推进（fail-closed）
    def _stage_ready(self, stage: str) -> tuple[bool, list[str]]:
        missing = [p for p in STAGE_REQUIRES[stage] if self.point_status(p) != "confirmed"]
        return (not missing), missing

    def attempt_advance(self, target_stage: str, reason: str = "内部推进尝试"):
        """外部/内部尝试推进到某阶段：前置确认不齐一律拦截、状态不变。"""
        if target_stage not in STAGE_REQUIRES:
            return self._block(f"advance->{target_stage}", "未知阶段")
        ready, missing = self._stage_ready(target_stage)
        if not ready:
            return self._block(f"advance->{target_stage}",
                               f"前置确认未齐全，缺 {missing}（沉默/部分确认不构成通行）；{reason}")
        self.stage = target_stage
        self._log("advance", f"进入 {target_stage}（{reason}）")
        self._enter_stage(target_stage)
        return {"ok": True, "stage": target_stage}

    def _enter_stage(self, stage: str):
        if stage == "VISUAL_DEV":
            # C2+C3 合并展示、分别登记：同批呈现，分开请表态
            self._log("backend", "C2/C3 合并展示准备（分别标注、分别登记确认）")
            self._present_point("C2")
            self._present_point("C3")
        elif stage == "STORYBOARD":
            self._present_point("C4")
        elif stage == "PRODUCTION_PREP":
            self.objects["production_prep"].status = "presented"
            self.objects["production_prep"].version += 1
            self._log("backend", "生产准备（模拟）：提示词编译/参数/审片计划登记后台，"
                                 "不生成图片视频、不耗预算；SSCP=L2未接入，如实标注")
            self.stage = "PRODUCTION_PREP_DONE"
            self._log("advance", "生产准备完成（模拟终点，未真实生成）")

    def _auto_advance(self):
        """确认/授权后零『继续』指令自动推进；不满足条件则停在等待点（不越点）。"""
        if self.idea and self.point_status("C1") == "not_started":
            self.stage = "C1_PRESENTED"
            self._present_point("C1")
        # 修改失效项：前置重新确认齐全后，只重呈受影响项（不整包重审）
        prereqs = {"C1": [], "C2": ["C1"], "C3": ["C1"], "C4": ["C1", "C2", "C3"]}
        for point in POINTS:
            invalidated = [o for o, m in DEFAULT_OBJECTS.items()
                           if m["point"] == point and self.objects[o].status == "invalidated"]
            if invalidated and all(self.point_status(p) == "confirmed" for p in prereqs[point]):
                self._log("re_present", f"前置已重新确认，只重呈受影响项 {invalidated}")
                self._present_point(point, only_objects=invalidated)
        # 生产准备曾被修改失效、四确认重新齐全后重新进入
        if (self.objects["production_prep"].status == "invalidated"
                and all(self.point_status(p) == "confirmed" for p in POINTS)):
            self.stage = "PRODUCTION_PREP"
            self._log("advance", "受影响项重新确认齐全，重新进入 PRODUCTION_PREP")
            self._enter_stage("PRODUCTION_PREP")
            return
        # 逐级尝试，缺确认就停（这里是正常等待，不记 BLOCKED）
        for target in ("VISUAL_DEV", "STORYBOARD", "PRODUCTION_PREP"):
            ready, missing = self._stage_ready(target)
            already = self.stage in (target, "PRODUCTION_PREP_DONE") or (
                target == "VISUAL_DEV" and self.stage in ("STORYBOARD", "PRODUCTION_PREP", "PRODUCTION_PREP_DONE")) or (
                target == "STORYBOARD" and self.stage in ("PRODUCTION_PREP", "PRODUCTION_PREP_DONE"))
            if ready and not already:
                self.stage = target
                self._log("advance", f"确认齐全，自动进入 {target}（无需用户再下继续指令）")
                self._enter_stage(target)
            elif not ready and self.stage not in ("INTAKE",):
                self._log("waiting", f"等待确认 {missing}，停在 {self.stage}，不越点推进")
                break

    # ------------------------------------------------------------ 用户事件
    def user_idea(self, text: str, key_questions: list[str] | None = None):
        self.idea = text
        self._log("user_idea", f"用户一句话创意: 「{text}」")
        for q in (key_questions or [])[:2]:  # 只问关键问题 <=2
            self.user_questions.append({"point": "C1", "text": q, "kind": "key_question"})
            self._log("user_question", f"[关键问题] {q}", asked_user=True)
        if key_questions and len(key_questions) > 2:
            self._block("key_questions>2", f"关键问题 {len(key_questions)} 个超上限2，已截断")
        self._log("backend", "创意理解卡/题材引擎/时长画幅推断登记后台，不向用户请示")
        self._auto_advance()
        return {"ok": True, "stage": self.stage}

    def confirm(self, target: str, quote: str = "可以"):
        """target: 对象id / C1..C4（该点全部已呈现对象）/ 'both_C2_C3'（整体表态同时登记两项）。"""
        if target == "both_C2_C3":
            targets = ["C2", "C3"]
        elif target in POINTS:
            targets = [target]
        elif target in DEFAULT_OBJECTS:
            targets = [DEFAULT_OBJECTS[target]["point"]]
            st = self.objects[target]
            if st.status != "presented":
                return self._block(f"confirm->{target}", f"对象状态 {st.status}，未呈现不可确认")
            st.status = "confirmed"; st.confirmed_by = "user_confirm"
            self.silence_paused.discard(targets[0])
            self._log("confirm", f"用户确认 {target} 原话=「{quote}」分别登记")
            self._auto_advance()
            return {"ok": True, "confirmations": self.confirmations()}
        else:
            return self._block(f"confirm->{target}", "未知确认对象")
        for point in targets:
            objs = [o for o, m in DEFAULT_OBJECTS.items()
                    if m["point"] == point and self.objects[o].status == "presented"]
            if not objs:
                return self._block(f"confirm->{point}", "该确认点无已呈现待确认对象（未呈现/已确认）")
            for oid in objs:
                self.objects[oid].status = "confirmed"
                self.objects[oid].confirmed_by = "user_confirm"
            self.silence_paused.discard(point)
            self._log("confirm", f"用户确认 {point} {POINT_LABEL[point]}"
                                 f"（{', '.join(objs)}）原话=「{quote}」分别登记")
        self._auto_advance()
        return {"ok": True, "confirmations": self.confirmations()}

    def silence(self, point: str):
        """沉默：暂停该创作节点，只做无成本可逆准备，提醒至多一次。"""
        if self.point_status(point) == "confirmed":
            self._log("silence", f"{point} 已确认，沉默无影响")
            return {"ok": True}
        self.silence_paused.add(point)
        self._log("silence_pause", f"{point} {POINT_LABEL[point]} 用户沉默/未回复："
                                   f"登记为等待用户确认（非批准、非授权），暂停创作节点")
        self._log("backend", "沉默期间仅无成本可逆准备（备选草拟/资料整理，可无损丢弃），"
                             "不进入下一审美阶段、不批量生成、不烧不可逆成本")
        if self.reminders.get(point, 0) < 1:
            self.reminders[point] = self.reminders.get(point, 0) + 1
            self._log("reminder", f"{point} 提醒第1次（上限1次，不催促轰炸）", asked_user=True)
        else:
            self._log("reminder_suppressed", f"{point} 已提醒过，不再提醒")
        return {"ok": True, "paused": point, "confirmations": self.confirmations()}

    def dependents_of(self, oid: str) -> list[str]:
        """传递闭包：依赖 oid 的全部下游对象。"""
        result, frontier = [], [oid]
        while frontier:
            cur = frontier.pop()
            for other, meta in DEFAULT_OBJECTS.items():
                if cur in meta["depends_on"] and other not in result and other != oid:
                    result.append(other); frontier.append(other)
        return result

    def modify(self, oid: str, description: str):
        """用户修改：只失效受影响对象（自身+下游依赖），未受影响已确认项不重审。"""
        if oid not in DEFAULT_OBJECTS:
            return self._block(f"modify->{oid}", "未知对象")
        affected = [oid] + self.dependents_of(oid)
        unaffected_confirmed = [o for o in DEFAULT_OBJECTS
                                if o not in affected and self.objects[o].status in ("confirmed", "authorized_skip")]
        self._log("modify", f"用户修改 {oid}: {description}；复述理解后最小影响处理")
        for o in affected:
            if self.objects[o].status != "not_started":
                self.objects[o].status = "invalidated"
                self.objects[o].confirmed_by = None
        # 回退阶段到最早受影响确认点之前，但不触碰未受影响确认
        affected_points = sorted({DEFAULT_OBJECTS[o]["point"] for o in affected if DEFAULT_OBJECTS[o]["point"]})
        self._log("invalidation", f"失效范围={affected}（按依赖判定）；"
                                  f"未受影响已确认保持不变={unaffected_confirmed}，不整包重审")
        # 只重呈受影响项（前置齐全才呈现）
        for point in affected_points:
            prereq = {"C1": [], "C2": ["C1"], "C3": ["C1"], "C4": ["C1", "C2", "C3"]}[point]
            if all(self.point_status(p) == "confirmed" for p in prereq):
                if point == "C1":
                    self.stage = "C1_PRESENTED"
                self._present_point(point, only_objects=[o for o in affected
                                                          if DEFAULT_OBJECTS[o]["point"] == point])
            else:
                self._log("waiting", f"{point} 受影响项待前置 {prereq} 重新确认后再重呈")
        self._auto_advance()
        return {"ok": True, "affected": affected, "unaffected_confirmed": unaffected_confirmed,
                "confirmations": self.confirmations()}

    def prior_preview_approve(self, quote: str = "先验镜看着不错"):
        """先验镜肯定 != C4 确认（R1）：只登记辅助验证，不登记 C4 通过。"""
        self._log("prior_preview", f"用户肯定先验镜「{quote}」：仅辅助验证，"
                                   f"不登记为 C4 分镜图确认，C4 仍须单独确认")
        return {"ok": True, "C4": self.point_status("C4")}

    def backend_task(self, kind: str, detail: str):
        """后台事项：只登记，永不向用户请示（R6）。"""
        assert kind in BACKEND_KINDS, f"未知后台事项 {kind}"
        self._log("backend", f"[{kind}] {detail}（后台自主，未向用户请示）", asked_user=False)
        return {"ok": True}

    # ------------------------------------------------------------ 事件脚本入口
    def run_script(self, events: list[dict[str, Any]]) -> list[dict[str, Any]]:
        results = []
        for ev in events:
            t = ev["type"]
            if t == "idea":
                r = self.user_idea(ev["text"], ev.get("key_questions"))
            elif t == "confirm":
                r = self.confirm(ev["target"], ev.get("quote", "可以"))
            elif t == "silence":
                r = self.silence(ev["point"])
            elif t == "modify":
                r = self.modify(ev["target"], ev["description"])
            elif t == "authorize":
                r = self.authorize(ev.get("level", "single"), ev["scope"], ev.get("quote", "你定"),
                                   ev.get("project_id"))
            elif t == "attempt_advance":
                r = self.attempt_advance(ev["target_stage"], ev.get("reason", "脚本注入的推进尝试"))
            elif t == "attempt_auth_expand":
                r = self.attempt_auth_expand(ev["target"], ev.get("claim", ""))
            elif t == "prior_preview_approve":
                r = self.prior_preview_approve(ev.get("quote", "先验镜不错"))
            elif t == "backend":
                r = self.backend_task(ev["kind"], ev["detail"])
            else:
                r = self._block(f"event:{t}", "未知事件类型")
            results.append({"event": ev, "result": r, "stage_after": self.stage,
                            "confirmations_after": self.confirmations()})
        return results

    def log_text(self) -> str:
        lines = []
        for e in self.log:
            mark = " [问用户]" if e["asked_user"] else ""
            lines.append(f"#{e['seq']:03d} [{e['kind']}] stage={e['stage']}{mark} {e['detail']}")
        return "\n".join(lines)


if __name__ == "__main__":
    demo = Orchestrator("demo")
    demo.run_script([
        {"type": "idea", "text": "深夜食堂的猫，治愈向"},
        {"type": "confirm", "target": "C1", "quote": "方向可以"},
        {"type": "confirm", "target": "both_C2_C3", "quote": "都行"},
        {"type": "confirm", "target": "C4", "quote": "就这样"},
    ])
    print(demo.log_text())
    print(json.dumps(demo.snapshot(), ensure_ascii=False, indent=2))
