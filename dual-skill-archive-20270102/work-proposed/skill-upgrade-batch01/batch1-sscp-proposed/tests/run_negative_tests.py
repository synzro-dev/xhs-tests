#!/usr/bin/env python3
"""SSCP 12项负向测试 (PROPOSED v0.2.0) — 可复跑.
生成 tests/cases/<id>/input.json + run.log, 汇总 tests/NEGATIVE_TEST_REPORT.md.
自测 != 独立审计. 退出码: 全PASS=0, 否则=1.
"""
import copy, hashlib, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKER = os.path.join(ROOT, "checker", "sscp_check.py")
CASES = os.path.join(ROOT, "tests", "cases")

def canon(o): return json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
ZERO = "0" * 64

def log_entry(seq, event, role, level, identity, prev, **kw):
    e = {"seq": seq, "event": event, "role_id": role, "evidence_level": level,
         "identity": identity, "timestamp": "2027-01-02T12:00:00+08:00", "prev_hash": prev}
    e.update(kw)
    e["entry_hash"] = sha(prev + canon(e))
    return e

def base_package():
    dialogue = [{"dialogue_id": "D-S01-01", "shot_id": "S01", "speaker_asset_id": "CHAR-A",
                 "text_verbatim": "我们走吧，天快黑了。", "channel": "SYNC",
                 "voice_lock_ref": "VOICE-CHAR-A@v2", "est_duration_s": 2.4}]
    e1 = log_entry(1, "CALL_DISPATCHED", "director", "MODEL_EXECUTED", "agent-director-1", ZERO,
                   requirement="REQUIRED", executed_version="cinematic-director@test",
                   evidence_ref="calls/PRJ1-EP06-director-SCENE_PACKAGE-0001.result.json")
    e2 = log_entry(2, "NOT_CALLED_OPTIONAL", "external_review", "NOT_CALLED", "producer_orchestrator",
                   e1["entry_hash"], requirement="OPTIONAL", reason="本集未发起外部评审")
    role = lambda rid, name, req, trig: {
        "role_id": rid, "role_name": name, "responsibility_boundary": name + "职责边界",
        "requirement": req, "trigger_condition": trig, "executor_identity": "agent-" + rid,
        "executed_version": "test-v1", "call_evidence_ref": "call_log", "output_evidence_ref": "outputs",
        "acceptance_owner": "producer_approval"}
    return {
        "registry": {"roles": [role("director", "导演", "REQUIRED", "G0批准后"),
                               role("external_review", "外部评审", "OPTIONAL", "按需")]},
        "call_log": [e1, e2],
        "envelope": {
            "protocol": "SSCP/0.2.0-proposed", "call_id": "PRJ1-EP06-director-SCENE_PACKAGE-0001",
            "idempotency_key": "idem-0001", "project_id": "PRJ1", "episode_id": "EP06",
            "scene_ids": ["S01"], "shot_ids": ["S01"],
            "caller": {"role_id": "producer_orchestrator", "identity": "agent-producer"},
            "callee": {"role_id": "director", "identity": "agent-director-1",
                       "skill": "cinematic-director", "executed_version": "test-v1"},
            "mode": "SCENE_PACKAGE", "gate_context": {"from_gate": "G0", "to_gate": "G1", "gate_node": "G1-A"},
            "input_freeze": [{"kind": "locked_script", "path": "EP06-script-v3.md", "version": "v3",
                              "sha256": sha("locked-script-v3")}],
            "frozen_dialogue_sha256": sha(canon(dialogue)), "no_dialogue": False,
            "dialogue_block": dialogue,
            "voice_lock_block": [{"voice_lock_ref": "VOICE-CHAR-A@v2", "asset_id": "CHAR-A",
                                  "descriptor_verbatim": "VOICE_LOCK_CHAR_A_v2", "sha256": sha("voice-a")}],
            "constraints": {"aspect_ratio": [9, 16], "adapter": "H3",
                            "forbidden_changes": ["locked_dialogue"]},
            "expected_outputs": ["D01", "D02"],
            "created_at": "2027-01-02T12:00:00+08:00", "created_by": "agent-producer"},
        "output": {"protocol": "SSCP/0.2.0-proposed",
                   "call_id": "PRJ1-EP06-director-SCENE_PACKAGE-0001", "status": "REVIEW",
                   "input_freeze_echo": [{"kind": "locked_script", "sha256": sha("locked-script-v3")}],
                   "outputs": [{"doc_id": "D01", "path": "EP06-D01.md", "version": "v1", "sha256": sha("d01")},
                               {"doc_id": "D02", "path": "EP06-D02.md", "version": "v1", "sha256": sha("d02")}],
                   "producer_approval_required": True,
                   "completed_at": "2027-01-02T12:30:00+08:00",
                   "executor": {"role_id": "director", "identity": "agent-director-1", "kind": "skill"}},
        "continuity": {
            "props": [{"prop_id": "PROP-UMBRELLA", "initial_holder": "CHAR-A", "initial_hand": "RIGHT",
                       "initial_position": "CHAR-A 身侧", "final_disposition": "CHAR-B 带走",
                       "shots": [{"shot_id": "S01", "holder": "CHAR-A", "hand": "RIGHT"},
                                 {"shot_id": "S02", "holder": "CHAR-B", "hand": "LEFT"}],
                       "transfers": [{"from_holder": "CHAR-A", "to_holder": "CHAR-B",
                                      "from_hand": "RIGHT", "to_hand": "LEFT", "at_shot_id": "S02"}]}],
            "hand_actions": [{"action_id": "HA-01", "shot_id": "S02", "character": "CHAR-B",
                              "prop_id": "PROP-UMBRELLA", "hand_before": "NONE",
                              "hand_during": "LEFT", "hand_after": "LEFT",
                              "transfer_event_ref": "PROP-UMBRELLA@S02"}],
            "time_triggers": [{"event_id": "EV-01", "shot_id": "S01",
                               "primary_trigger_type": "ACTION_STATE",
                               "trigger_action_condition": "CHAR-A 转身后"}]},
        "review_records": [{"review_id": "REV-01", "subject": "EP06-D01.md", "subject_sha256": sha("d01"),
                            "producer_identity": "agent-director-1", "reviewer_identity": "agent-reviewer-1",
                            "rule_version": "SSCP/0.2.0-proposed",
                            "checks": [{"name": "dialogue_verbatim", "result": "PASS"}],
                            "defect_return_basis": None,
                            "reviewed_at": "2027-01-02T13:00:00+08:00", "final_status": "ACCEPTED"}],
        "writes": [{"path": "EP06-D01.md", "writer_identity": "agent-director-1", "writer_role_id": "director"}],
        "gate": {"from_gate": "G0", "advance_to": "G1",
                 "approvals": [{"gate": "G0", "approved": True, "approver_role": "producer_approval",
                                "subject_sha256": sha("locked-script-v3")}]},
    }

def dialogue_scope_declared():
    types = [("DIALOGUE","MUST_REPRODUCE"),("DIRECTOR_DESIGN_D01_D03","REVIEW_ONLY"),
             ("STORYBOARD_D04_D06","REVIEW_ONLY"),("KEYFRAME_D07","REVIEW_ONLY"),
             ("PROMPT_D08","MUST_REPRODUCE"),("GENERATED_MEDIA","MUST_REPRODUCE"),
             ("EDIT_FILM","MUST_REPRODUCE"),("RELEASE_PACKAGE","REVIEW_ONLY")]
    return [{"object_type": t, "impact": i, "scene_ids": ["S01"], "shot_ids": ["S01"],
             "dialogue_ids": ["D-S01-01"]} for t, i in types]

def build_cases():
    cases = []
    def add(cid, title, mutate, expect_verdict, expect_code=None, extra=None):
        pkg = base_package(); mutate(pkg)
        cases.append({"id": cid, "title": title, "pkg": pkg,
                      "expect_verdict": expect_verdict, "expect_code": expect_code, "extra": extra})

    def m1(p):
        e1 = log_entry(1, "CALL_CREATED", "director", "SKILL_READ", "agent-director-1", ZERO,
                       requirement="REQUIRED", evidence_ref="read cinematic-director SKILL.md")
        e2 = log_entry(2, "NOT_CALLED_OPTIONAL", "external_review", "NOT_CALLED",
                       "producer_orchestrator", e1["entry_hash"], requirement="OPTIONAL", reason="未发起")
        p["call_log"] = [e1, e2]
    add("01_required_director_not_called", "必需导演未真实调用（仅SKILL_READ）→ G1 BLOCK",
        m1, "BLOCK", "REQUIRED_ROLE_NOT_EXECUTED")
    add("02_optional_not_called", "可选岗位未调用如实登记 → 不BLOCK",
        lambda p: None, "PASS")
    def m3(p):
        p["envelope"]["dialogue_block"] = []
        p["envelope"]["frozen_dialogue_sha256"] = sha(canon([]))
    add("03_missing_locked_dialogue", "输入缺锁定台词原文 → 禁发送 BLOCK", m3, "BLOCK", "DIALOGUE_MISSING")
    def m4(p): p["envelope"]["frozen_dialogue_sha256"] = sha("some-other-dialogue")
    add("04_dialogue_sha_mismatch", "台词SHA与冻结凭证不一致 → BLOCK", m4, "BLOCK", "DIALOGUE_SHA_MISMATCH")
    def m5(p):
        p["continuity"]["props"][0]["shots"] = [
            {"shot_id": "S01", "holder": "CHAR-A", "hand": "RIGHT"},
            {"shot_id": "S01", "holder": "CHAR-B", "hand": "LEFT"},
            {"shot_id": "S02", "holder": "CHAR-B", "hand": "LEFT"}]
    add("05_prop_holder_conflict", "道具同镜持有冲突 → BLOCK", m5, "BLOCK", "PROP_HOLDER_CONFLICT")
    def m6(p): p["continuity"]["props"][0]["transfers"] = []
    add("06_unregistered_hand_change", "未登记换手 → BLOCK", m6, "BLOCK", "UNREGISTERED_HAND_CHANGE")
    def m7(p):
        p["continuity"]["time_triggers"] = [{"event_id": "EV-01", "shot_id": "S01",
            "primary_trigger_type": "ABSOLUTE_TIME", "trigger_seconds": 3.0,
            "trigger_action_condition": "CHAR-A 转身后"}]
    add("07_time_trigger_mixed", "时间触发秒数与动作条件混写 → BLOCK", m7, "BLOCK", "TIME_TRIGGER_MIXED")
    def m8(p): p["output"]["status"] = "APPROVED"
    add("08_director_self_approved", "导演自标APPROVED → 拒绝 BLOCK", m8, "BLOCK", "DIRECTOR_SELF_APPROVED")
    def m9(p):
        p["change"] = {"change_id": "CHG-01", "changed_type": "DIALOGUE",
                       "hit_keys": {"scene_ids": ["S01"], "shot_ids": ["S01"],
                                    "dialogue_ids": ["D-S01-01"]},
                       "declared_invalidated": dialogue_scope_declared()}
    def x9(result):
        scope = result.get("invalidation_scope") or []
        types = {s["object_type"]: s["impact"] for s in scope}
        ok = (types.get("PROMPT_D08") == "MUST_REPRODUCE"
              and types.get("DIRECTOR_DESIGN_D01_D03") == "REVIEW_ONLY"
              and "SCRIPT" not in types and "CHARACTER_ASSET" not in types
              and len(scope) == 8
              and all(s["shot_ids"] == ["S01"] and s["dialogue_ids"] == ["D-S01-01"] for s in scope))
        return ok, f"失效范围={json.dumps(scope, ensure_ascii=False)}"
    add("09_dialogue_change_scope", "上游台词变化仅受影响下游失效（精确到镜/台词ID）",
        m9, "PASS", None, x9)
    def m10(p):
        p["writes"].append({"path": "EP06-D01.md", "writer_identity": "agent-other-2",
                            "writer_role_id": "coordinator"})
    add("10_single_writer_conflict", "双Agent同写一文件 → 拒绝 BLOCK", m10, "BLOCK", "SINGLE_WRITER_CONFLICT")
    def m11(p): p["review_records"][0]["reviewer_identity"] = "agent-director-1"
    add("11_reviewer_equals_producer", "复核者=生产者 → 不算独立复核 BLOCK", m11, "BLOCK", "REVIEW_NOT_INDEPENDENT")
    def m12(p): p["gate"]["approvals"] = []
    add("12_gate_advance_without_approval", "未审批推进Gate → BLOCK", m12, "BLOCK", "GATE_ADVANCE_WITHOUT_APPROVAL")
    return cases

def main():
    os.makedirs(CASES, exist_ok=True)
    rows, all_pass = [], True
    for case in build_cases():
        cdir = os.path.join(CASES, case["id"]); os.makedirs(cdir, exist_ok=True)
        ipath = os.path.join(cdir, "input.json")
        with open(ipath, "w", encoding="utf-8") as f:
            json.dump(case["pkg"], f, ensure_ascii=False, indent=2)
        proc = subprocess.run([sys.executable, CHECKER, "--package", ipath, "--json"],
                              capture_output=True, text=True)
        log_text = f"$ python3 checker/sscp_check.py --package tests/cases/{case['id']}/input.json --json\n" \
                   f"exit_code={proc.returncode}\n{proc.stdout}{proc.stderr}"
        with open(os.path.join(cdir, "run.log"), "w", encoding="utf-8") as f: f.write(log_text)
        try: result = json.loads(proc.stdout)
        except Exception: result = {"verdict": "ERROR", "blocks": []}
        codes = [b["code"] for b in result.get("blocks", [])]
        ok = result.get("verdict") == case["expect_verdict"]
        if case["expect_code"]: ok = ok and case["expect_code"] in codes
        if case["expect_verdict"] == "PASS": ok = ok and proc.returncode == 0
        else: ok = ok and proc.returncode != 0
        extra_note = ""
        if case["extra"]:
            xok, extra_note = case["extra"](result); ok = ok and xok
        all_pass = all_pass and ok
        rows.append({**case, "actual_verdict": result.get("verdict"), "codes": codes,
                     "exit_code": proc.returncode, "pass": ok, "extra_note": extra_note})
        print(f"{'PASS' if ok else 'FAIL'} {case['id']} expect={case['expect_verdict']}"
              f" actual={result.get('verdict')} codes={codes} exit={proc.returncode}")
    lines = ["# SSCP 负向测试报告（PROPOSED v0.2.0）", "",
             "> 自测 ≠ 独立审计；独立复核状态 PENDING。本报告由 `tests/run_negative_tests.py` 实跑生成，可复跑。",
             "> 机检：`checker/sscp_check.py`（纯标准库，fail-closed，BLOCK 退出码非 0）。", "",
             "| # | 测试 | 预期 | 实际 | 原因码 | 退出码 | 结果 | 输入 | 日志 |",
             "|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        lines.append(f"| {i} | {r['title']} | {r['expect_verdict']}"
                     f"{' / ' + r['expect_code'] if r['expect_code'] else ''} | {r['actual_verdict']} "
                     f"| {', '.join(r['codes']) or '—'} | {r['exit_code']} "
                     f"| {'PASS' if r['pass'] else 'FAIL'} "
                     f"| `tests/cases/{r['id']}/input.json` | `tests/cases/{r['id']}/run.log` |")
    lines += ["", "## 证据摘录", ""]
    for r in rows:
        lines.append(f"- **{r['id']}**：预期 {r['expect_verdict']}"
                     f"{'（' + r['expect_code'] + '）' if r['expect_code'] else ''}，"
                     f"实际 {r['actual_verdict']}，原因码 {r['codes'] or '无'}，退出码 {r['exit_code']}，"
                     f"输入 `tests/cases/{r['id']}/input.json`，日志 `tests/cases/{r['id']}/run.log`。"
                     + (f" {r['extra_note']}" if r["extra_note"] else ""))
    lines += ["", f"汇总：{sum(1 for r in rows if r['pass'])}/{len(rows)} PASS。"]
    with open(os.path.join(ROOT, "tests", "NEGATIVE_TEST_REPORT.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"TOTAL {sum(1 for r in rows if r['pass'])}/{len(rows)} PASS")
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())
