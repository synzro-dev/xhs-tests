#!/usr/bin/env python3
"""SSCP 机检 (PROPOSED v0.2.0) — 纯标准库, fail-closed.
用法: python3 sscp_check.py --package <package.json> [--json]
任一 P0 -> BLOCK + 原因码, 退出码 2; 全过 -> PASS, 退出码 0.
机检通过 != 协议生效 != 成片合格.
"""
import argparse, hashlib, json, re, string, sys

TYPES = ["SCRIPT","DIALOGUE","CHARACTER_ASSET","COSTUME","PROP_ASSET","SCENE_ASSET",
"COLOR","DIRECTOR_DESIGN_D01_D03","STORYBOARD_D04_D06","KEYFRAME_D07","PROMPT_D08",
"GENERATED_MEDIA","EDIT_FILM","RELEASE_PACKAGE"]
U,R,V = "UNAFFECTED","MUST_REPRODUCE","REVIEW_ONLY"
MATRIX = {
"SCRIPT":[R,R,U,U,U,U,V,R,R,R,R,R,R,R],
"DIALOGUE":[U,R,U,U,U,U,U,V,V,V,R,R,R,V],
"CHARACTER_ASSET":[U,U,R,V,U,U,V,U,V,R,R,R,R,V],
"COSTUME":[U,U,V,R,U,U,V,U,V,R,R,R,R,V],
"PROP_ASSET":[U,U,U,U,R,U,U,U,V,R,R,R,R,V],
"SCENE_ASSET":[U,U,U,U,U,R,V,U,V,R,R,R,R,V],
"COLOR":[U,U,U,U,U,V,R,V,U,R,R,R,R,V],
"DIRECTOR_DESIGN_D01_D03":[U,U,U,U,U,U,U,R,R,R,R,R,R,V],
"STORYBOARD_D04_D06":[U,U,U,U,U,U,U,U,R,R,R,R,R,V],
"KEYFRAME_D07":[U,U,U,U,U,U,U,U,U,R,R,R,R,V],
"PROMPT_D08":[U,U,U,U,U,U,U,U,U,U,R,R,R,V],
"GENERATED_MEDIA":[U,U,U,U,U,U,U,U,U,U,U,R,R,V],
"EDIT_FILM":[U,U,U,U,U,U,U,U,U,U,U,U,R,R],
"RELEASE_PACKAGE":[U,U,U,U,U,U,U,U,U,U,U,U,U,R],
}
GATES = ["G0","G1","G2","G3","G4"]
LEVEL_RANK = {"NOT_CALLED":0,"SKILL_READ":1,"SKILL_INVOKED":2,"MODEL_EXECUTED":3,"RESULT_ACCEPTED":4}
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
PUNCT = set(string.punctuation) | set("，。！？、；：「」『』《》〈〉…—·～")

def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",",":"))

def sha256_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def dialogue_sha(block):
    return sha256_text(canon(block))

class Checker:
    def __init__(self, pkg):
        self.pkg = pkg
        self.blocks = []
        self.notes = []
        self.invalidation_scope = None
    def block(self, code, detail):
        self.blocks.append((code, detail))
    def run(self):
        if not isinstance(self.pkg, dict) or not self.pkg:
            self.block("PACKAGE_EMPTY", "package 为空或非对象"); return
        self.check_registry_and_calls()
        self.check_envelope()
        self.check_output()
        self.check_continuity()
        self.check_reviews()
        self.check_writes()
        self.check_gate()
        self.check_change()

    def check_registry_and_calls(self):
        reg = self.pkg.get("registry"); log = self.pkg.get("call_log")
        if reg is None and log is None: return
        roles = (reg or {}).get("roles", [])
        req_fields = ["role_id","responsibility_boundary","requirement","trigger_condition",
                      "executor_identity","executed_version","call_evidence_ref",
                      "output_evidence_ref","acceptance_owner"]
        for role in roles:
            for f in req_fields:
                if f not in role or role[f] in (None, ""):
                    self.block("REGISTRY_FIELD_MISSING", "岗位 %s 缺字段 %s" % (role.get("role_id","?"), f))
            if role.get("requirement") not in ("REQUIRED","OPTIONAL"):
                self.block("REGISTRY_REQUIREMENT_INVALID", "岗位 %s requirement 非法" % role.get("role_id"))
        log = log or []
        prev = None
        for i, e in enumerate(log):
            lvl = e.get("evidence_level")
            if lvl not in LEVEL_RANK:
                self.block("EVIDENCE_LEVEL_INVALID", "call_log[%d] evidence_level=%r" % (i, lvl))
            if lvl in ("MODEL_EXECUTED","RESULT_ACCEPTED") and not e.get("evidence_ref"):
                self.block("EVIDENCE_REF_MISSING", "call_log[%d] %s 记 %s 无真实证据引用" % (i, e.get("role_id"), lvl))
            if "entry_hash" in e and "prev_hash" in e:
                if prev is not None and e["prev_hash"] != prev:
                    self.block("CALL_LOG_CHAIN_BROKEN", "call_log[%d] prev_hash 与上一行 entry_hash 不符" % i)
                body = {k:v for k,v in e.items() if k != "entry_hash"}
                if sha256_text(e["prev_hash"] + canon(body)) != e["entry_hash"]:
                    self.block("CALL_LOG_HASH_MISMATCH", "call_log[%d] entry_hash 对账失败" % i)
                prev = e["entry_hash"]
        best = {}
        for e in log:
            rid = e.get("role_id"); rank = LEVEL_RANK.get(e.get("evidence_level"), 0)
            if rid: best[rid] = max(best.get(rid, 0), rank)
        for role in roles:
            rid = role.get("role_id"); triggered = role.get("triggered", True)
            if role.get("requirement") == "REQUIRED" and triggered:
                if best.get(rid, 0) < LEVEL_RANK["MODEL_EXECUTED"]:
                    self.block("REQUIRED_ROLE_NOT_EXECUTED",
                        "REQUIRED 岗位 %s 无 MODEL_EXECUTED 级证据（最高 rank=%d；SKILL_READ≠调用）" % (rid, best.get(rid,0)))
            elif role.get("requirement") == "OPTIONAL":
                entries = [e for e in log if e.get("role_id") == rid]
                if not entries:
                    self.block("OPTIONAL_UNREGISTERED", "OPTIONAL 岗位 %s 未调用且未登记" % rid)
                elif all(e.get("evidence_level") == "NOT_CALLED" for e in entries):
                    if not any(e.get("reason") for e in entries):
                        self.block("OPTIONAL_UNREGISTERED", "OPTIONAL 岗位 %s 登记未调用但缺原因" % rid)
                    else:
                        self.notes.append("OPTIONAL %s 未调用已登记，不阻塞" % rid)

    def check_envelope(self):
        env = self.pkg.get("envelope")
        if env is None: return
        for f in ["protocol","call_id","idempotency_key","project_id","episode_id","caller",
                  "callee","mode","gate_context","input_freeze","dialogue_block",
                  "voice_lock_block","constraints","expected_outputs","created_at","created_by"]:
            if f not in env or env[f] in (None, ""):
                self.block("ENVELOPE_INCOMPLETE", "信封缺必填字段 %s" % f)
        for item in env.get("input_freeze", []):
            if not SHA_RE.match(str(item.get("sha256",""))):
                self.block("FREEZE_SHA_INVALID", "input_freeze %s sha256 格式非法" % item.get("kind"))
        block = env.get("dialogue_block") or []
        if not block and not env.get("no_dialogue"):
            self.block("DIALOGUE_MISSING", "缺锁定台词原文且未显式 no_dialogue，禁止发送")
        speakers = set()
        for d in block:
            txt = (d.get("text_verbatim") or "").strip()
            speakers.add(d.get("speaker_asset_id"))
            if d.get("channel") == "SYNC" and (not txt or all(c in PUNCT or c.isspace() for c in txt)):
                self.block("DIALOGUE_EMPTY_OR_PUNCT", "台词 %s 原文为空或纯标点" % d.get("dialogue_id"))
            if not d.get("voice_lock_ref"):
                self.block("VOICE_LOCK_MISSING", "台词 %s 缺 voice_lock_ref" % d.get("dialogue_id"))
        frozen = env.get("frozen_dialogue_sha256")
        if frozen:
            if not SHA_RE.match(str(frozen)):
                self.block("FREEZE_SHA_INVALID", "frozen_dialogue_sha256 格式非法")
            elif dialogue_sha(block) != frozen:
                self.block("DIALOGUE_SHA_MISMATCH", "台词原文 SHA 与冻结凭证不一致")
        vl_assets = {v.get("asset_id") for v in env.get("voice_lock_block", [])}
        for s in speakers:
            if s and s not in vl_assets:
                self.block("VOICE_LOCK_MISSING", "说话人 %s 无 VOICE_LOCK 登记" % s)
        for v in env.get("voice_lock_block", []):
            if not (v.get("descriptor_verbatim") or "").strip():
                self.block("VOICE_LOCK_MISSING", "VOICE_LOCK %s descriptor 为空" % v.get("voice_lock_ref"))

    def check_output(self):
        out = self.pkg.get("output")
        if out is None: return
        status = out.get("status")
        if status == "APPROVED":
            self.block("DIRECTOR_SELF_APPROVED",
                "生产岗位 %s 自标 APPROVED 被拒绝；APPROVED 仅制作人审批给出" % (out.get("executor") or {}).get("role_id","?"))
        elif status not in ("DRAFT","REVIEW","REVISION","REJECTED"):
            self.block("OUTPUT_STATUS_INVALID", "status=%r 不在契约枚举内" % status)
        if status == "REJECTED" and not (out.get("failure") or {}).get("return_to"):
            self.block("OUTPUT_FAILURE_INCOMPLETE", "REJECTED 缺 failure.return_to")
        env = self.pkg.get("envelope") or {}
        expected = set(env.get("expected_outputs", []))
        got = {o.get("doc_id") for o in out.get("outputs", [])}
        if expected and not expected.issubset(got):
            self.block("OUTPUT_INCOMPLETE", "outputs 缺 %s" % sorted(expected-got))
        freeze = {i.get("kind"): i.get("sha256") for i in env.get("input_freeze", [])}
        for echo in out.get("input_freeze_echo", []):
            if echo.get("kind") in freeze and freeze[echo["kind"]] != echo.get("sha256"):
                self.block("FREEZE_ECHO_MISMATCH", "input_freeze_echo %s 与信封冻结 SHA 不一致" % echo.get("kind"))

    def check_continuity(self):
        cont = self.pkg.get("continuity")
        if cont is None: return
        for prop in cont.get("props", []):
            pid = prop.get("prop_id")
            for f in ["prop_id","initial_holder","initial_hand","initial_position","final_disposition"]:
                if not prop.get(f):
                    self.block("CONTINUITY_BASELINE_MISSING", "道具 %s 缺基线字段 %s" % (pid, f))
            shots = prop.get("shots", [])
            by_shot = {}
            for s in shots:
                by_shot.setdefault(s.get("shot_id"), []).append(s)
            for shot_id, entries in by_shot.items():
                holders = {e.get("holder") for e in entries}
                if len(holders) > 1:
                    self.block("PROP_HOLDER_CONFLICT",
                        "道具 %s 在镜 %s 同镜多个持有者 %s" % (pid, shot_id, sorted(map(str,holders))))
            transfers = prop.get("transfers", [])
            def has_transfer(frm, to, at_shot):
                return any(t.get("from_holder")==frm and t.get("to_holder")==to
                           and t.get("at_shot_id")==at_shot for t in transfers)
            prev = None; seen = []
            for s in shots:
                if s.get("shot_id") in seen: continue
                seen.append(s.get("shot_id"))
                if prev is not None and (s.get("holder") != prev.get("holder") or s.get("hand") != prev.get("hand")):
                    if not has_transfer(prev.get("holder"), s.get("holder"), s.get("shot_id")):
                        self.block("UNREGISTERED_HAND_CHANGE",
                            "道具 %s 镜 %s->%s 持有/手别 %s/%s->%s/%s 无转交事件登记" % (
                            pid, prev.get("shot_id"), s.get("shot_id"), prev.get("holder"),
                            prev.get("hand"), s.get("holder"), s.get("hand")))
                prev = s
        for a in cont.get("hand_actions", []):
            hands = [a.get("hand_before"), a.get("hand_during"), a.get("hand_after")]
            if len(set(hands)) > 1 and not a.get("transfer_event_ref"):
                self.block("HAND_ACTION_UNRECONCILED",
                    "双手动作 %s 前中后手别 %s 变化无转交/拿放事件对账" % (a.get("action_id"), hands))
        field_of = {"ABSOLUTE_TIME":"trigger_seconds","EVENT_COUNT":"trigger_event_count",
                    "ACTION_STATE":"trigger_action_condition","EXTERNAL_SIGNAL":"trigger_external_signal"}
        for t in cont.get("time_triggers", []):
            filled = [f for f in field_of.values() if t.get(f) is not None]
            if len(filled) > 1:
                self.block("TIME_TRIGGER_MIXED",
                    "事件 %s 主触发混写 %s（秒数与动作条件等不得并列为主触发）" % (t.get("event_id"), filled))
            ptype = t.get("primary_trigger_type")
            if ptype not in field_of:
                self.block("TIME_TRIGGER_TYPE_INVALID", "事件 %s 触发类型 %r 非法" % (t.get("event_id"), ptype))
            elif filled and filled != [field_of[ptype]]:
                self.block("TIME_TRIGGER_MIXED",
                    "事件 %s 主触发类型 %s 与填写字段 %s 不一致" % (t.get("event_id"), ptype, filled))

    def check_reviews(self):
        for r in self.pkg.get("review_records", []) or []:
            for f in ["review_id","subject","subject_sha256","producer_identity",
                      "reviewer_identity","rule_version","checks","reviewed_at","final_status"]:
                if r.get(f) in (None, "", []):
                    self.block("REVIEW_RECORD_INCOMPLETE", "复核记录 %s 缺 %s" % (r.get("review_id","?"), f))
            if r.get("producer_identity") and r.get("producer_identity") == r.get("reviewer_identity"):
                self.block("REVIEW_NOT_INDEPENDENT",
                    "复核记录 %s 复核者=生产者（%s），不算独立复核" % (r.get("review_id"), r.get("reviewer_identity")))
            if r.get("subject_sha256") and not SHA_RE.match(str(r["subject_sha256"])):
                self.block("REVIEW_SUBJECT_SHA_INVALID", "复核记录 %s 被复核对象 SHA 格式非法" % r.get("review_id"))
            if r.get("final_status") in ("REVISION","REJECTED") and not r.get("defect_return_basis"):
                self.block("REVIEW_RECORD_INCOMPLETE", "复核记录 %s 退回缺缺陷退回依据" % r.get("review_id"))

    def check_writes(self):
        by_path = {}
        for w in self.pkg.get("writes", []) or []:
            by_path.setdefault(w.get("path"), set()).add(w.get("writer_identity"))
        for path, writers in by_path.items():
            if len(writers) > 1:
                self.block("SINGLE_WRITER_CONFLICT",
                    "文件 %s 被多个写入者同写 %s，拒绝" % (path, sorted(map(str,writers))))

    def check_gate(self):
        gate = self.pkg.get("gate")
        if gate is None: return
        frm, to = gate.get("from_gate"), gate.get("advance_to")
        if frm not in GATES or to not in GATES:
            self.block("GATE_INVALID", "gate from=%r advance_to=%r 非法" % (frm, to)); return
        if GATES.index(to) > GATES.index(frm):
            ok = any(a.get("gate") == frm and a.get("approved") is True
                     and a.get("approver_role") == "producer_approval"
                     and SHA_RE.match(str(a.get("subject_sha256","")))
                     for a in gate.get("approvals", []))
            if not ok:
                self.block("GATE_ADVANCE_WITHOUT_APPROVAL",
                    "未获 %s 制作人审批（绑定SHA）即推进至 %s，拦截" % (frm, to))

    def check_change(self):
        ch = self.pkg.get("change")
        if ch is None: return
        ctype = ch.get("changed_type")
        if ctype not in MATRIX:
            self.block("CHANGE_TYPE_INVALID", "changed_type=%r 不在14类内" % ctype); return
        keys = ch.get("hit_keys") or {}
        scene_ids = keys.get("scene_ids", []); shot_ids = keys.get("shot_ids", []); dlg_ids = keys.get("dialogue_ids", [])
        if not (scene_ids or shot_ids or dlg_ids):
            self.block("INVALIDATION_SCOPE_UNBOUNDED", "变更无场次/镜头/台词命中键，整集无理由全失效被拒绝"); return
        scope = [{"object_type": col, "impact": impact, "scene_ids": scene_ids,
                  "shot_ids": shot_ids, "dialogue_ids": dlg_ids}
                 for col, impact in zip(TYPES, MATRIX[ctype]) if impact != U]
        self.invalidation_scope = scope
        declared = ch.get("declared_invalidated")
        if declared is not None:
            declared_types = {d.get("object_type") for d in declared}
            missing = [s["object_type"] for s in scope if s["object_type"] not in declared_types]
            if missing:
                self.block("INVALIDATION_DOWNSTREAM_MISSING", "失效登记漏下游 %s" % missing)
            extra = [d.get("object_type") for d in declared
                     if d.get("object_type") not in {s["object_type"] for s in scope}]
            if extra:
                self.notes.append("失效登记含矩阵外对象 %s（须另行说明理由）" % extra)

def main():
    ap = argparse.ArgumentParser(description="SSCP 机检 (PROPOSED, fail-closed)")
    ap.add_argument("--package", required=True, help="package JSON 文件路径")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出结果")
    args = ap.parse_args()
    try:
        with open(args.package, encoding="utf-8") as f:
            pkg = json.load(f)
    except Exception as e:
        print("BLOCK PACKAGE_UNREADABLE %s" % e); return 2
    c = Checker(pkg); c.run()
    verdict = "BLOCK" if c.blocks else "PASS"
    if args.json:
        print(json.dumps({"verdict": verdict,
                          "blocks": [{"code": k, "detail": v} for k, v in c.blocks],
                          "notes": c.notes, "invalidation_scope": c.invalidation_scope},
                         ensure_ascii=False, indent=2))
    else:
        for note in c.notes: print("NOTE %s" % note)
        if c.invalidation_scope is not None:
            print("INVALIDATION_SCOPE " + json.dumps(c.invalidation_scope, ensure_ascii=False))
        for code, detail in c.blocks:
            print("BLOCK %s %s" % (code, detail))
        print(verdict)
    return 2 if c.blocks else 0

if __name__ == "__main__":
    sys.exit(main())
