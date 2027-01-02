> PILOT-001 受控试运行 · V1.0.0 基线（锚点 975a4107cbf3676c9360e92cf6145d2877a13586）· 本文件为测试产物，不修改正式 Skill，不触碰 EP06 资产。

# 悬疑《门后的声音》B2 门后的真相 · H3 提示词包

模式选择：工作站 8765 工作台实测仅支持 R2V（参考图生视频）与 I2V（首帧生视频），无纯文本 T2V 入口；本项目无既有定妆参考图，故先以 FLUX.1 schnell 文生图生成每场景 1 张关键帧锚图（人物/服装/场景/左右位），再以 Ref2VA 六段式（subject_definitions/summary/retention_analysis/detailed_description/overall_soundscape/non_diegetic_music）编译生成镜。理由：六段式为当前 PROFILE 默认 H3 Adapter 且为已验证链路；T2VA 基础三字段在本工作台无执行入口，写了也无法真实生成，故不采用。提示词英文净化，中文仅 C1-S4 台词进 <d>[Chinese]路上小心。</d>。detailed_description 词数机检 350-500（见 05_GENERATION/parameters）。

## B2-S1（生成镜）

```text
subject_definitions:
<Subject 1> the woman in the dark grey long coat approaching a half-open wooden door on the left, cold light leaking through the gap, brass handle visible.

summary:
A 4-second live-action shot (B2-S1) from the 现实向悬疑 test scene: 中景, narrative purpose: 推近与人物靠近同步，观众被带入危险距离；全场唯一运镜

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera performs exactly one registered movement, a slow push-in with small amplitude at slow speed toward the door, starting from the wider framing and ending slightly tighter, with no pan, no tilt, no zoom and no other camera motion. Focus stays on the woman and the door throughout the move. The woman stands in the corridor on the right of the frame facing the half-open wooden door on the left, cold light leaking through its gap. She takes two small, slow steps toward the door, her weight held back, as if ready to retreat. Her right hand rises halfway toward the brass handle, hovers without touching it, then lowers again to her side. Her gaze moves from the light line in the gap down to the handle and back to the gap. The camera pushes in slowly with small amplitude at slow speed, keeping her and the door in the same relationship while the frame tightens slightly, so the audience is carried into her distance from the door. Her breathing is shallow and a little fast, her shoulders raised, her steps quiet on the corridor floor. She stops half a meter from the door and does not touch it. The door itself never moves and its opening angle stays exactly the same. The cold light from the gap grows slightly stronger on the side of her face as she nears it, while the corridor light behind her stays dim and warm. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Very quiet room tone, soft careful footsteps, fabric rustle of the coat, shallow breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```

## B2-S2（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## B2-S3（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## B2-S4（生成镜）

```text
subject_definitions:
<Subject 1> a trail of fresh wet footprints on worn floorboards inside a doorway, heading out through the door, no people in frame.

summary:
A 4-second live-action shot (B2-S4) from the 现实向悬疑 test scene: 特写Insert（地板）, narrative purpose: 第二条线索指向门外：脚印方向告诉观众人刚走、且朝她来的方向去

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. A low camera looks down at the floor inside the doorway at about forty-five degrees. A trail of fresh wet footprints crosses the frame from the upper left toward the lower right, heading out through the door, the threshold visible along the top of the frame. The nearest footprint is sharp, its wet edge catching a band of cold reflected light, while the prints farther away grow fainter. No person is in the frame. A single droplet at the edge of the nearest print slowly spreads and settles. Nothing else moves. The information is carried by direction alone: someone with wet shoes walked out of this room toward the corridor only moments ago. The floor surface is plain worn boards with visible grain, the water marks darker than the dry floor around them, with no text, no logos and no other objects competing for attention. The cold light from the room's curtained window rakes across the wet marks so each print reads clearly in sequence from the room toward the door. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Very quiet room tone, soft careful footsteps, fabric rustle of the coat, shallow breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```

## B2-S5（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。
