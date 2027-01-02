> PILOT-001 受控试运行 · V1.0.0 基线（锚点 975a4107cbf3676c9360e92cf6145d2877a13586）· 本文件为测试产物，不修改正式 Skill，不触碰 EP06 资产。

# 喜剧《最后一块蛋糕》A2 假装不在意 · H3 提示词包

模式选择：工作站 8765 工作台实测仅支持 R2V（参考图生视频）与 I2V（首帧生视频），无纯文本 T2V 入口；本项目无既有定妆参考图，故先以 FLUX.1 schnell 文生图生成每场景 1 张关键帧锚图（人物/服装/场景/左右位），再以 Ref2VA 六段式（subject_definitions/summary/retention_analysis/detailed_description/overall_soundscape/non_diegetic_music）编译生成镜。理由：六段式为当前 PROFILE 默认 H3 Adapter 且为已验证链路；T2VA 基础三字段在本工作台无执行入口，写了也无法真实生成，故不采用。提示词英文净化，中文仅 C1-S4 台词进 <d>[Chinese]路上小心。</d>。detailed_description 词数机检 350-500（见 05_GENERATION/parameters）。

## A2-S1（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## A2-S2（生成镜）

```text
subject_definitions:
<Subject 1> the man in the mustard yellow sweater seated on the left end of the sofa in the foreground, and <Subject 2> the woman in the teal cardigan walking in the background passage holding a cup, with blurred plant leaves in the lower left foreground.

summary:
A 4-second live-action shot (A2-S2) from the 都市生活喜剧 test scene: 中景（前景遮挡）, narrative purpose: 遮挡与纵深让观众先发现乙，甲的整理动作与乙接近形成倒计时

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The man sits on the left end of the sofa in the foreground, pretending to look at his phone, while blurred green plant leaves occupy the lower left corner of the frame. In the background passage behind the sofa, the woman enters from the right holding a cup in her left hand and walks slowly toward the left, looking straight ahead, not at him. As she approaches, the man puts his phone down on his knee, straightens his back, smooths the front of his mustard sweater with one hand and tidies his hair with the other, performing these small grooming actions with excessive care while keeping his eyes fixed on the phone. His mouth is pressed into a controlled line and his breathing stays deliberately even. The woman continues her unhurried walk behind him, slightly soft in focus but clearly recognizable, her teal cardigan and low ponytail unchanged. The shot ends as she reaches the point directly behind him. The audience sees her before he admits he has noticed her, and the fixed frame lets her approach act as a quiet countdown against his grooming. The sofa, the coffee table with a water glass and the window daylight stay constant. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Soft party room ambience in the distance, faint footsteps on the floor behind the sofa, fabric rustle, quiet breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```

## A2-S3（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。

## A2-S4（生成镜）

```text
subject_definitions:
<Subject 1> the man in the mustard yellow sweater seated left foreground, and <Subject 2> the woman in the teal cardigan standing at the far end of the background passage on the right holding a cup.

summary:
A 4-second live-action shot (A2-S4) from the 都市生活喜剧 test scene: 中景双人纵深, narrative purpose: 双回头同框才成立，固定机位让视线相撞的时机自己发生

retention_analysis:
Preserve from the reference image: character identity, hairstyle, clothing colors and style, left-right positions, set layout, prop identity and position, lighting direction and color palette. Do not preserve the exact frozen pose; the action described in the detailed description must be performed.

detailed_description:
The camera is completely static and locked off on a fixed tripod at eye level, with fixed framing and fixed focal length for the entire shot: no push-in, no zoom, no pan, no tilt, no tracking and no reframing. Only the subjects move inside the frame, and the opening and closing compositions match. The man remains seated on the left foreground of the sofa, and the woman has reached the far end of the background passage on the right, cup still in her left hand. After a moment of forced stillness, the man slowly turns his head to look back toward her. At exactly that moment she also turns her head back toward him. Their eyes meet across the room and hold for a brief beat. Then both react at once: he snaps his gaze down to the lower left, back to his phone, while she turns her face up toward the window on the upper right, pretending to look outside. The movement order matters: his slow look back, her simultaneous turn, the short shared eye contact, the fast double avoidance, and finally a held pause in which neither moves and the room feels awkwardly quiet. His shoulders rise slightly during the eye contact and drop when he looks away. Her eyebrows lift a fraction before she turns away. The plant leaves in the lower left foreground, the sofa and the window light remain unchanged, and the distance between them stays at its maximum. Identity, hairstyle, clothing colors and left-right positions stay exactly consistent with the reference image for the whole shot; nobody changes clothes, nobody swaps sides, and no extra person enters the frame. Hands and limbs remain anatomically correct, with exactly the correct number of arms, hands and fingers visible for each person, and no duplicated limbs, no reflections acting as extra people and no split-screen or divider lines. Skin texture stays natural and realistic with visible pores and fabric detail, without plastic smoothing or beauty-filter gloss. The lighting direction, color temperature and background layout do not change during the shot, and no text, subtitles, logos or watermarks appear anywhere in the frame. The performance stays at natural human speed with normal blinking and breathing, small asymmetries in the face and hands, and clear start, action and end states so the shot can be cut cleanly against its neighbors.

overall_soundscape:
Soft party room ambience in the distance, faint footsteps on the floor behind the sofa, fabric rustle, quiet breathing; no dialogue in this shot.

non_diegetic_music:
N/A
```

## A2-S5（设计镜，本轮不生成）

镜头卡见 SHOT_CARDS.md；不生成原因：第一阶段每场景限 2 镜，优先验证代表性调度/反转/线索镜。
