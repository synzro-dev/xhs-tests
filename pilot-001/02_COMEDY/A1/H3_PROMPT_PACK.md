> PILOT-001 受控试运行 · V1.0.0 基线（锚点 975a4107cbf3676c9360e92cf6145d2877a13586）· 本文件为测试产物，不修改正式 Skill，不触碰 EP06 资产。

# 喜剧《最后一块蛋糕》A1 抢蛋糕 · H3 提示词包

模式选择：工作站 8765 工作台实测仅支持 R2V（参考图生视频）与 I2V（首帧生视频），无纯文本 T2V 入口；本项目无既有定妆参考图，故先以 FLUX.1 schnell 文生图生成每场景 1 张关键帧锚图（人物/服装/场景/左右位），再以 Ref2VA 六段式（subject_definitions/summary/retention_analysis/detailed_description/overall_soundscape/non_diegetic_music）编译生成镜。理由：六段式为当前 PROFILE 默认 H3 Adapter 且为已验证链路；T2VA 基础三字段在本工作台无执行入口，写了也无法真实生成，故不采用。提示词英文净化，中文仅 C1-S4 台词进 <d>[Chinese]路上小心。</d>。detailed_description 词数机检 350-500（见 05_GENERATION/parameters）。

## A1-S1（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## A1-S2（生成镜）

```text
subject_definitions:
<Subject 1> the man in the mustard yellow sweater on the left and <Subject 2> the woman in the teal cardigan on the right, seated at the dining table with one slice of strawberry cake between them, matching the reference image identity, clothing and positions.

summary:
A 4-second live-action shot (A1-S2) from the 都市生活喜剧 test scene: 中景双人, narrative purpose: 笑点在同框对照：上半身礼让与下半身暗手必须同一画面，运镜会破坏对照

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The man on the left and the woman on the right sit opposite each other at the dining table with the single slice of strawberry cake on its white plate exactly between them at the center of the frame. Both wear polite, restrained smiles and look into each other's eyes. The man raises his right hand in an open-palm gesture inviting her to take the cake first, while his left hand slides slowly and secretly under the table edge toward the plate. At the same time the woman waves her left hand in a modest refusing gesture, while her right hand also creeps slowly under the table toward the plate from her side. Their upper bodies stay courteous and almost still, shoulders relaxed, heads slightly tilted, while the two hidden hands move in slow, even, competing lines below the table edge, approaching each other but not yet touching. Neither of them looks down at their own hand. The comedy comes from the contrast between the polite faces above the table and the secret hands below it, held in one frame. Their smiles stay controlled, mouths closed, no exaggerated expressions, only small blinks and steady breathing. The cake, the empty plates and the teacups on the table do not move. The action unfolds in three beats: the polite gestures rise, the hidden hands begin their slow advance, and both hands freeze for half a second as they nearly meet under the table while the smiles remain unchanged. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Quiet living room ambience, soft fabric movement, a faint clink of teacups on the table, natural breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```

## A1-S3（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## A1-S4（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## A1-S5（生成镜）

```text
subject_definitions:
<Subject 1> the man in the mustard yellow sweater seated left, <Subject 2> the woman in the teal cardigan seated right, and <Subject 3> a third man in a grey hoodie standing behind the table holding a fork, with the empty cake plate in the center.

summary:
A 4-second live-action shot (A1-S5) from the 都市生活喜剧 test scene: 全景, narrative purpose: 反转靠空间揭示：丙一直在桌对面，宽景别让观众与角色同时发现

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The wide frame shows the dining table with the now empty white plate in the center, only a smear of cream left on it. The man on the left and the woman on the right both look down at the empty plate at the same moment, freeze for half a second, then lift their heads together toward the third man standing behind the far side of the table. The third man, in a grey hoodie, stands still holding a fork, a small trace of cream at the corner of his mouth, and gives a small innocent shrug with both palms slightly raised. The seated pair keep their mouths slightly open without speaking, eyebrows raised, their earlier polite smiles completely gone. Nobody stands up and nobody points; the reversal is carried only by the three eyelines meeting over the empty plate. The man in the mustard sweater stays on the left, the woman in the teal cardigan stays on the right, and the third man remains in the background center-right, slightly darker than the seated pair. The beat order is exact: both look down, a shared pause, both look up together, the shrug, then a held still moment of disbelief. The sofa, the window daylight and the tableware remain unchanged throughout. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Quiet living room ambience, soft fabric movement, a faint clink of teacups on the table, natural breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```
