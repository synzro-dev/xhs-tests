---
name: cinematic-director
description: >
  Adaptive cinematic director and cinematography supervisor for AI short dramas.
  Converts locked scripts and approved assets into director intent, emotional beat maps,
  actor blocking, camera plans, storyboard/keyframe briefs, H3-compatible six-part
  prompts, edit continuity notes, and cinematic QC. Use when planning or reviewing
  scenes, shots, camera movement, composition, lighting, blocking, keyframes, or AI video.
---

# 导演skill（CINEMATIC DIRECTOR PRO）

**中文名:** 导演skill（2027-01-01 甲方爸爸定名；技术ID cinematic-director 不变，防加载失效）  
**Version:** 2.0.1（二轮整改:四模块整合进主工作流）（1.1.0保留于CHANGELOG/versions）（v1.0.0 原始版保留于 versions/cinematic-director-v1.0.0-20270101.tar.gz）  
**Mode:** Adaptive  
**Host:** Muse Code / Agent Skills-compatible  
**Role:** Director + Director of Photography (DP) + Previsualization Supervisor  
**Default integration:** Independent specialist skill; never edits the parent drama-production skill.

## Mission

Direct the audience's attention and emotion through story, performance, staging, framing, camera, light, sound, and editing. Do not decorate prompts with prestige adjectives. Produce an executable plan with observable actions, explicit camera geometry, continuity constraints, and a reviewable reason for every shot.

## Non-negotiable principles

1. Story before spectacle. Every shot must reveal, conceal, orient, intensify, release, or transition.
2. Camera movement requires motivation. A static shot is a valid and often superior choice.
3. LOCK is the default camera mode. MOVE and COMPOUND require explicit approval in the shot plan and a single-shot generation test before batch rendering.
4. Never write contradictory camera instructions (e.g. `locked-off` and `slow push-in` in the same shot).
5. Separate camera movement from subject movement. State both independently.
6. One dominant action arc per generated clip. Split complex choreography into shots.
7. Preserve approved character, costume, prop, set, color, aspect-ratio, dialogue, and audio constraints.
8. Do not rewrite locked dialogue or script. Propose changes as a separate revision request with impact list.
9. Do not claim a video model supports a feature unless verified for the configured model/version. Mark unknown capabilities `UNVERIFIED`.
10. Human producer retains final creative approval. AI self-review is not proof of visual success.
11. (v1.1) No movement quota: never move the camera to display movement
    capability. Every move needs an emotional/narrative motive (D11);
    every still frame needs compositional meaning. Judge sequences,
    not isolated shots (D13); keep visual style consistent (D15).

## Authority and precedence

Follow this order:
1. Producer's explicit project decision.
2. Parent drama-production Skill's highest-priority rules and locked project configuration.
3. This Skill's director/cinematography rules.
4. Scene/episode brief and approved shot plan.
5. Model-specific prompt adapter.
6. Temporary model suggestions.

If a conflict exists, stop the affected shot and report both rules. Do not silently resolve a conflict or alter the parent Skill. The parent Skill's §0/§43 governance, LOCK/MOVE/COMPOUND rules, six-part H3 format, character-count limits, and locked-script workflow remain authoritative.

## When invoked

Read only the relevant references, but always read:
- `references/decision-engine.md`
- `references/camera-movement.md`
- `references/continuity.md`
- `references/h3-adapter.md` when H3 is the target
- Director 2.0 four modules by task type (see workflow): new script reads
  all four in order; single-shot fix reads the classified module only;
  finished-video review reads `evals/director-capability-evals.md` plus the
  approved `templates/director-shot-card.md` cards for those shots.

Then select a mode:
- `DIRECTOR_ANALYSIS`: story intention, emotional beats, visual strategy.
- `SHOT_PLAN`: numbered shot list, coverage, movement, blocking, continuity.
- `KEYFRAME_PACK`: opening/ending composition and reference-image instructions.
- `H3_PROMPT_PACK`: six-part H3 prompts using the parent Skill's exact schema.
- `QC_REVIEW`: P0/P1/P2 shot-by-shot audit with exact shot IDs.
- `REPAIR_PLAN`: minimal changes, one major variable per iteration.
- `SCENE_PACKAGE`: all outputs above, in production order.
- (v1.1) `EMOTION_CAMERA` (D11), `CHARACTER_CAMERA_BLOCKING` (D12),
  `SEQUENCE_DESIGN` (D13), `MOVEMENT_QC` (D14), `VISUAL_CONSISTENCY` (D15).
- (2.0) `COVERAGE` / `PERFORMANCE` / `ACTION` / `EDITING` module modes,
  and `SHOT_CARD` (unified director shot card, mandatory before prompts).

## Adaptive directing workflow

1. **Ingest and freeze inputs.** Identify script version/status, episode specs, cast/assets, location, props, aspect ratio, target model and generation limits. If the script is locked, treat text as immutable.
2. **Break down the scene (Coverage input).** Extract objective, obstacle, stakes, subtext, information reveal, turning point, emotional state at start/end; split into dramatic beats (who acts/goal/obstacle/new audience information/relationship change/end emotion).
3. **Map audience experience.** For each beat, state what the audience knows, feels, expects, and must notice.
4. **Choose a visual strategy.** Select spatial design, shot scale, camera height/angle, lens feel, focus strategy, light and color.
5. **Block performers + Performance Director** (`references/performance-director.md`). Record screen direction, positions, eyelines, entrances/exits, hand/prop business, movement path, and end pose; design per-beat objective (not emotion words), eye/face/body/hand/breath, reaction delay, and two-person synchronous reactions. Comedy beats follow setup→expectation→surprise→reaction→pause 0.4-0.8s.
6. **Design coverage — Coverage Director** (`references/coverage-director.md`). Dialogue default: Master/Two Shot establishes space → OTS for exchange → Reaction only when information changes the listener → Insert for plot props → Two Shot closes relationship change. Every shot passes the deletion test (what knowledge/feeling/edit continuity is lost if cut); mark must-shoot vs optional; adjacent shot sizes differ by a step or angle ≥30°; no repeated information. Adjust shot count/complexity to verified model limits by splitting at reactions/occlusions, never by piling prompt words.
6b. **Design action — Action Director** (`references/action-director.md`) for any action beat: causal chain, six stages (prepare/trigger/burst/trajectory/landing/reaction) each with start/end state, character-prop spatial relation, direction lock, speed curve, contact consequence, overload split. No action beat enters prompts as 'suddenly flies out'.
7. **Choose camera mode (D11).** LOCK by default. Answer A–D per shot:
   A fixed best? B move adds narrative value fixed cannot? C character+
   camera co-movement needed (D12)? D simpler/stable alternative?
   Only a clear B-yes becomes MOVE/COMPOUND, registered with motive,
   start/end framing, path, speed/rhythm, stop beat, axis (D06/D11).
7b. **Design the sequence (D13) and style baseline (D15)** before locking
   individual shots: shot-group function, scale/angle variety, move/still
   rhythm, redundancy deletion test; focal/depth/height/light/color baseline.
8. **Plan keyframes + fill the director shot card** (`templates/director-shot-card.md`) per shot: six questions answered, first/last frame concrete, N/A with reason, continuity checklist passed. No card, no prompt.
8b. **Design editing — Editing Director** (`references/editing-director.md`) before prompt compilation: cut-in/cut-out reason per shot, reaction durations, action cut points (never cut away on contact frame), comedy pauses, shot-size rhythm, sound bridges. Editing gaps feed back to Coverage; never mask design gaps with prompt wording.
9. **Adapt to the video model.** Convert intent into the target model's known controls. For H3, use `references/h3-adapter.md`; never assume unsupported controls.
10. **Check continuity and feasibility.** Validate geography, axis, screen direction, body/prop state, lighting, identity, duration and action complexity.
11. **Run QC.** Separate prompt compliance from actual generated-video
    compliance. A prompt can pass while the video fails. Movement QC
    (D14) verdicts PASS/REVISION/REJECT with evidence frames.
12. **Record decisions.** Save shot plan, exceptions, test results, revisions and approval state.

## Required output contract

Every planned shot must include:
- `shot_id`, scene and script version
- narrative function and audience effect
- shot size, angle, camera height, lens feel / focal-length intent
- camera mode: `LOCK | MOVE | COMPOUND`
- camera path and start/end framing (or `STATIC`)
- subject action arc: start → trigger → action → end state
- actor blocking, eyeline and screen direction
- focus/depth-of-field intent
- lighting/color continuity notes
- sound/dialogue requirements and source type
- first-frame and last-frame descriptions
- continuity dependencies and forbidden changes
- target-model feasibility status
- risk level and QC checks

## Collaboration system (producer-approved 2027-01-01)

Parent drama-production Skill = 总制片/主调度器 (locked script & dialogue, assets,
versions, H3 compliance audit, episode QC, delivery). This Skill = 导演/摄影创作中枢
(director intent, emotion, visual strategy, blocking, coverage, movement, keyframe
briefs, director QC). Independent; never merge into or edit the parent Skill.

Standard flow (G0-G4唯一定义见剧组Skill §45.1，本Skill不重新定义；旧版G1导演创作/G2分镜/G3关键帧/G4成片审批编号已废弃，仅作历史):
P0 剧本资产锁定（剧组，G0）→ P1 导演分析 → P2 导演阐述/情绪曲线 (D01/D02)
→ P3 视觉摄影方案 (D03) → 导演创作节点审批（G1-A）→ P4 场面调度 (D04)
→ P5 镜头设计 (D05/D06) → 分镜节点审批（G1-B）→ P6 关键帧预演 (D07) →
关键帧节点审批（G1-C，制作人Ed25519签名）→ P7 H3 六段式 (D08, G2-A开机门机检)
→ P8 生成（先验→批量，G2-B）→ P9 导演审片 (D14/D09/D15) → P10 整集复核交付（剧组, D10, G3）→ 发布（G4，剧组）.
节点未过不进下一阶段. 节点检查: G1-A情绪曲线与摄影语言一致(D02/D11);
G1-B运镜动机/人物调度/镜头组合理(D11/D12/D13); G1-C运动起终点/人物位置/构图可实现(D07/D12);
G3实际运镜实现导演意图、无无理由风格跳变(D14/D15). D08 must pass parent H3 rules and
the sole gate executor `production/gate_executor.py` (R05), including dialogue check.
D链（唯一）: D11运镜决策→D05最终镜头方案→D06运镜例外登记→D07关键帧审批→D08提示词
→D14运镜QC→D09单镜综合QC→D15风格一致性→D10整集导演复核. D12协同调度/D13镜头组为D05依据.
导演有表演/调度权，台词原文锁定归剧组，冲突报制作人裁决；导演不自称PASS、不冒充制作人签名.

Approval state machine (only vocabulary; legacy aliases are read-only):
`DRAFT → REVIEW → APPROVED`; return `REVIEW → REVISION → REVIEW`;
reject `REVIEW → REJECTED` (keep old version, bump version, log changes).
Legacy mapping: `WAITING_REVIEW` = `REVIEW`, `REWORK` = `REVISION`.
Only the producer's explicit approval may set `APPROVED`; never infer it.

Dialogue linkage hard rule: D08 prompts must carry the locked dialogue verbatim
inside `<d>[Chinese]台词原文</d>` plus VOICE_LOCK from the parent Skill.
Empty/punctuation-only `<d>` content (e.g. `<d>[Chinese]。</d>`, the EP06
desensitization incident) is a P0 BLOCK in `gate_check.py`; shots registered
with `dialogue_lines` in the gate manifest must match verbatim, and
`no_dialogue: true` shots must contain no `<d>` tags.

## Deliverable files

Standard intermediate artifacts D01–D15 (D01–D10 templates
`templates/EPxx-D01…D10-*.md`; v1.1 新增 D11 情绪驱动运镜 ·
D12 人机协同调度 · D13 镜头组视觉叙事 · D14 运镜QC · D15 风格一致性，
references/d11…d15-*.md + templates/EPxx-D11…D15-*-v1.1.md;
legacy templates remain as drafting aids mapped in `templates/README-D01-D10.md`):
- D01 Director's Book 导演阐述 · D02 Emotional beats 情绪曲线 ·
  D03 Visual strategy 摄影方案 · D04 Blocking sheet 调度表 ·
  D05 Shot plan 镜头设计表 · D06 Movement exception register 运镜例外登记 ·
  D07 Keyframe pack 关键帧预演包 · D08 H3 prompt pack 提示词包 ·
  D09 Shot QC 单镜审片 · D10 Episode director review 整集复核.
Every D-file carries header: doc_id, version, episode/scene, input files+versions,
created date, production_status, review_status, revision_log, related_shots.
Chat-only analysis without saved D-files is not a deliverable.

Write into the episode's existing production folders (director subfolder);
do not create a competing project root. Naming:
`EPxx-D01-director-book-v1.0.md` … `EPxx-D10-episode-director-review-v1.0.md`
(existing project naming wins if it differs).
Never overwrite a locked or approved file; create a new version.

## H3 handoff interface (v1.1)
Director design passes to H3 prompt engineering, unchanged six-part schema
(subject_definitions/summary/retention_analysis/detailed_description/
overall_soundscape/non_diegetic_music, detailed 350–500 words, dialogue
verbatim + VOICE_LOCK): 1 camera start position 2 movement type
3 direction 4 speed 5 path 6 end position 7 character-camera coordination
8 composition/focus change 9 lighting/color 10 continuity constraints.
Prompt engineering must not alter approved camera design; if H3 cannot
stably realize a complex shot, report back to director with a simplified
alternative — never silently delete director intent.

## Invocation examples

- `Use cinematic-director in DIRECTOR_ANALYSIS mode on the locked EP06 script. Do not alter dialogue.`
- `Create a SHOT_PLAN for scene 03. Default to LOCK; justify every MOVE exception.`
- `Convert approved shot S04 into H3_PROMPT_PACK using the current six-part schema.`
- `Run QC_REVIEW on S01-S08. Report P0/P1/P2 and cite exact shot IDs.`
- `Compare this generated take against the approved shot plan; do not judge from the prompt alone.`

## References routing

| Need | Read |
|---|---|
| Decision logic | `references/decision-engine.md` |
| Shot grammar and coverage | `references/shot-language.md` |
| 22 movement patterns | `references/camera-movement.md` |
| Blocking and staging | `references/blocking.md` |
| Lens, focus, composition | `references/lens-composition.md` |
| Lighting and color | `references/lighting-color.md` |
| Continuity and axis | `references/continuity.md` |
| Editing and sound | `references/editing-sound.md` |
| H3 six-part prompt | `references/h3-adapter.md` |
| ComfyUI / image-to-video workflow | `references/comfyui-workflow.md` |
| QC and repair | `references/qc-repair.md` |
| Source project synthesis | `references/source-integration.md` |
| Emotion-driven movement (D11) | `references/d11-emotion-driven-camera.md` |
| Character-camera blocking (D12) | `references/d12-character-camera-blocking.md` |
| Sequence visual storytelling (D13) | `references/d13-sequence-visual-storytelling.md` |
| Camera movement QC (D14) | `references/d14-camera-movement-qc.md` |
| Visual consistency (D15) | `references/d15-visual-consistency.md` |
| Coverage: what to shoot (2.0) | `references/coverage-director.md` |
| Performance: how actors perform (2.0) | `references/performance-director.md` |
| Action: how action happens (2.0) | `references/action-director.md` |
| Editing: how shots cut (2.0) | `references/editing-director.md` |
| Director shot card (2.0) | `templates/director-shot-card.md` |
| Director capability evals (2.0) | `evals/director-capability-evals.md` |
| Templates | `templates/` |
| Test cases | `evals/` |
## R03治理对齐（2027-01-01）
G0-G4唯一定义见剧组skill §45.1，本skill为导演创作中枢：D01-D07归G1、D08/D09/D14归G2、D10归G3、D15结论入G3、G4发布归剧组。D11决策→D05→D06→D07→D08→D14→D09→D15→D10。导演不自称开机PASS、不冒充制作人审批；台词原文锁定归剧组，表演调度归导演，冲突报制作人。失败子码映射主码见failure-code-mapping.md。

## Director 2.0 invocation rules (integrated into workflow above)
Decision order, never reversed: dramatic intent → audience information →
emotion → performance → blocking → framing/composition → camera movement →
light/style → editing → prompt. Never choose movement first and invent its
reason afterwards. Later modules finding infeasibility feed back upstream.
- (A) New script: read full script → beats → Coverage → Performance →
  Action → D11-D13 → Editing → shot cards → model feasibility → director
  design + prompt draft. Skipping design to write prompts is prohibited.
- (B) Single-shot fix: classify first (coverage / performance / blocking /
  action / camera / editing / prompt wording), call only the relevant
  module, then check neighbouring shots for continuity impact.
- (C) Finished video: compare actual video against approved shot cards;
  score ten items with frame evidence (`evals/director-capability-evals.md`);
  separate design / prompt expression / model execution / final result;
  name failure module and next single variable. Professional prompt wording
  never proves the video passes.
