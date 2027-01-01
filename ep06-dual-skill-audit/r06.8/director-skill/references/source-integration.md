# Four reference projects — verified synthesis and boundaries

This Skill is an original synthesis of public concepts and production patterns, not a code/documentation fork. Read the linked repositories before adopting code or installing dependencies.

## 1. AustinZ21 / cinematic-skills

Repository: https://github.com/AustinZ21/cinematic-skills

Useful concepts:
- `shot-director` vocabulary and camera-move distinctions;
- 22 movement patterns;
- movement prompts with explicit start / path / stop / invariants;
- scene-task and emotion-based shot planning;
- still-to-film pipeline thinking and failure checklists.

Integrated here:
- `references/camera-movement.md`
- `references/decision-engine.md`
- `references/comfyui-workflow.md`
- `references/qc-repair.md`

## 2. wuwangzhang1216 / DirectorSKILL

Repository: https://github.com/wuwangzhang1216/DirectorSKILL

Useful concepts:
- director/previs operating stance;
- script breakdown → beats → director's book → blocking → shot list → keyframes → video prompts → adapter → QC;
- output modes for analysis, shot plan, keyframe pack, motion prompt, continuity bible and repair;
- model adapters and reusable templates.

Integrated here:
- `SKILL.md` workflow and output modes;
- `references/decision-engine.md`
- `references/blocking.md`
- `references/continuity.md`
- `templates/`

## 3. orange438 / fal.ai-Skills cinematography

Repository: https://github.com/orange438/fal.ai-Skills/tree/main/skills/cinematography

Useful concepts:
- concrete shot inputs (subject/action, medium, genre/mood, framing, movement, lens feel);
- reference-driven cinematography guidance;
- separating shot language, lighting/lens/color and examples;
- capability / endpoint routing as a separate concern.

Integrated here:
- `references/shot-language.md`
- `references/lens-composition.md`
- `references/lighting-color.md`
- target-model constraints in `references/h3-adapter.md`

This package does not require fal.ai or its CLI.

## 4. afj176 / open-cinema-studio

Repository: https://github.com/afj176/open-cinema-studio

Useful concepts:
- ComfyUI-centered local filmmaking pipeline;
- cast reference, world plate, storyboard, keyframe, image-to-video, continuation and final assembly;
- shot language as structured fields;
- take tracking and visual inspection;
- workflow JSON and custom-node integration.

Integrated here:
- `references/comfyui-workflow.md`
- `references/continuity.md`
- `templates/keyframe-brief.md`
- `references/qc-repair.md`

Important limitation: the repository's described video engine and hardware requirements are not automatically transferable to the user's H3 workflow. Its documented LTX 2.5 pipeline, model dependencies, VRAM needs and nodes must not be represented as H3 capabilities.

## 5. Legal and technical boundaries

- Respect each repository's license and attribution requirements before copying code or text.
- This package contains original summaries and operational rules, not copied source files.
- A repository feature is not automatically a feature of Muse, ComfyUI or H3.
- Record exact versions and test local compatibility before using external code or nodes.
