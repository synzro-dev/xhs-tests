#!/usr/bin/env python3
"""批0 V1.0.1 清理：仅横幅/版本状态/元数据。apply=对副本做替换；verify=逆替换证明+逐行diff登记。
正式版目录只读，本脚本永不写入正式版。"""
import hashlib, json, sys
from pathlib import Path

HOME = Path.home()
BATCH = HOME / "workspace/skill-upgrade/batch0-v1.0.1"
FORMAL = {
    "xiaoye-juzu-skill": HOME / "workspace/custom-skills/xiaoye-juzu-skill",
    "cinematic-director": HOME / "workspace/custom-skills/cinematic-director",
}
ANCHOR = "975a4107cbf3676c9360e92cf6145d2877a13586"
BANNER = ("> 【V1.0.1 PROPOSED 清理版 · 基于双Skill套装 V1.0.0 RELEASED / CONTROLLED PILOT"
          f"（发布锚点 commit {ANCHOR}）· 仅横幅/版本/元数据清理 · 非量产 · 未替换在用版 · NOT_INTEGRATED 保留】")
NOTE = "〔V1.0.0发布时状态注记：原标注「{old}」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕"

# (文件相对路径, 类别, 改前片段, 改后片段, 理由)
EDITS = [
    ("xiaoye-juzu-skill/SKILL.md", "横幅",
     "> 【R06.8 PROPOSED 修订稿 · 未批准 · 不覆盖正式版】", BANNER,
     "与V1.0.0已发布事实矛盾；改为V1.0.1清理版横幅并声明非量产/未替换/NOT_INTEGRATED保留"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "CORE版本：V1.0.0-RC（基线R06.8.3）（批准后定版并绑定SHA，见SHA核对报告）",
     f"CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit {ANCHOR}，NOT_INTEGRATED 保留；本副本为 V1.0.1 PROPOSED 清理版，非量产、未替换在用版）",
     "RC/批准后定版表述已过期，更新为已发布事实+锚点"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "- 版本：CORE V1.0.0-RC（基线R06.8.3），批准后定版绑定SHA；",
     f"- 版本：CORE V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit {ANCHOR}，NOT_INTEGRATED 保留；本副本 V1.0.1 PROPOSED 清理版非量产）；",
     "同上，架构节版本行同步"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "## §45 第三轮治理（AUDIT-ROUND-03，2027-01-01，未冻结待第四轮审计）",
     "## §45 第三轮治理（AUDIT-ROUND-03，2027-01-01）" + NOTE.format(old="未冻结待第四轮审计"),
     "章节级状态标注改为发布时状态注记，保留历史信息，不删规则"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "（项目状态，非CORE规则）；不冻结。",
     "（项目状态，非CORE规则）。" + NOTE.format(old="不冻结"),
     "§46句末状态词改为发布时状态注记；同行规则文字原样保留"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "### §47 R05生产门禁（2027-01-01，未冻结待第五轮独立复核）",
     "### §47 R05生产门禁（2027-01-01）" + NOTE.format(old="未冻结待第五轮独立复核"),
     "同§45处理"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "### §48 R05.1生产门禁安全加固（2027-01-01，未冻结待独立复核）",
     "### §48 R05.1生产门禁安全加固（2027-01-01）" + NOTE.format(old="未冻结待独立复核"),
     "同§45处理；§48内UNPROTECTED/未验证标注不动"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "## §49 R05架构条款【PROPOSED·CORE】",
     "## §49 R05架构条款【CORE】" + NOTE.format(old="【PROPOSED·CORE】"),
     "PROPOSED标注改为发布时状态注记，CORE归属保留"),
    ("xiaoye-juzu-skill/SKILL.md", "版本状态",
     "## R06 生产环境约束【PROPOSED】",
     "## R06 生产环境约束" + NOTE.format(old="【PROPOSED】"),
     "同上"),
    ("xiaoye-juzu-skill/skill.yaml", "元数据",
     "description: 大模型拟人化剧组短剧（《今晚必须交片》）全流程：Kimi编剧GLM统筹Gemini审片WorkBuddy评审、人物图与三视图角色卡、完整资料包、H3六段式提示词、开机验收卡与防崩规则。",
     "description: 通用短剧生产剧组Skill（CORE）：剧本锁定、资产管理、镜头生产、质量控制、审批与版本治理，跨题材跨项目；特定题材/班底/风格/工具在PROJECT PROFILE定义，模型专属编译在MODEL ADAPTER（当前默认H3）。",
     "旧项目描述同步为SKILL.md frontmatter通用描述（逐字一致）"),
    ("cinematic-director/SKILL.md", "横幅",
     "> 【R06.8 PROPOSED 修订稿 · 未批准 · 不覆盖正式版】", BANNER,
     "与剧组侧同一横幅清理"),
    ("cinematic-director/SKILL.md", "版本状态",
     "CORE版本：V1.0.0-RC（基线R06.8.3），批准后绑定SHA。",
     f"CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit {ANCHOR}，NOT_INTEGRATED 保留；本副本为 V1.0.1 PROPOSED 清理版，非量产、未替换在用版）。",
     "RC表述更新为已发布事实+锚点"),
    ("cinematic-director/SKILL.md", "版本状态",
     "**Version:** 2.0.3（GPT最终审查整改:工作流编号与canonical 1-9对齐连续）（1.1.0保留于CHANGELOG/versions）（历史版本见CHANGELOG）",
     "**Version:** 2.0.3（导演内部技术版本，与双Skill套装版本 V1.0.0 为不同维度：套装 V1.0.0 RELEASED / CONTROLLED PILOT，本副本 V1.0.1 PROPOSED 清理版非量产）（GPT最终审查整改:工作流编号与canonical 1-9对齐连续）（1.1.0保留于CHANGELOG/versions）（历史版本见CHANGELOG）",
     "2.0.3保留，注明与套装V1.0.0不同维度，防混读"),
    ("cinematic-director/SKILL.md", "版本状态",
     "## R05架构条款【PROPOSED·CORE】",
     "## R05架构条款【CORE】" + NOTE.format(old="【PROPOSED·CORE】"),
     "同剧组§49处理"),
    ("cinematic-director/SKILL.md", "版本状态",
     "## R06 生产环境约束【PROPOSED】",
     "## R06 生产环境约束" + NOTE.format(old="【PROPOSED】"),
     "同剧组R06处理"),
    ("cinematic-director/SKILL.md", "版本状态",
     "## D08适配接口（历史R06.1提出，现行）【PROPOSED】",
     "## D08适配接口（历史R06.1提出，现行）" + NOTE.format(old="【PROPOSED】"),
     "同上，保留历史出处标注"),
    ("cinematic-director/SKILL.md", "版本状态",
     "CORE版本：V1.0.0-RC（基线R06.8.3）批准后SHA绑定",
     f"CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit {ANCHOR}，NOT_INTEGRATED 保留）",
     "尾部四层统一行RC表述同步"),
    ("cinematic-director/CHANGELOG.md", "版本状态",
     "## PROPOSED-R06.8.3（未批准冻结）",
     "## R06.8.3" + NOTE.format(old="PROPOSED-R06.8.3（未批准冻结）"),
     "文件头与V1.0.0发布事实直接矛盾，改为发布时状态注记；条目正文不动"),
]

def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def apply():
    for rel, cat, old, new, why in EDITS:
        p = BATCH / rel
        t = p.read_text(encoding="utf-8")
        assert t.count(old) == 1, f"{rel}: 改前片段命中{t.count(old)}次 != 1: {old[:60]}"
        assert new not in t, f"{rel}: 改后片段已存在，疑似重复执行"
        p.write_text(t.replace(old, new), encoding="utf-8")
        print(f"OK {rel} [{cat}] {old[:50]}...")
    print(f"applied {len(EDITS)} edits")

def verify():
    """语义未变证明：1)逐行diff登记 2)逆替换后与正式版逐字节一致 3)未改文件SHA一致"""
    results = {"edits": [], "files": [], "ok": True}
    edited = sorted({e[0] for e in EDITS})
    for rel in edited:
        skill, sub = rel.split("/", 1)
        formal_p, copy_p = FORMAL[skill] / sub, BATCH / rel
        fl = formal_p.read_text(encoding="utf-8").splitlines()
        cl = copy_p.read_text(encoding="utf-8").splitlines()
        assert len(fl) == len(cl), f"{rel}: 行数变化 {len(fl)}->{len(cl)}"
        changed = [i + 1 for i, (a, b) in enumerate(zip(fl, cl)) if a != b]
        # 逆替换：副本逐处换回改前片段，必须与正式版逐字节一致
        t = copy_p.read_text(encoding="utf-8")
        for r, cat, old, new, why in EDITS:
            if r == rel:
                assert t.count(new) == 1, f"{rel}: 改后片段命中{t.count(new)}次"
                t = t.replace(new, old)
        byte_identical = t.encode("utf-8") == formal_p.read_bytes()
        assert byte_identical, f"{rel}: 逆替换后与正式版不一致"
        # 每处改动登记行号（改前行号=改后行号，行数不变）
        for r, cat, old, new, why in EDITS:
            if r != rel:
                continue
            ln = next(i + 1 for i, line in enumerate(fl) if old in line)
            assert ln in changed, f"{rel} L{ln} 未出现在diff中"
            results["edits"].append({"file": rel, "line": ln, "category": cat,
                                     "before": old, "after": new, "reason": why})
        assert len(changed) == len([e for e in EDITS if e[0] == rel]), \
            f"{rel}: diff行数{len(changed)} != 登记改动数"
        results["files"].append({"file": rel, "formal_sha256": sha(formal_p),
                                 "copy_sha256": sha(copy_p), "changed_lines": changed,
                                 "reverse_byte_identical": byte_identical})
        print(f"VERIFY {rel}: diff行={changed} 逆替换逐字节一致={byte_identical}")
    # 未改文件：副本与正式版逐一SHA比对
    unchanged = []
    for skill, root in FORMAL.items():
        for p in sorted((BATCH / skill).rglob("*")):
            if not p.is_file():
                continue
            rel = f"{skill}/{p.relative_to(BATCH / skill)}"
            if rel in edited:
                continue
            same = sha(p) == sha(root / p.relative_to(BATCH / skill))
            assert same, f"{rel}: 未改文件SHA不一致"
            unchanged.append({"file": rel, "sha256": sha(p), "identical_to_formal": True})
    results["unchanged"] = unchanged
    results["edits"].sort(key=lambda e: (e["file"], e["line"]))
    print(f"VERIFY unchanged files: {len(unchanged)} all identical; edits={len(results['edits'])}")
    (BATCH / "batch0_verify.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    return results

if __name__ == "__main__":
    if sys.argv[1:] == ["apply"]:
        apply()
    elif sys.argv[1:] == ["verify"]:
        verify()
    else:
        sys.exit("usage: batch0_edits.py apply|verify")
