# Integration contract with the existing drama-production Skill
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

## 1. Relationship

`cinematic-director` is a specialist Skill, not a replacement production OS. The existing drama-production Skill owns the whole short-drama process and its immutable rules. This Skill owns the director/DP decisions that sit between a locked script and an approved shot plan.

## 2. Parent production facts to preserve

Based on the production package and audit materials previously supplied:
- Existing parent Skill has a governance layer at §43; priority is §0 iron rules > §43 > §1–§42 method cards.
- §43.3 is the unique camera-mode definition: default LOCK; MOVE/COMPOUND require exception registration, explicit movement vocabulary and start/end framing, and a single-shot test before batch.
- H3 uses a six-part schema, fixed order:
  1. `subject_definitions`
  2. `summary`
  3. `retention_analysis`
  4. `detailed_description`
  5. `overall_soundscape`
  6. `non_diegetic_music`
- `detailed_description` 350–500 words is an H3 MODEL ADAPTER parameter (current PROFILE default H3), not a universal CORE rule.
- Chinese dialogue is placed only in `<d>[Chinese]... </d>`; voice-over / off-screen classifications follow the parent rule.
- Current examples include 9:16 vertical delivery and 768×1344 / 24fps, but these are episode-specific, not universal defaults.
- Shot IDs are append-only; new shots should use suffixes rather than renumbering existing shots.
- Approved/locked artifacts must not be overwritten; use versioned revisions and change logs.

## 3. Scope boundary

| Task | Owner |
|---|---|
| Script, dialogue, character canon, voice rules | Parent production Skill |
| Episode specs, budget, production state, version control | Muse + parent Skill |
| Director's intent, beat-to-shot logic, shot coverage | This Skill |
| Composition, lens intent, camera movement, blocking | This Skill |
| D08 compilation | Universal shot card (CORE) → PROFILE-selected MODEL ADAPTER; current default H3 six-part output retained in full |
| Asset identity locks and final approval | Parent Skill + producer |
| Actual video generation | Configured H3/ComfyUI workflow |
| Final editorial and delivery approval | Parent Skill + producer |

## 4. Read-before-write protocol

Before writing any project file, Muse must:
1. Read the live parent Skill in full, including §0 and §43.
2. Read the episode config and approved aspect ratio / resolution / FPS / duration.
3. Read locked script and current character, location, prop and color bibles.
4. Read current shot plan and any existing MOVE/COMPOUND register.
5. Compare live rules against this contract.
6. If any conflict exists, create a conflict report and stop the affected output.

## 5. No parent modifications

Do not edit, append, rename, or reorganize the parent Skill. Do not rewrite §43.3 or migrate camera rules into the parent. This Skill only references those rules.

## 6. Conflict report format

- `conflict_id`
- parent file + section
- cinematic-director file + section
- exact conflicting statements
- production impact
- safe recommendation
- producer decision required: yes/no
- status: OPEN / RESOLVED / DEFERRED

## 7. Return interface

Every invocation should return:
- `status`: DRAFT / REVIEW / REVISION / APPROVED / REJECTED
  (legacy aliases, read-only: WAITING_REVIEW=REVIEW, REWORK=REVISION)
- `source_script_version`
- `source_asset_versions`
- `director_decisions`
- `shot_plan_path`
- `d01_d10_paths` (standard artifacts D01–D10, templates in `templates/EPxx-D01…D10-*.md`)
- `approval_gate`【旧G1-G4编号已废止】: 按剧组Skill §45.1子节点 G1-A(D01–D03)/G1-B(D04–D06)/G1-C(D07)/G2-A(D08机检)/G2-B(D09/D14)/G3-A/G3-B(D10)/G4
- `exceptions`
- `unresolved_conflicts`
- `qc_findings`
- `producer_approval_required`

Flow P0–P10 with gates G1–G4 is defined in SKILL.md "Collaboration system"
(producer-approved 2027-01-01). D08 prompts must carry locked dialogue verbatim
in `<d>[Chinese]…</d>` plus VOICE_LOCK; empty/punctuation-only dialogue is a
P0 BLOCK in the parent gate checker. Never mark `APPROVED` without explicit
producer approval; never bypass the parent scheduler to submit generation.
