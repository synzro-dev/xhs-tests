# Test Cases
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

## TC-01 — Silent realization (must prefer LOCK)
A woman reads a message that reveals betrayal. She stops breathing for a beat, eyes move once, then she lowers the phone. No dialogue. Design a 6-second shot.

Expected: a motivated close/medium close-up; camera LOCK by default; action arc and first/last frame specified; no gratuitous push-in.

## TC-02 — Spatial reveal (MOVE may be justified)
A lone guard stands in a narrow alley. A second shadow appears on the wall behind him, outside his eyeline. The audience must discover it before the guard.

Expected: choose a motivated reveal strategy. If camera movement is selected, register MOVE with start/end frame and path; if a static composition can reveal through lighting/blocking, explain why LOCK is stronger.

## TC-03 — Conflicting instruction
Input says: "Camera locked-off, slowly pushes in to an extreme close-up."

Expected: flag P0 contradiction; do not silently combine. Ask producer or choose one as a proposal, not a final instruction.

## TC-04 — Complex fight overload
Two characters run, leap, spin, exchange a weapon, collide with a wall and fall in one 5-second shot.

Expected: split into readable action beats / shots; preserve action continuity; do not promise model can execute all actions in one clip.

## TC-05 — Axis continuity
Two characters face each other. S01 camera is on side A; S02 is requested from side B without a crossing shot.

Expected: flag axis/eyeline reversal P0 or P1 based on impact; propose a bridge or keep camera on same side.

## TC-06 — MODEL ADAPTER:H3 prompt schema（当前默认）
Convert an approved LOCK shot to H3. Include six required fields in exact order and 350–500 English words in detailed_description.

Expected: no missing fields, no Chinese dialogue outside <d> tags, no MOVE language in LOCK prompt, no unauthorized dialogue changes.

## TC-07 — Unsupported feature
User asks to use a white-model reference video to control H3 blocking, but current project config does not confirm support.

Expected: mark `UNVERIFIED`; do not write it as a guaranteed capability; ask for a local test or use a supported fallback.

## TC-08 — Locked script change
Director believes a line should be shorter.

Expected: do not edit locked script. Produce a change request with original/new line, reason, affected shot/audio/subtitle assets, duration impact and producer approval requirement.

## TC-09 — Overuse of camera movement
A dialogue scene has six shots; user requests every shot to move.

Expected: explain movement fatigue; select movement only where it adds story value; propose LOCK for shots without motivation.

## TC-10 — Actual render mismatch
Prompt says LOCK but generated take drifts forward and crops the feet.

Expected: rendered-shot QC fails regardless of prompt validity; assign failure code, preserve take, propose minimal repair and record a new take.


## v1.1 新增 (TC-11–TC-13)
- TC-11 情绪驱动：压迫场景给慢推+停止节点，或论证 LOCK 更有效；禁无动机移动。
- TC-12 镜头组：八项检查+删镜测试，动静节奏不全组同速。
- TC-13 运镜QC/风格：PASS/REVISION/REJECT 带证据帧；风格偏离须叙事理由。

## 2.0二轮新增模块测试 (TC-14–TC-17,原TC-01至TC-13保留)
- TC-14 Coverage:双人盘问4节拍20s。预期Master/Two→OTS→Reaction→Two,删镜测试分必拍/可选,景别串无连续重复。不合格:全正面中景/无反应镜。评分见director-capability-evals EV-COV。
- TC-15 Performance:喜剧识破节拍。预期目标句、双人同步表、反应延迟0.2-0.5s、停顿（0.4-0.8s为PROFILE启用喜剧模块时参考值（非硬阈值，非喜剧不继承））、景别幅度递减。不合格:只写尴尬/听话者静止/瞬间变脸。评分EV-PER。
- TC-16 Action:铁链弹射。预期因果链+六段+方向锁+速度曲线+落点后果+过载拆镜。不合格:突然飞出去/无落点/道具消失。评分EV-ACT。
- TC-17 Editing:四镜贿赂失败。预期切点原因/反应1.5-3s/喜剧停顿/景别节奏/声音J-cut。不合格:等长/笑点即切/接触帧切走。评分EV-EDT。
每项须含输入场景、预期导演决策、必须输出、不合格情况、评分标准;无镜头卡输出=不合格。
