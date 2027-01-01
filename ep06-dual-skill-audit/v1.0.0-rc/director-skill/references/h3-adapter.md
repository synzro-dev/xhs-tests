# MODEL ADAPTER:H3 — MiniMax H3 Adapter（当前PROFILE默认）
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

## 1. Scope

This is an adapter for the user's existing local MiniMax H3 workflow. It does not assert undocumented H3 capabilities. Verify current model version, node implementation and prompt contract before production.

## 2. Six-part schema (fixed order)

1. `subject_definitions`
2. `summary`
3. `retention_analysis`
4. `detailed_description`
5. `overall_soundscape`
6. `non_diegetic_music`

Do not rename, reorder, omit or merge fields.

## 3. Word-count and language rules

- `detailed_description`: 350–500 English words per shot (H3 adapter parameter).
- Follow the exact parent template and current H3 prompt-writing reference if present.
- Chinese dialogue appears only inside `<d>[Chinese]台词</d>`.
- Do not put VO / OS / OFF into `<d>` unless the parent rule explicitly changes.
- Keep voice identity and dialogue attribution aligned with the locked dialogue-to-shot table.
- Do not add, paraphrase, translate or repair locked dialogue.
- The six-part schema is not permission to invent sound or music. Follow the episode cue sheet and parent sound rules.

## 4. Camera mode language

**LOCK (default):**
- Explicitly state static locked-off / fixed camera / fixed framing.
- No push-in, zoom, pan, tilt, orbit, tracking, crane, reframing or camera drift.
- Opening and ending composition remain consistent unless subject motion changes the subject within the frame.
- Never write a moving-camera verb in a LOCK prompt.

**MOVE:**
- Omit locked-off language.
- State exactly one registered primary move, path, direction, speed, duration, start and end composition.
- State whether focus changes separately.
- Do not add unregistered camera movement.

**COMPOUND:**
- Use only when approved and testable.
- List each movement in order, with timing and end state.
- Avoid combining more than two camera movements in one generated clip unless a test proves reliability.
- Must pass a single-shot test before batch generation.

The parent Skill's §43.3 exact wording supersedes this summary if the live source differs.

## 5. Action writing

Use a physically observable sequence:
- starting pose;
- trigger;
- body/hand/foot action;
- contact point and direction;
- reaction;
- final pose / held end state.

Avoid abstract directions such as "looks cinematic", "moves dramatically", "fights intensely". Specify who moves, which limb, toward what target, at what pace, and where the action stops.

## 6. Prompt assembly checklist

- subject identity and references are correctly mapped;
- cast count complies with parent rule;
- scene and color lock are consistent;
- camera mode is explicit and non-contradictory;
- one dominant action arc;
- first/last frame defined;
- dialogue and voice source are exact;
- no unapproved new sound/music;
- `detailed_description` word count 350–500 (H3 adapter check);
- all six fields present and ordered;
- target frame size, FPS and duration come from episode config, not hardcoded defaults.

## 7. Do not overstate

Prompt syntax does not guarantee the generated result. A prompt can be structurally valid while the rendered video has camera drift, face changes, limb errors, failed choreography or incorrect dialogue. Visual review remains mandatory.
