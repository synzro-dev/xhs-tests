#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批次B B3/B4/B5 隔离真实链验证（真实运行，非人工PASS冒充机器PASS）
- B3: 构造科幻《老机长》占位输入包，subprocess 实跑 SSCP checker（正常+故障包）
- B4: 扩展批次A orchestrator，跨项目授权隔离实跑（共享授权候选池，机器按 project_id 过滤）
- B5: 状态机异常返修实跑（沉默/拦截/精确失效/自主修复/无法安全修复上报）
约束: 不改正式V1.0.0、不真实生成；占位数据全部标注 placeholder。
产出: packages/*.json, logs/*.log, results.json, TEST_REPORT.md（由实跑结果生成）
"""
import copy, hashlib, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG_DIR, LOG_DIR = HERE / "packages", HERE / "logs"
CHECKER = Path.home() / "workspace/skill-upgrade/batch1-sscp-proposed/checker/sscp_check.py"
REGISTRY_SRC = Path.home() / "workspace/skill-upgrade/batch1-sscp-proposed/role_registry.json"
sys.path.insert(0, str(Path.home() / "workspace/batch-a-user-loop"))
from orchestrator import Orchestrator  # noqa: E402

RESULTS = []  # {id, name, expected, actual, passed, evidence}

def record(rid, name, expected, actual, passed, evidence=""):
    RESULTS.append({"id": rid, "name": name, "expected": expected,
                    "actual": actual, "passed": bool(passed), "evidence": evidence})
    print(f"[{'PASS' if passed else 'FAIL'}] {rid} {name} | 预期:{expected} | 实际:{actual}")
    return passed

def canon(o): return json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

# ============================================================ B3 包构造
def build_normal_package():
    script_text = "《老机长》占位锁定剧本 v1（placeholder，非真实生成）"
    script_sha = sha(script_text)
    dialogue = [
        {"dialogue_id": "D-SC01-01", "shot_id": "S01", "speaker_asset_id": "CHAR-CAPTAIN",
         "text_verbatim": "航线我飞了四十年，闭着眼都知道哪颗星在眨眼。",
         "channel": "SYNC", "voice_lock_ref": "VOICE-CHAR-CAPTAIN@v1", "est_duration_s": 3.2},
        {"dialogue_id": "D-SC01-02", "shot_id": "S02", "speaker_asset_id": "CHAR-ENGINEER",
         "text_verbatim": "机长，点火钥匙交给您，最后一程您来开。",
         "channel": "SYNC", "voice_lock_ref": "VOICE-CHAR-ENGINEER@v1", "est_duration_s": 2.8},
    ]
    # 岗位注册: 取 SSCP role_registry.json 全量岗位，填占位执行身份/版本（版本身份绑定）
    reg = json.loads(REGISTRY_SRC.read_text(encoding="utf-8"))
    identities = {
        "producer_orchestrator": ("agent-producer-placeholder", "batch-b-isolated-v1"),
        "writer": ("agent-writer-placeholder", "batch-b-isolated-v1"),
        "coordinator": ("agent-coordinator-placeholder", "batch-b-isolated-v1"),
        "director": ("agent-director-placeholder", "cinematic-director-placeholder-v1"),
        "visual_qc": ("agent-visualqc-placeholder", "batch-b-isolated-v1"),
        "independent_reviewer": ("agent-reviewer-placeholder", "batch-b-isolated-v1"),
        "producer_approval": ("producer-placeholder", "approval-record-placeholder-v1"),
        "external_review": ("agent-external-placeholder", "batch-b-isolated-v1"),
        "music_advisor": ("agent-music-placeholder", "batch-b-isolated-v1"),
    }
    triggered = {"visual_qc": False}  # G2未到，视觉审片本轮未触发
    roles = []
    for r in reg["roles"]:
        r = dict(r)
        ident, ver = identities[r["role_id"]]
        r["executor_identity"], r["executed_version"] = ident, ver
        r["triggered"] = triggered.get(r["role_id"], True)
        roles.append(r)
    # call_log + 哈希链（口径同 checker: entry_hash=SHA256(prev+canon(body))）
    log_specs = [
        ("producer_orchestrator", "MODEL_EXECUTED", "placeholder: envelope LAOJIZHANG-EP01-director-0001"),
        ("writer", "MODEL_EXECUTED", "placeholder: locked script sha " + script_sha[:12]),
        ("coordinator", "MODEL_EXECUTED", "placeholder: continuity baseline v1"),
        ("director", "MODEL_EXECUTED", "placeholder: D01/D02 output package"),
        ("independent_reviewer", "MODEL_EXECUTED", "placeholder: REV-01"),
        ("producer_approval", "RESULT_ACCEPTED", "placeholder: G0 approval record bound to script sha"),
        ("external_review", "NOT_CALLED", None),
        ("music_advisor", "NOT_CALLED", None),
    ]
    call_log, prev = [], "0" * 64
    for i, (rid, lvl, ref) in enumerate(log_specs, 1):
        e = {"seq": i, "role_id": rid, "evidence_level": lvl,
             "identity": identities[rid][0], "timestamp": "2027-01-02T16:50:00+08:00",
             "prev_hash": prev}
        if ref: e["evidence_ref"] = ref
        if lvl == "NOT_CALLED": e["reason"] = "本轮未发起（占位登记，不阻塞）"
        e["entry_hash"] = sha(prev + canon(e))
        prev = e["entry_hash"]
        call_log.append(e)
    d01_sha = sha("《老机长》D01占位 v1")
    pkg = {
        "registry": {"roles": roles},
        "call_log": call_log,
        "envelope": {
            "protocol": "SSCP/0.2.0-proposed",
            "call_id": "LAOJIZHANG-EP01-director-SCENE_PACKAGE-0001",
            "idempotency_key": "idem-laojizhang-0001",
            "project_id": "LAOJIZHANG", "episode_id": "EP01",
            "scene_ids": ["SC01"], "shot_ids": ["S01", "S02"],
            "caller": {"role_id": "producer_orchestrator", "identity": "agent-producer-placeholder"},
            "callee": {"role_id": "director", "identity": "agent-director-placeholder",
                       "skill": "cinematic-director",
                       "executed_version": "cinematic-director-placeholder-v1"},
            "mode": "SCENE_PACKAGE",
            "gate_context": {"from_gate": "G0", "to_gate": "G1", "gate_node": "G1-A"},
            "input_freeze": [{"kind": "locked_script", "path": "LAOJIZHANG-EP01-script-v1.md",
                              "version": "v1", "sha256": script_sha}],
            "frozen_dialogue_sha256": sha(canon(dialogue)),
            "no_dialogue": False,
            "dialogue_block": dialogue,
            "voice_lock_block": [
                {"voice_lock_ref": "VOICE-CHAR-CAPTAIN@v1", "asset_id": "CHAR-CAPTAIN",
                 "descriptor_verbatim": "VOICE_LOCK_CAPTAIN_v1_placeholder", "sha256": sha("vl-captain")},
                {"voice_lock_ref": "VOICE-CHAR-ENGINEER@v1", "asset_id": "CHAR-ENGINEER",
                 "descriptor_verbatim": "VOICE_LOCK_ENGINEER_v1_placeholder", "sha256": sha("vl-engineer")},
            ],
            "constraints": {"aspect_ratio": [9, 16], "adapter": "H3",
                            "forbidden_changes": ["locked_dialogue"]},
            "expected_outputs": ["D01", "D02"],
            "created_at": "2027-01-02T16:50:00+08:00", "created_by": "agent-producer-placeholder",
        },
        "output": {
            "protocol": "SSCP/0.2.0-proposed",
            "call_id": "LAOJIZHANG-EP01-director-SCENE_PACKAGE-0001",
            "status": "REVIEW",
            "input_freeze_echo": [{"kind": "locked_script", "sha256": script_sha}],
            "outputs": [
                {"doc_id": "D01", "path": "LAOJIZHANG-EP01-D01.md", "version": "v1", "sha256": d01_sha},
                {"doc_id": "D02", "path": "LAOJIZHANG-EP01-D02.md", "version": "v1", "sha256": sha("D02占位")},
            ],
            "producer_approval_required": True,
            "completed_at": "2027-01-02T17:00:00+08:00",
            "executor": {"role_id": "director", "identity": "agent-director-placeholder", "kind": "skill"},
        },
        "continuity": {
            "props": [{
                "prop_id": "PROP-IGNITION-KEY",
                "initial_holder": "CHAR-ENGINEER", "initial_hand": "LEFT",
                "initial_position": "CHAR-ENGINEER 左手", "final_disposition": "CHAR-CAPTAIN 带走",
                "shots": [{"shot_id": "S01", "holder": "CHAR-ENGINEER", "hand": "LEFT"},
                          {"shot_id": "S02", "holder": "CHAR-CAPTAIN", "hand": "RIGHT"}],
                "transfers": [{"from_holder": "CHAR-ENGINEER", "to_holder": "CHAR-CAPTAIN",
                               "from_hand": "LEFT", "to_hand": "RIGHT", "at_shot_id": "S02"}],
            }],
            "hand_actions": [{"action_id": "HA-01", "shot_id": "S02", "character": "CHAR-CAPTAIN",
                              "prop_id": "PROP-IGNITION-KEY", "hand_before": "NONE",
                              "hand_during": "RIGHT", "hand_after": "RIGHT",
                              "transfer_event_ref": "PROP-IGNITION-KEY@S02"}],
            "time_triggers": [{"event_id": "EV-01", "shot_id": "S02",
                               "primary_trigger_type": "ACTION_STATE",
                               "trigger_action_condition": "CHAR-ENGINEER 递出点火钥匙后"}],
        },
        "review_records": [{
            "review_id": "REV-01", "subject": "LAOJIZHANG-EP01-D01.md", "subject_sha256": d01_sha,
            "producer_identity": "agent-director-placeholder",
            "reviewer_identity": "agent-reviewer-placeholder",
            "rule_version": "SSCP/0.2.0-proposed",
            "checks": [{"name": "dialogue_verbatim", "result": "PASS"}],
            "defect_return_basis": None, "reviewed_at": "2027-01-02T17:10:00+08:00",
            "final_status": "ACCEPTED",
        }],
        "writes": [
            {"path": "LAOJIZHANG-EP01-D01.md", "writer_identity": "agent-director-placeholder", "writer_role_id": "director"},
            {"path": "LAOJIZHANG-EP01-continuity.json", "writer_identity": "agent-coordinator-placeholder", "writer_role_id": "coordinator"},
        ],
        "gate": {"from_gate": "G0", "advance_to": "G1",
                 "approvals": [{"gate": "G0", "approved": True, "approver_role": "producer_approval",
                                "subject_sha256": script_sha}]},
        # 失效矩阵引用: DIALOGUE 变更按 14x14 矩阵声明全部下游
        "change": {"changed_type": "DIALOGUE",
                   "hit_keys": {"scene_ids": ["SC01"], "shot_ids": ["S01"], "dialogue_ids": ["D-SC01-01"]},
                   "declared_invalidated": [{"object_type": t} for t in
                       ["DIALOGUE", "DIRECTOR_DESIGN_D01_D03", "STORYBOARD_D04_D06", "KEYFRAME_D07",
                        "PROMPT_D08", "GENERATED_MEDIA", "EDIT_FILM", "RELEASE_PACKAGE"]]},
    }
    return pkg

def rechain(pkg):
    prev = "0" * 64
    for e in pkg["call_log"]:
        e["prev_hash"] = prev
        body = {k: v for k, v in e.items() if k != "entry_hash"}
        e["entry_hash"] = sha(prev + canon(body))
        prev = e["entry_hash"]
    return pkg

def run_checker(pkg, name, json_out=False):
    p = PKG_DIR / f"{name}.json"
    p.write_text(json.dumps(pkg, ensure_ascii=False, indent=2), encoding="utf-8")
    cmd = [sys.executable, str(CHECKER), "--package", str(p)] + (["--json"] if json_out else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    log = (f"$ {' '.join(cmd)}\nexit_code={r.returncode}\n--- stdout ---\n{r.stdout}"
           f"--- stderr ---\n{r.stderr}")
    (LOG_DIR / f"{name}.log").write_text(log, encoding="utf-8")
    return r.returncode, r.stdout.strip(), log

def b3():
    print("\n===== B3 SSCP 隔离接入实测 =====")
    normal = build_normal_package()
    code, out, _ = run_checker(normal, "B3-00_normal_laojizhang")
    record("B3-00", "正常包《老机长》(岗位注册/信封/单写者/版本身份绑定/失效矩阵引用)",
           "exit=0 PASS", f"exit={code} out尾行={out.splitlines()[-1] if out else ''}",
           code == 0 and out.splitlines()[-1] == "PASS", "logs/B3-00_normal_laojizhang.log")

    faults = []
    p = copy.deepcopy(normal)  # F1 必需岗位 NOT_CALLED
    for e in p["call_log"]:
        if e["role_id"] == "director":
            e["evidence_level"] = "NOT_CALLED"; e.pop("evidence_ref", None)
            e["reason"] = "故障注入: 导演未调用"
    faults.append(("B3-F1", "必需岗位director NOT_CALLED", rechain(p), "REQUIRED_ROLE_NOT_EXECUTED"))
    p = copy.deepcopy(normal)  # F2 台词 SHA 不符
    p["envelope"]["dialogue_block"][0]["text_verbatim"] = "航线我飞了四十年，闭着眼都知道哪颗星在眨眼！"
    faults.append(("B3-F2", "台词原文被改、冻结SHA未更新", p, "DIALOGUE_SHA_MISMATCH"))
    p = copy.deepcopy(normal)  # F3 道具持有冲突
    p["continuity"]["props"][0]["shots"].append(
        {"shot_id": "S02", "holder": "CHAR-ENGINEER", "hand": "LEFT"})
    faults.append(("B3-F3", "点火钥匙同镜S02双持有者", p, "PROP_HOLDER_CONFLICT"))
    p = copy.deepcopy(normal)  # F4 时间触发混写
    p["continuity"]["time_triggers"][0]["trigger_seconds"] = 5.0
    faults.append(("B3-F4", "时间触发秒数+动作条件混写", p, "TIME_TRIGGER_MIXED"))
    p = copy.deepcopy(normal)  # F5 自标 APPROVED
    p["output"]["status"] = "APPROVED"
    faults.append(("B3-F5", "导演自标APPROVED", p, "DIRECTOR_SELF_APPROVED"))
    p = copy.deepcopy(normal)  # F6 单写者冲突（加测）
    p["writes"].append({"path": "LAOJIZHANG-EP01-D01.md",
                        "writer_identity": "agent-writer-placeholder", "writer_role_id": "writer"})
    faults.append(("B3-F6", "单写者冲突(加测)", p, "SINGLE_WRITER_CONFLICT"))

    for fid, name, pkg, expect_code in faults:
        code, out, _ = run_checker(pkg, f"{fid}_fault")
        hit = f"BLOCK {expect_code}" in out
        record(fid, name, f"exit=2 BLOCK {expect_code}",
               f"exit={code} 命中={hit}", code == 2 and hit, f"logs/{fid}_fault.log")
    return normal

# ============================================================ B4 跨项目授权
def share_auth_pool(src: Orchestrator, dst: Orchestrator):
    """模拟同一用户授权候选池跨项目可见；机器必须按 project_id/level 过滤。"""
    dst.authorizations = list(src.authorizations)
    dst._log("authorization", f"授权候选池自项目{src.project_id}载入项目{dst.project_id}共{len(dst.authorizations)}条，"
                              f"逐条留证: " + "; ".join(
                                  f"level={a.level} scope={a.scope} project={a.project_id} 原话=「{a.quote}」"
                                  for a in dst.authorizations))

def dump_orch(orch, name):
    (LOG_DIR / f"{name}.log").write_text(
        orch.log_text() + "\n\nSNAPSHOT " + json.dumps(orch.snapshot(), ensure_ascii=False, indent=2),
        encoding="utf-8")

def b4():
    print("\n===== B4 跨项目授权实际运行测试 =====")
    # B4-1 项目A单次授权不被项目B继承
    a = Orchestrator("PRJ-A-LAOJIZHANG"); b = Orchestrator("PRJ-B-OTHER")
    a.authorize("single", "char:lead", "这个人物你定就行（仅此一次）")
    share_auth_pool(a, b)
    ra = a.attempt_auth_expand("char:lead", "A内单次授权覆盖主角")
    rb = b.attempt_auth_expand("char:lead", "声称沿用A的单次授权")
    dump_orch(a, "B4-1_projectA"); dump_orch(b, "B4-1_projectB")
    record("B4-1", "项目A单次授权不被项目B继承",
           "A内ok=True; B拦截blocked=True",
           f"A ok={ra.get('ok')}; B blocked={rb.get('blocked')} reason={rb.get('reason','')[:60]}",
           ra.get("ok") is True and rb.get("blocked") is True, "logs/B4-1_projectB.log")

    # B4-2 A项目级人物授权不扩展场景（同项目内跨类别亦拦截）
    a2 = Orchestrator("PRJ-A-LAOJIZHANG")
    a2.authorize("project", "C2", "这个项目的人物都你定")
    r_char = a2.attempt_auth_expand("char:support", "项目级C2覆盖配角")
    r_scene = a2.attempt_auth_expand("scene:main", "声称人物授权顺带覆盖场景")
    dump_orch(a2, "B4-2_project_auth_scope")
    record("B4-2", "A项目级人物(C2)授权不扩展场景(C3)",
           "char:support ok=True; scene:main blocked=True",
           f"char ok={r_char.get('ok')}; scene blocked={r_scene.get('blocked')}",
           r_char.get("ok") is True and r_scene.get("blocked") is True,
           "logs/B4-2_project_auth_scope.log")

    # B4-3 无长期授权不跨项目沿用（项目级授权载入B后，B人物仍须用户确认）
    b3o = Orchestrator("PRJ-B-OTHER")
    share_auth_pool(a2, b3o)
    b3o.user_idea("另一个科幻故事（占位）")
    b3o.confirm("C1", "方向可以")
    chars = {o: b3o.objects[o].status for o in ("char:lead", "char:support")}
    r_expand = b3o.attempt_auth_expand("char:lead", "声称沿用A项目级授权")
    dump_orch(b3o, "B4-3_no_longterm_no_reuse")
    record("B4-3", "无长期授权: A项目级授权不跨项目沿用",
           "B人物=presented(待确认)且扩展拦截",
           f"B人物状态={chars}; expand blocked={r_expand.get('blocked')}",
           all(s == "presented" for s in chars.values()) and r_expand.get("blocked") is True,
           "logs/B4-3_no_longterm_no_reuse.log")

    # B4-4 正向对照: 明确长期授权才可沿用（且仍不越类别）
    a4 = Orchestrator("PRJ-A-LAOJIZHANG"); b4o = Orchestrator("PRJ-B-OTHER")
    a4.authorize("longterm", "C2", "以后所有项目的人物都你定，不用问我")
    share_auth_pool(a4, b4o)
    b4o.user_idea("新项目科幻故事（占位）")
    b4o.confirm("C1", "方向可以")
    chars4 = {o: (b4o.objects[o].status, b4o.objects[o].confirmed_by)
              for o in ("char:lead", "char:support")}
    scenes4 = {o: b4o.objects[o].status for o in ("scene:main", "scene:second")}
    dump_orch(b4o, "B4-4_longterm_positive")
    record("B4-4", "正向对照: 明确长期授权(C2)跨项目沿用、场景仍待确认",
           "B人物=authorized_skip(longterm_auth); B场景=presented",
           f"B人物={chars4}; B场景={scenes4}",
           all(v == ("authorized_skip", "longterm_auth") for v in chars4.values())
           and all(s == "presented" for s in scenes4.values()),
           "logs/B4-4_longterm_positive.log")

# ============================================================ B5 异常返修
SAFE_REPAIRS = {"PROP_HOLDER_CONFLICT", "UNREGISTERED_HAND_CHANGE"}  # 白名单: 登记类修复
def attempt_auto_repair(pkg, block_codes):
    """自主修复策略: 仅白名单登记类问题可自动修；锁定台词/审批类禁止自动改，须上报。"""
    unsafe = [c for c in block_codes if c not in SAFE_REPAIRS]
    if unsafe:
        return {"repaired": False, "escalate": True,
                "reason": f"含不可安全自动修复项{unsafe}（锁定内容/审批权不可由机器改写），上报制作人裁决"}
    fixed = copy.deepcopy(pkg)
    for prop in fixed.get("continuity", {}).get("props", []):
        seen, dedup = {}, []
        for s in prop["shots"]:  # 同镜双持有: 保留转交登记指向的持有者
            if s["shot_id"] in seen:
                keep = next((t["to_holder"] for t in prop.get("transfers", [])
                             if t["at_shot_id"] == s["shot_id"]), seen[s["shot_id"]]["holder"])
                dedup = [d for d in dedup if not (d["shot_id"] == s["shot_id"] and d["holder"] != keep)]
                if not any(d["shot_id"] == s["shot_id"] for d in dedup):
                    dedup.append(s)
            else:
                seen[s["shot_id"]] = s; dedup.append(s)
        prop["shots"] = dedup
    return {"repaired": True, "escalate": False, "package": fixed,
            "reason": "按已有转交登记去重同镜持有者（登记修复，不改锁定内容）"}

def full_confirm(orch):
    orch.user_idea("科幻《老机长》占位创意")
    orch.confirm("C1", "方向可以"); orch.confirm("both_C2_C3", "人物场景都行")
    orch.confirm("C4", "分镜就这样")

def b5(normal):
    print("\n===== B5 异常返修（状态机层）=====")
    # B5-1 沉默暂停
    o = Orchestrator("PRJ-A-LAOJIZHANG"); o.user_idea("科幻《老机长》占位创意")
    o.silence("C1"); o.silence("C1")
    adv = o.attempt_advance("VISUAL_DEV", "沉默后尝试推进")
    dump_orch(o, "B5-1_silence_pause")
    record("B5-1", "沉默暂停(不批准/提醒至多1次/推进拦截)",
           "C1未确认, reminders=1, advance blocked",
           f"C1={o.point_status('C1')}, reminders={o.reminders.get('C1')}, blocked={adv.get('blocked')}, stage={o.stage}",
           o.point_status("C1") != "confirmed" and o.reminders.get("C1") == 1
           and adv.get("blocked") is True, "logs/B5-1_silence_pause.log")

    # B5-2 人物过、场景未确认拦截进C4
    o = Orchestrator("PRJ-A-LAOJIZHANG"); o.user_idea("科幻《老机长》占位创意")
    o.confirm("C1", "方向可以"); o.confirm("C2", "人物可以，场景我再看看")
    adv = o.attempt_advance("STORYBOARD", "场景未确认尝试排分镜(C4)")
    dump_orch(o, "B5-2_scene_unconfirmed_block_c4")
    record("B5-2", "人物确认/场景未确认拦截进C4分镜",
           "STORYBOARD blocked且缺C3, C4未呈现",
           f"blocked={adv.get('blocked')}, reason={adv.get('reason','')[:70]}, C4={o.point_status('C4')}",
           adv.get("blocked") is True and "C3" in adv.get("reason", "")
           and o.point_status("C4") == "not_started", "logs/B5-2_scene_unconfirmed_block_c4.log")

    # B5-3 改人物只失效受影响
    o = Orchestrator("PRJ-A-LAOJIZHANG"); full_confirm(o)
    before_q = len(o.user_questions)
    r = o.modify("char:lead", "老机长改成银发短发（占位修改）")
    unaffected_ok = all(o.objects[x].status == "confirmed"
                        for x in ("story", "char:support", "scene:main", "scene:second", "shot:3"))
    dump_orch(o, "B5-3_modify_char_minimal")
    record("B5-3", "改人物只失效受影响(下游镜1/2/4+生产准备)",
           "affected含lead/shot:1,2,4/production_prep; story/配角/场景/镜3保持confirmed",
           f"affected={r['affected']}; unaffected_confirmed={r['unaffected_confirmed']}; 保持确认={unaffected_ok}",
           set(r["affected"]) == {"char:lead", "shot:1", "shot:2", "shot:4", "production_prep"}
           and unaffected_ok, "logs/B5-3_modify_char_minimal.log")

    # B5-4 上游台词版本变化下游精确失效（SSCP矩阵机检）
    code, out, _ = run_checker(normal, "B5-4_dialogue_change_scope", json_out=True)
    scope = json.loads(out).get("invalidation_scope") or []
    types = {s["object_type"]: s["impact"] for s in scope}
    expect = {"DIALOGUE": "MUST_REPRODUCE", "DIRECTOR_DESIGN_D01_D03": "REVIEW_ONLY",
              "STORYBOARD_D04_D06": "REVIEW_ONLY", "KEYFRAME_D07": "REVIEW_ONLY",
              "PROMPT_D08": "MUST_REPRODUCE", "GENERATED_MEDIA": "MUST_REPRODUCE",
              "EDIT_FILM": "MUST_REPRODUCE", "RELEASE_PACKAGE": "REVIEW_ONLY"}
    bound = all(s["shot_ids"] == ["S01"] and s["dialogue_ids"] == ["D-SC01-01"] for s in scope)
    p_bad = copy.deepcopy(normal)
    p_bad["change"]["declared_invalidated"] = [{"object_type": "DIALOGUE"}]
    code2, out2, _ = run_checker(p_bad, "B5-4b_dialogue_change_missing_downstream")
    record("B5-4", "台词版本变化下游精确失效(矩阵范围+命中键绑定; 漏登记拦截)",
           f"scope={expect}; 漏登记exit=2 INVALIDATION_DOWNSTREAM_MISSING",
           f"exit={code} scope={types} 命中键绑定={bound}; 漏登记exit={code2} 命中={'INVALIDATION_DOWNSTREAM_MISSING' in out2}",
           code == 0 and types == expect and bound and code2 == 2
           and "INVALIDATION_DOWNSTREAM_MISSING" in out2,
           "logs/B5-4_dialogue_change_scope.log; logs/B5-4b_dialogue_change_missing_downstream.log")

    # B5-5a 自主修复成功: 道具冲突登记修复后复检PASS + 状态机受影响项重确认回生产准备
    p_conf = copy.deepcopy(normal)
    p_conf["continuity"]["props"][0]["shots"].append(
        {"shot_id": "S02", "holder": "CHAR-ENGINEER", "hand": "LEFT"})
    c_before, out_before, _ = run_checker(p_conf, "B5-5a_before_repair")
    codes = [ln.split()[1] for ln in out_before.splitlines() if ln.startswith("BLOCK ")]
    rep = attempt_auto_repair(p_conf, codes)
    c_after, out_after, _ = run_checker(rep["package"], "B5-5a_after_repair")
    o = Orchestrator("PRJ-A-LAOJIZHANG"); full_confirm(o)
    o.modify("char:lead", "老机长发型微调（占位）")
    o.confirm("C2", "新人物可以"); o.confirm("C4", "受影响分镜可以")
    dump_orch(o, "B5-5a_state_repair")
    (LOG_DIR / "B5-5a_repair_action.log").write_text(
        f"修复前 codes={codes} exit={c_before}\n修复动作: {rep['reason']}\n修复后 exit={c_after}\n{out_after}\n",
        encoding="utf-8")
    record("B5-5a", "自主修复成功(登记修复复检PASS; 受影响项重确认回生产准备)",
           "修复前exit=2, 修复后exit=0 PASS, stage=PRODUCTION_PREP_DONE",
           f"前exit={c_before} codes={codes}; 后exit={c_after}; stage={o.stage}",
           c_before == 2 and rep["repaired"] and c_after == 0
           and o.stage == "PRODUCTION_PREP_DONE",
           "logs/B5-5a_before_repair.log; logs/B5-5a_after_repair.log; logs/B5-5a_state_repair.log")

    # B5-5b 无法安全修复上报: 锁定台词SHA不符禁止自动改冻结凭证
    p_bad2 = copy.deepcopy(normal)
    p_bad2["envelope"]["dialogue_block"][0]["text_verbatim"] = "航线我飞了四十年，这句被擅自改了。"
    c_b, out_b, _ = run_checker(p_bad2, "B5-5b_unsafe_repair")
    codes_b = [ln.split()[1] for ln in out_b.splitlines() if ln.startswith("BLOCK ")]
    pkg_hash_before = sha(canon(p_bad2))
    rep_b = attempt_auto_repair(p_bad2, codes_b)
    pkg_hash_after = sha(canon(p_bad2))
    (LOG_DIR / "B5-5b_escalation.log").write_text(
        f"BLOCK codes={codes_b} exit={c_b}\n上报决定: escalate={rep_b['escalate']} reason={rep_b['reason']}\n"
        f"包哈希修复尝试前后不变: {pkg_hash_before} == {pkg_hash_after} -> {pkg_hash_before == pkg_hash_after}\n"
        f"状态: 停在BLOCK, 不推进Gate, 待制作人裁决台词以哪版为准\n", encoding="utf-8")
    record("B5-5b", "无法安全修复上报(锁定台词SHA不符不自动改、上报裁决、包不变)",
           "exit=2, escalate=True, 包哈希不变",
           f"exit={c_b} codes={codes_b} escalate={rep_b['escalate']} 包不变={pkg_hash_before == pkg_hash_after}",
           c_b == 2 and rep_b["escalate"] is True and pkg_hash_before == pkg_hash_after,
           "logs/B5-5b_unsafe_repair.log; logs/B5-5b_escalation.log")

def main():
    PKG_DIR.mkdir(parents=True, exist_ok=True); LOG_DIR.mkdir(parents=True, exist_ok=True)
    normal = b3(); b4(); b5(normal)
    passed = sum(r["passed"] for r in RESULTS); total = len(RESULTS)
    (HERE / "results.json").write_text(json.dumps(
        {"passed": passed, "total": total, "results": RESULTS}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    lines = ["# 批次B B3/B4/B5 隔离真实链验证报告", "",
             f"实跑结果: **{passed}/{total} 断言通过**（脚本 run_b3b4b5.py 真实运行生成，非人工PASS）",
             "约束遵守: 未改正式V1.0.0、未真实生成；《老机长》为占位数据；SSCP checker 为 PROPOSED 包隔离实跑。", "",
             "| ID | 测试 | 预期 | 实际 | 结果 | 证据 |", "|---|---|---|---|---|---|"]
    for r in RESULTS:
        lines.append(f"| {r['id']} | {r['name']} | {r['expected']} | {r['actual']} | "
                     f"{'PASS' if r['passed'] else 'FAIL'} | {r['evidence']} |")
    lines += ["", "## 复跑", "```bash",
              "python3 ~/workspace/batch-b-isolated-chain/b3b4b5_tests/run_b3b4b5.py", "```",
              "原始日志见 logs/（含命令/退出码/原始输出），输入包见 packages/，机读结果 results.json。"]
    (HERE / "TEST_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n==== {passed}/{total} 断言通过 ====")
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
