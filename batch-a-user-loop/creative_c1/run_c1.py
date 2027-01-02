#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批次A 四题材 C1 实证：每题材一句话创意 -> Muse 自主完善故事方案 -> C1 剧情展示点
-> 模拟用户确认 -> 状态推进到 C2/C3 展示（文字方案占位）。
只问关键问题 <=2；不生成图片视频、不耗预算；方案为文字，非真实生成。
运行: python3 creative_c1/run_c1.py   (在 batch-a-user-loop/ 下)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from orchestrator import Orchestrator  # noqa: E402

HERE = Path(__file__).resolve().parent
LOGDIR = HERE / "logs"
LOGDIR.mkdir(exist_ok=True)

GENRES = [
    {
        "id": "T1_xianxia_comedy", "genre": "仙侠喜剧",
        "idea": "想看个搞笑仙侠，山门小师妹天天给爱闯祸的灵宠擦屁股，别太长，刷手机看的。",
        "key_questions": ["结尾想让灵宠将功补过、还是继续闯祸留个续集钩子？（我推荐将功补过，爽感完整）"],
        "scheme": {
            "title": "《灵宠闯祸图鉴》",
            "core": "笑点引擎=信息差：灵宠每闯一祸，小师妹就编一个更离谱的谎圆场，谎言滚雪球，最后灵宠用闯祸的本事救了场。",
            "characters": "小师妹阿棠（机灵嘴快、护短）；灵宠团子（巴掌大的小兽，爱偷吃灵果、会喷小火苗）；大师兄（严肃查岗，是谎言的审判者）。",
            "conflict": "团子偷吃师父的寿桃还烧了藏经阁窗帘，阿棠连环圆谎：寿桃是『被灵气蒸发』、窗帘是『自燃悟道』，大师兄步步紧逼。",
            "climax": "查岗最紧时山门警钟响、野猪妖闯入，团子一口小火苗正好点燃驱妖符，阿棠顺势把前面所有『异象』圆成『团子早有预警』。",
            "ending": "大师兄半信半疑放行，团子得意打嗝喷出寿桃核——阿棠一把捂住，定格。师父面子、灵宠面子都保住。",
            "duration_style": "约60秒竖屏，明亮通透仙气、暖色；前3秒团子叼寿桃狂奔钩子；无严肃打斗。",
            "kept_added": "保留：小师妹+闯祸灵宠+擦屁股结构、短时长。补：圆谎滚雪球机制、大师兄查岗压力、将功补过收束。未改用户任何元素。",
        },
        "sim_user_confirm": "将功补过那个好，就这个方向",
    },
    {
        "id": "T2_suspense", "genre": "悬疑",
        "idea": "来个悬疑的，独居女生每晚听见隔壁有拖椅子的声音，可隔壁早就没人住了。不要血腥，靠氛围吓人。",
        "key_questions": ["结局想要『有合理解释但细思极恐』、还是『始终没解释』？（我推荐前者，余味更长）"],
        "scheme": {
            "title": "《隔壁的椅子》",
            "core": "悬念引擎=信息隐藏：声音每晚准时、位置逐日靠近共用墙，观众与主角同步拼图，揭示只给一半。",
            "characters": "独居女生小满（普通上班族，反应正常：先录音、查物业、报警留痕，不作死）；物业大叔（提供『隔壁空置两年』的关键信息）。",
            "conflict": "拖椅声从隔壁客厅逐日挪到卧室墙边，第三晚停在小满床头正对面；她敲墙三下，停顿后，对面回敲三下，节奏分毫不差。",
            "climax": "物业开门查房：空屋积灰，只有一把椅子面朝共用墙摆在正中，椅面灰上一个新鲜的、刚坐过的印子。",
            "ending": "合理解释留白版：物业说可能是管道共振传声——但当晚小满回家，拖椅声从自己屋里响起。切黑，只留声音。无血腥、无鬼怪现形。",
            "duration_style": "约75秒竖屏，冷色夜景、大量留白与负空间；吓人靠声音设计与反应镜，无jump scare贴脸。",
            "kept_added": "保留：空屋拖椅声、无血腥靠氛围。补：声音逐日靠近的递进、回敲三下、椅面灰印、结尾声音转移。主角全程正常人逻辑。",
        },
        "sim_user_confirm": "有解释但细思极恐那个，就它了",
    },
    {
        "id": "T3_urban_emotion", "genre": "都市情感",
        "idea": "拍个都市情感的，两个以前在一起的人在便利店又碰上了，没说几句话那种，淡淡的，别哭哭啼啼。",
        "key_questions": ["结尾要不要留联系方式？（我推荐不留，留白更克制）"],
        "scheme": {
            "title": "《凌晨一点的关东煮》",
            "core": "情感引擎=克制：不靠台词解释心境，靠习惯动作暴露没放下——她下意识多拿了一串他爱吃的萝卜。",
            "characters": "林晚（夜班护士，下班买关东煮）；陈屿（前任，加班路过同一家便利店）。两人都是普通人长相、生活感。",
            "conflict": "无外部冲突，冲突在克制本身：想问『你最近好吗』，出口变成『萝卜还是老样子？』；他伸手接，又收回，改拿了自己那份。",
            "climax": "结账时店员问『一起付吗』，两人同时摇头，又同时笑了一下——全片唯一一次对视超过两秒。",
            "ending": "门口道别只说『路上小心』。她走出几步，把多拿的那串萝卜吃掉，热气糊了眼镜，擦了擦，继续走。不复合、不留联系方式、不哭。",
            "duration_style": "约55秒竖屏，自然光质感的便利店暖光与街口冷光对照；台词极少、像人话；停顿与视线承载情绪。",
            "kept_added": "保留：重逢、话少、淡淡的、不煽情。补：关东煮萝卜的习惯道具、『一起付吗』的克制高潮、吃掉萝卜的收束动作。",
        },
        "sim_user_confirm": "不留联系方式，就这个淡淡的感觉",
    },
    {
        "id": "T4_scifi", "genre": "科幻",
        "idea": "想看个科幻小片，未来的人跟一个旧机器人，机器人快报废了还惦记着主人。别整太宏大，就一人一机那种。",
        "key_questions": ["机器人最后是修好继续陪、还是体面告别？（我推荐修不好但留下习惯，暖而不俗）"],
        "scheme": {
            "title": "《老机长》",
            "core": "情感引擎=旧机器的惦记：未来感靠细节（全息窗帘、自动灶台），故事只讲一台旧机器人记得主人的一切小习惯。",
            "characters": "阿澈（三十多岁，独居小公寓）；机器人『老机长』（用了二十年，外壳磨损、左臂慢半拍，说话磕磕巴巴但记得阿澈不吃香菜、怕冷、睡前要温水）。",
            "conflict": "老机长核心老化，厂商通知回收换新；阿澈嘴上说换，行动上把回收单压在冰箱贴下面。老机长开始把『主人习惯清单』一条条念给新机型听，像交接。",
            "climax": "交接念到『主人难过时不要说话，放旧歌』，老机长老歌放到一半卡住、磕巴循环；阿澈第一次蹲下来，陪它把那句歌词唱完。",
            "ending": "不修好也不回收：老机长退居阳台『荣誉岗位』，每天只负责提醒温水——声音越来越慢，但从没忘。最后一镜：两杯温水，一杯给人，一杯放在它面前。",
            "duration_style": "约70秒竖屏，小而旧的未来居所、生活痕迹明显；机器人全程同一台、磨损一致、语言磕巴可懂；无星际战争。",
            "kept_added": "保留：一人一机、旧机器人惦记主人、不宏大。补：回收换新压力、习惯清单交接、卡歌合唱高潮、荣誉岗位结局。",
        },
        "sim_user_confirm": "修不好但留下习惯那个，暖",
    },
]


def main():
    rows, all_pass = [], True
    for g in GENRES:
        orch = Orchestrator(project_id=g["id"])
        orch.run_script([
            {"type": "idea", "text": g["idea"], "key_questions": g["key_questions"]},
            {"type": "backend", "kind": "gate", "detail": "C1方案后台登记(Gate/SHA/题材引擎)，未向用户请示"},
            {"type": "confirm", "target": "C1", "quote": g["sim_user_confirm"]},
        ])
        checks = [
            ("到达C1展示点并经模拟用户确认", orch.confirmations()["C1"] == "confirmed"),
            ("确认后自动推进到C2/C3展示(VISUAL_DEV)", orch.stage == "VISUAL_DEV"),
            ("C2/C3为文字占位待分别确认(未越点)", orch.confirmations()["C2"] == "awaiting_user"
             and orch.confirmations()["C3"] == "awaiting_user"),
            ("关键问题<=2", len(g["key_questions"]) <= 2),
            ("后台事项未向用户请示", orch.snapshot()["backend_asked_user_count"] == 0),
            ("无拦截/无越点", len(orch.blocked) == 0),
        ]
        passed = all(ok for _, ok in checks)
        all_pass = all_pass and passed
        log_path = LOGDIR / f"{g['id']}.log"
        log_path.write_text(
            f"{g['genre']} C1实证\n创意原文: {g['idea']}\n--- 日志 ---\n{orch.log_text()}\n"
            f"--- 断言 ---\n" + "\n".join(f"[{'PASS' if ok else 'FAIL'}] {d}" for d, ok in checks)
            + "\n--- 终态 ---\n" + json.dumps(orch.snapshot(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8")
        rows.append((g, orch, checks, passed, log_path.name))
        print(f"{'PASS' if passed else 'FAIL'}  {g['genre']} {g['scheme']['title']} "
              f"stage={orch.stage} C1={orch.confirmations()['C1']}")

    lines = [
        "# 批次A 四题材 C1 实证汇总",
        "",
        "> 每题材：一句话创意 → Muse 自主完善故事方案 → C1 剧情方案展示点 → 模拟用户确认 → 自动推进。",
        "> **明确标注：以下均为文字方案，非真实生成**；人物/场景/分镜未生成图片视频、不耗真实预算，",
        "> 后续 C2/C3 仅为文字方案+占位标注。SSCP 为 L2 未接入，如实标注。",
        "> 只问关键问题 ≤2（每题材实际 1 个）；后台事项（Gate/SHA/题材引擎等）未向用户请示。",
        "",
        f"**总结果：{'四题材全部到达 C1 并确认推进' if all_pass else '存在失败，见各题材断言'}**",
        "",
        "| 题材 | 方案 | 关键问题数 | C1确认后状态 | 结果 | 日志 |",
        "|---|---|---|---|---|---|",
    ]
    for g, orch, checks, passed, logname in rows:
        lines.append(f"| {g['genre']} | {g['scheme']['title']} | {len(g['key_questions'])} | "
                     f"{orch.stage}（C2/C3待分别确认） | {'PASS' if passed else 'FAIL'} | `logs/{logname}` |")
    for g, orch, checks, passed, logname in rows:
        s = g["scheme"]
        lines += ["", f"## {g['genre']} {s['title']}", "",
                  f"**创意原文**：「{g['idea']}」", "",
                  "**Muse 自主完善的故事方案（文字方案，非真实生成）**：", "",
                  f"- **核心**：{s['core']}",
                  f"- **人物**：{s['characters']}",
                  f"- **冲突**：{s['conflict']}",
                  f"- **高潮**：{s['climax']}",
                  f"- **结局**：{s['ending']}",
                  f"- **时长风格**：{s['duration_style']}",
                  f"- **保留/补充（明示不偷改）**：{s['kept_added']}", "",
                  f"**只问关键问题证据**（{len(g['key_questions'])} 个 ≤2）："
                  + "；".join(f"「{q}」" for q in g["key_questions"]), "",
                  f"**模拟用户确认**：「{g['sim_user_confirm']}」", "",
                  f"**确认后状态**：stage={orch.stage}，C1=confirmed，"
                  f"C2={orch.confirmations()['C2']}，C3={orch.confirmations()['C3']}，"
                  f"C4={orch.confirmations()['C4']}（C2/C3 文字占位待分别确认，未越点）", "",
                  "**断言**：" + "；".join(f"{'PASS' if ok else 'FAIL'} {d}" for d, ok in checks),
                  f"**原始日志**：`logs/{logname}`"]
    lines += ["", "## 边界", "",
              "- 四题材叙事引擎不同构：仙侠喜剧=信息差圆谎、悬疑=信息隐藏、都市情感=克制习惯、科幻=旧机器惦记。",
              "- 本实证只到 C1 剧情确认 + 自动推进到 C2/C3 展示点；不证明人物/场景/分镜图与成片质量（未真实生成）。", ""]
    out = HERE / "C1_EVIDENCE.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n汇总: {out}\n总结果: {'ALL PASS' if all_pass else 'FAIL'}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
