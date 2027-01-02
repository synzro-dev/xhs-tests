> PILOT-001 受控试运行 · V1.0.0 基线（锚点 975a4107cbf3676c9360e92cf6145d2877a13586）· 本文件为测试产物，不修改正式 Skill，不触碰 EP06 资产。

# 悬疑《门后的声音》B1 走廊异响 · H3 提示词包

模式选择：工作站 8765 工作台实测仅支持 R2V（参考图生视频）与 I2V（首帧生视频），无纯文本 T2V 入口；本项目无既有定妆参考图，故先以 FLUX.1 schnell 文生图生成每场景 1 张关键帧锚图（人物/服装/场景/左右位），再以 Ref2VA 六段式（subject_definitions/summary/retention_analysis/detailed_description/overall_soundscape/non_diegetic_music）编译生成镜。理由：六段式为当前 PROFILE 默认 H3 Adapter 且为已验证链路；T2VA 基础三字段在本工作台无执行入口，写了也无法真实生成，故不采用。提示词英文净化，中文仅 C1-S4 台词进 <d>[Chinese]路上小心。</d>。detailed_description 词数机检 350-500（见 05_GENERATION/parameters）。

## B1-S1（生成镜）

```text
subject_definitions:
<Subject 1> the woman in the dark grey long coat walking away from camera on the right side of a long symmetrical corridor, with a half-open door leaking cold light at the far end on the left.

summary:
A 4-second live-action shot (B1-S1) from the 现实向悬疑 test scene: 全景（走廊纵深）, narrative purpose: 对称纵深先立空间与孤立感，人物小比例即处境

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. A long, symmetrical corridor stretches away from the camera in one-point perspective, worn cream-yellow walls and closed doors repeating on both sides toward a vanishing point at the center of the frame. At the far end on the left, a wooden door stands half open, leaking a thin vertical line of cold light. The woman in the dark grey long coat walks away from the camera along the right side of the corridor, small in the frame, her steps slow and even, the hem of her coat swaying slightly with each step. She does not look back. The ceiling lights form a row of cold white pools above her, and the corridor beyond her is empty. Nothing else moves. The unease comes from scale and stillness: the architecture is large, ordered and silent, and she is a single small figure inside it, walking toward the one door that is not closed. The door frames on both sides layer the depth so the space stays readable. Her position on the right and the half-open door on the left remain fixed anchors for the whole shot, and the light line from the door gap stays thin and constant, never blooming into a glow. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Near-silent corridor ambience, soft footsteps, a faint electrical hum from the ceiling light, shallow breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```

## B1-S2（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## B1-S3（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## B1-S4（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## B1-S5（生成镜）

```text
subject_definitions:
<Subject 1> the woman in the dark grey long coat standing in profile on the right, facing a half-open wooden door on the left with a thin line of cold light in its gap.

summary:
A 4-second live-action shot (B1-S5) from the 现实向悬疑 test scene: 中景（门与人物关系）, narrative purpose: 把声音来源视觉化为一扇门，但不推近——距离即悬念

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The half-open wooden door occupies the left third of the frame, its gap a thin vertical line of cold light, the brass handle catching a small highlight. Three meters away on the right, the woman stands in profile, her body angled toward the corridor exit behind her while her head is turned toward the door, so her feet and her gaze point in opposite directions. She does not step closer. Her eyes stay fixed on the light line in the door gap, blinking slowly, her breathing shallow, one hand gripping the edge of her coat pocket. The corridor wall behind her is plain and dim, leaving negative space around her figure. The door does not move, no shadow crosses the light line, and no sound source is shown; the suspense is held entirely in the distance between the woman and the door and in her divided posture. The cold light from the gap touches the edge of her face while the warmer corridor light falls on her back, keeping the two spaces visually separate. The shot holds this stand-off without any reveal. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Near-silent corridor ambience, soft footsteps, a faint electrical hum from the ceiling light, shallow breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```
