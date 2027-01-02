# Muse Code — Install, call, and maintain
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

## A. Install into project

1. Back up the current project or create a Git branch.
2. 将 director-skill/ 内部全部内容复制到 .agents/skills/cinematic-director/（导演 Skill）。
3. Do not modify `.agents/skills/<existing-drama-skill>/`.
4. Confirm Muse Code's skill discovery path. If `.agents/skills/` is not configured in the current Muse build, use its configured project-local skill path; do not guess a global path.
5. Start a new Muse session or refresh its skill index.
6. Ask Muse to list discovered skills and confirm `cinematic-director` is available.

## B. First-run read-only audit prompt

```text
Do not edit any files. Load .agents/skills/cinematic-director/SKILL.md.
Inspect the existing drama-production Skill, especially §0 and §43,
the current episode configuration, locked script, asset bible, shot list,
and H3 prompt rules. Return:
1) exact paths and versions read,
2) compatibility matrix,
3) conflicting rules,
4) missing inputs,
5) suggested pilot scene.
Do not create or overwrite production files.
```

## C. Normal scene workflow

```text
Use cinematic-director in SCENE_PACKAGE mode for [scene ID].
Source script: [path + version].
Target: MiniMax H3 via the existing local ComfyUI pipeline.
Do not change locked dialogue or character assets.
Read all relevant parent rules first.
Default every shot to LOCK. Any MOVE or COMPOUND must be justified,
registered, and isolated for one-shot testing before batch generation.
Save draft outputs only in the existing project folders with a new version.
Return P0/P1/P2 QC and wait for producer approval.
```

## D. Specific task commands

```text
DIRECTOR_ANALYSIS: Explain the scene's dramatic beats, subtext and visual strategy.
SHOT_PLAN: Produce shot IDs, coverage, camera mode, framing, blocking and continuity.
KEYFRAME_PACK: Write first-frame / last-frame composition briefs.
PROMPT_PACK: compile universal shot cards via PROFILE-selected MODEL ADAPTER (current default H3: full six-part H3 schema).
QC_REVIEW: Compare each rendered take with the approved shot plan.
REPAIR_PLAN: Recommend one major variable change per retry.
```

## E. Approval and production gate

- Director draft: `DRAFT`
- Waiting on producer: `REVIEW` (legacy alias `WAITING_REVIEW`, read-only)
- Producer explicitly approves: `APPROVED` (producer only; never infer)
- Returned for fixes: `REVISION` (legacy alias `REWORK`, read-only), then back to `REVIEW`
- Rejected: `REJECTED` (keep old version, bump version, log changes)

Approval gates: sole definition in parent Skill §45.1 (G0-G4 with sub-nodes G1-A/B/C, G2-A/B, G3-A/B); D01-D10 map to those sub-nodes, no local gate definition.

Only `APPROVED` shot plans may be handed to prompt production. Only one-shot tested movement exceptions may enter a batch queue.

## F. Git and versioning

- Commit the Skill separately from the parent Skill.
- Use semantic versioning: major = workflow/schema break; minor = new capability/reference; patch = correction.
- Do not overwrite locked episode files.
- Store generated prompt and shot-plan versions alongside the episode.
- Record model name, exact version, settings, seed, ComfyUI workflow ID and date for each accepted take where available.

## G. Maintenance

After every pilot episode:
1. Collect actual render failures.
2. Add only reproducible findings to `references/qc-repair.md`.
3. Update `evals/` with a regression case.
4. Mark model-specific capabilities `VERIFIED`, `TESTED`, `UNVERIFIED` or `RETIRED`.
5. Do not convert one successful seed into a universal guarantee.
