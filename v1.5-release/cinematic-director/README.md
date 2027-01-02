# 导演skill（Cinematic Director PRO）· 套装 V1.5（2027-01-02 甲方批准正式切换，V1.0 STABLE BASELINE 保留回滚；内部版本 2.0.3+V1.5 director-method）
> V1.5 集成：references/director-method.md 通用导演方法+实验五件（01-04/06；05 不存在，编号跳号保留不补造，详见 SKILL.md 三分清单）+references/interaction-protocol-v15.md 交互协议。未集成清单见 SKILL.md 本体「V1.5 三分清单」。
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

Independent adaptive director + cinematography Skill for AI short-drama production.

## Install

将候选包 director-skill/ 内部全部内容安装到 .agents/skills/cinematic-director/（导演 Skill，技术ID cinematic-director）：

```text
.agents/skills/cinematic-director/
```

If Muse Code is configured to discover project-local skills from `.agents/skills/`, it should be available after a new session or skill refresh. If your Muse installation uses a different skills directory, use that configured path; do not duplicate it into the parent production Skill.

## First invocation

```text
Read .agents/skills/cinematic-director/SKILL.md.
Use cinematic-director in DIRECTOR_ANALYSIS mode for the current scene.
First inspect the current locked script, project config, cast/scene asset bible,
parent drama-production Skill and current shot list. Do not edit approved files.
Return a director's book and list of conflicts / missing inputs.
```

## Operating stages

1. Install in a branch or project copy.
2. Ask Muse to audit the parent Skill and project config read-only.
3. Run the evaluation cases in `evals/`.
4. Run a pilot scene in `DIRECTOR_ANALYSIS` and `SHOT_PLAN`.
5. Human producer approves camera modes and shot plan.
6. Generate one H3 test shot per new MOVE/COMPOUND pattern.
7. Only after visual review, release approved prompts to the batch queue.
8. Compare generated footage with the shot plan; record failures and repairs.

## Important project-specific compatibility

The Skill intentionally preserves the user's existing production rules:
- Parent Skill's precedence and §0 / §43 governance remain above this Skill.
- Default camera mode is LOCK.
- MOVE / COMPOUND are exception modes: register the movement, start/end framing, extent, and test one shot before batch generation.
- Never combine `locked-off` with a push, pan, tilt, zoom, orbit, tracking move or reframe in the same prompt.
- H3 prompt has six fields in this exact order:
  `subject_definitions`, `summary`, `retention_analysis`, `detailed_description`,
  `overall_soundscape`, `non_diegetic_music`.
- H3 `detailed_description` target: 350–500 English words per shot (MODEL ADAPTER:H3 parameter; current PROFILE default).
- Dialogue convention: Chinese dialogue only inside `<d>[Chinese]... </d>`; VO/OS/OFF handling follows parent Skill.
- Do not silently change project aspect ratio, frame size, FPS, duration, cast limits, voice locks, color locks, or audio delivery targets.
- LOCK/MOVE/COMPOUND interpretation follows the current parent §43.3 rule and approved project config.

These constraints are read from the user's prior production materials and must be rechecked against the actual current parent Skill at deployment. If the live parent Skill differs, stop and report.

## Four reference projects

This Skill is an original synthesis, not a fork or copied bundle. See `references/source-integration.md` for the verified repositories, what is being learned, what is not being copied, and licensing boundaries.

## Folder map

See `MANIFEST.md`. Templates and eval cases are intentionally included so the Skill can be tested and maintained.
