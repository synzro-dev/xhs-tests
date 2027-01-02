> PILOT-001 受控试运行 · V1.0.0 基线（锚点 975a4107cbf3676c9360e92cf6145d2877a13586）· 本文件为测试产物，不修改正式 Skill，不触碰 EP06 资产。

# 情感《没说出口的话》C1 车站告别 · H3 提示词包

模式选择：工作站 8765 工作台实测仅支持 R2V（参考图生视频）与 I2V（首帧生视频），无纯文本 T2V 入口；本项目无既有定妆参考图，故先以 FLUX.1 schnell 文生图生成每场景 1 张关键帧锚图（人物/服装/场景/左右位），再以 Ref2VA 六段式（subject_definitions/summary/retention_analysis/detailed_description/overall_soundscape/non_diegetic_music）编译生成镜。理由：六段式为当前 PROFILE 默认 H3 Adapter 且为已验证链路；T2VA 基础三字段在本工作台无执行入口，写了也无法真实生成，故不采用。提示词英文净化，中文仅 C1-S4 台词进 <d>[Chinese]路上小心。</d>。detailed_description 词数机检 350-500（见 05_GENERATION/parameters）。

## C1-S1（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## C1-S2（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## C1-S3（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## C1-S4（生成镜）

```text
subject_definitions:
<Subject 1> the man in the navy overcoat on the left with an old suitcase by his foot, and <Subject 2> the woman in the cream knitted cardigan on the right holding a paper coffee cup, standing face to face on a station platform at dusk.

summary:
A 4-second live-action shot (C1-S4) from the 现实主义情感 test scene: 中近景双人, narrative purpose: 全场情感落点同框呈现：他想说的话与说出口的话之间的停顿必须两人同在

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The man on the left and the woman on the right stand facing each other on the station platform, closer now, with the old suitcase resting by his right foot at the lower left of the frame. He turns his head to look at her, draws a breath, and his lips part as if he is about to say something important. He holds that unfinished moment for a full second, his gaze steady on her eyes, his throat moving once. Then his expression softens and he says only one short sentence in a lowered voice. The man with a calm, slightly husky voice (S1) says: <d>[Chinese] 路上小心。</d> The woman receives it with a small, slow nod, her eyes holding his for a moment before dropping, the corner of her mouth moving without forming a smile, both hands still wrapped around the paper coffee cup. Neither of them steps closer and neither touches the other. Behind them the platform lamps glow warm against the blue-grey dusk and the tracks stretch into soft darkness. The pause after his sentence is held, filled only with distant station ambience, so the words he did not say remain present in the space between them. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Station platform ambience, distant train sounds growing closer, light wind, quiet breathing around the single spoken line.

non_diegetic_music:
N/A
```

## C1-S5（生成镜）

```text
subject_definitions:
<Subject 1> the man in the navy overcoat with his suitcase and <Subject 2> the woman in the cream knitted cardigan with her paper cup, standing left of frame and looking toward approaching train headlights on the right.

summary:
A 4-second live-action shot (C1-S5) from the 现实主义情感 test scene: 中全景, narrative purpose: 列车入画是时间的具象，固定机位让光自己逼近

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The two figures stand on the left of the platform frame, the man with his suitcase and the woman with her paper cup, both turning their heads together toward the right background where the headlights of an approaching train grow brighter along the tracks. The train itself stays soft and out of focus, present mainly as two expanding points of light and a low rumble of arrival. The man bends slightly and lifts the suitcase handle a few centimeters, then lets it settle back down, not yet ready to move. The woman tightens both hands around her cup. The moving headlight glow sweeps a brief highlight across the sides of their faces while the warm platform lamp above them stays constant. Neither speaks. The shot holds on their shared gaze toward the arriving train, the empty track space on the right of the frame filling with light, so time itself seems to enter the picture while the two people remain still inside it. Their positions, clothing and the gap between them stay exactly as established. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Station platform ambience, distant train sounds growing closer, light wind, quiet breathing around the single spoken line.

non_diegetic_music:
N/A
```
