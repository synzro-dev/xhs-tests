# Manifest
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

```text
cinematic-director/
├── SKILL.md
├── README.md
├── MANIFEST.md
├── CHANGELOG.md
├── INTEGRATION_WITH_PARENT_SKILL.md
├── MUSE_CODE_INSTALL_AND_CALL.md
├── references/
│   ├── decision-engine.md
│   ├── shot-language.md
│   ├── camera-movement.md
│   ├── blocking.md
│   ├── lens-composition.md
│   ├── lighting-color.md
│   ├── continuity.md
│   ├── editing-sound.md
│   ├── h3-adapter.md
│   ├── comfyui-workflow.md
│   ├── qc-repair.md
│   ├── source-integration.md
│   ├── d11-emotion-driven-camera.md
│   ├── d12-character-camera-blocking.md
│   ├── d13-sequence-visual-storytelling.md
│   ├── d14-camera-movement-qc.md
│   └── d15-visual-consistency.md
├── templates/
│   ├── director-book.md
│   ├── shot-plan.csv
│   ├── blocking-sheet.md
│   ├── keyframe-brief.md
│   ├── h3-shot-prompt.md
│   ├── cinematic-qc.md
│   └── movement-exception-register.csv
└── evals/
    ├── README.md
    ├── test-cases.md
    ├── expected-behavior.json
    └── acceptance-checklist.md
```

The parent project's existing production directories remain authoritative. The above is the Skill package only.
