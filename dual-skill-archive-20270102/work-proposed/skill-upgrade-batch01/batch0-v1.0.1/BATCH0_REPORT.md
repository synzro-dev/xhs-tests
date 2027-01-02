# 批0 V1.0.1 清理报告（隔离副本，未覆盖正式版）

## 状态声明

- 本目录为 **V1.0.1 PROPOSED 清理版**：仅横幅/版本状态/元数据清理，**非量产、未替换在用版**，不标正式量产。
- 基线：双Skill套装 **V1.0.0 RELEASED / CONTROLLED PILOT**，发布锚点 commit `975a4107cbf3676c9360e92cf6145d2877a13586`，**NOT_INTEGRATED 保留**（清理不改变集成状态，未验证项不因发布/清理视为已验证）。
- 正式版 `~/workspace/custom-skills/xiaoye-juzu-skill/` 与 `~/workspace/custom-skills/cinematic-director/` 全程只读；执行前后对正式版全部63个文件做SHA256快照比对，**逐一一致，正式版未动**。
- 副本位置：`~/workspace/skill-upgrade/batch0-v1.0.1/xiaoye-juzu-skill/`、`~/workspace/skill-upgrade/batch0-v1.0.1/cinematic-director/`（含 templates/references/evals/versions 等全目录）。
- 未复制：剧组目录3个备份文件 `SKILL-backup-20261231-pre-reconstruct.md`、`SKILL-backup-20270101-pre-DG.md`、`SKILL-backup-20270101-pre-audit2.md`（历史备份，非现行Skill组成；正式版中原样保留）。导演 `versions/cinematic-director-v1.0.0-20270101.tar.gz` 已复制且未改。
- 改动总计 **18 处**，涉及4个文件；其余 56 个副本文件与正式版逐字节一致。生产规则语义零改动（证明见下）。

## 逐项差异表

| # | 文件 | 行 | 类别 | 改前 | 改后 | 理由 |
|---|---|---|---|---|---|---|
| 1 | `cinematic-director/CHANGELOG.md` | 1 | 版本状态 | ## PROPOSED-R06.8.3（未批准冻结） | ## R06.8.3〔V1.0.0发布时状态注记：原标注「PROPOSED-R06.8.3（未批准冻结）」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 文件头与V1.0.0发布事实直接矛盾，改为发布时状态注记；条目正文不动 |
| 2 | `cinematic-director/SKILL.md` | 1 | 横幅 | > 【R06.8 PROPOSED 修订稿 · 未批准 · 不覆盖正式版】 | > 【V1.0.1 PROPOSED 清理版 · 基于双Skill套装 V1.0.0 RELEASED / CONTROLLED PILOT（发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586）· 仅横幅/版本/元数据清理 · 非量产 · 未替换在用版 · NOT_INTEGRATED 保留】 | 与剧组侧同一横幅清理 |
| 3 | `cinematic-director/SKILL.md` | 2 | 版本状态 | CORE版本：V1.0.0-RC（基线R06.8.3），批准后绑定SHA。 | CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留；本副本为 V1.0.1 PROPOSED 清理版，非量产、未替换在用版）。 | RC表述更新为已发布事实+锚点 |
| 4 | `cinematic-director/SKILL.md` | 16 | 版本状态 | **Version:** 2.0.3（GPT最终审查整改:工作流编号与canonical 1-9对齐连续）（1.1.0保留于CHANGELOG/versions）（历史版本见CHANGELOG） | **Version:** 2.0.3（导演内部技术版本，与双Skill套装版本 V1.0.0 为不同维度：套装 V1.0.0 RELEASED / CONTROLLED PILOT，本副本 V1.0.1 PROPOSED 清理版非量产）（GPT最终审查整改:工作流编号与canonical 1-9对齐连续）（1.1.0保留于CHANGELOG/versions）（历史版本见CHANGELOG） | 2.0.3保留，注明与套装V1.0.0不同维度，防混读 |
| 5 | `cinematic-director/SKILL.md` | 261 | 版本状态 | ## R05架构条款【PROPOSED·CORE】 | ## R05架构条款【CORE】〔V1.0.0发布时状态注记：原标注「【PROPOSED·CORE】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 同剧组§49处理 |
| 6 | `cinematic-director/SKILL.md` | 269 | 版本状态 | ## R06 生产环境约束【PROPOSED】 | ## R06 生产环境约束〔V1.0.0发布时状态注记：原标注「【PROPOSED】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 同剧组R06处理 |
| 7 | `cinematic-director/SKILL.md` | 279 | 版本状态 | ## D08适配接口（历史R06.1提出，现行）【PROPOSED】 | ## D08适配接口（历史R06.1提出，现行）〔V1.0.0发布时状态注记：原标注「【PROPOSED】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 同上，保留历史出处标注 |
| 8 | `cinematic-director/SKILL.md` | 281 | 版本状态 | CORE版本：V1.0.0-RC（基线R06.8.3）批准后SHA绑定 | CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留） | 尾部四层统一行RC表述同步 |
| 9 | `xiaoye-juzu-skill/SKILL.md` | 1 | 横幅 | > 【R06.8 PROPOSED 修订稿 · 未批准 · 不覆盖正式版】 | > 【V1.0.1 PROPOSED 清理版 · 基于双Skill套装 V1.0.0 RELEASED / CONTROLLED PILOT（发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586）· 仅横幅/版本/元数据清理 · 非量产 · 未替换在用版 · NOT_INTEGRATED 保留】 | 与V1.0.0已发布事实矛盾；改为V1.0.1清理版横幅并声明非量产/未替换/NOT_INTEGRATED保留 |
| 10 | `xiaoye-juzu-skill/SKILL.md` | 2 | 版本状态 | CORE版本：V1.0.0-RC（基线R06.8.3）（批准后定版并绑定SHA，见SHA核对报告） | CORE版本：V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留；本副本为 V1.0.1 PROPOSED 清理版，非量产、未替换在用版） | RC/批准后定版表述已过期，更新为已发布事实+锚点 |
| 11 | `xiaoye-juzu-skill/SKILL.md` | 16 | 版本状态 | - 版本：CORE V1.0.0-RC（基线R06.8.3），批准后定版绑定SHA； | - 版本：CORE V1.0.0 已发布（基线R06.8.3，RELEASED / CONTROLLED PILOT，发布锚点 commit 975a4107cbf3676c9360e92cf6145d2877a13586，NOT_INTEGRATED 保留；本副本 V1.0.1 PROPOSED 清理版非量产）； | 同上，架构节版本行同步 |
| 12 | `xiaoye-juzu-skill/SKILL.md` | 652 | 版本状态 | ## §45 第三轮治理（AUDIT-ROUND-03，2027-01-01，未冻结待第四轮审计） | ## §45 第三轮治理（AUDIT-ROUND-03，2027-01-01）〔V1.0.0发布时状态注记：原标注「未冻结待第四轮审计」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 章节级状态标注改为发布时状态注记，保留历史信息，不删规则 |
| 13 | `xiaoye-juzu-skill/SKILL.md` | 668 | 版本状态 | （项目状态，非CORE规则）；不冻结。 | （项目状态，非CORE规则）。〔V1.0.0发布时状态注记：原标注「不冻结」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | §46句末状态词改为发布时状态注记；同行规则文字原样保留 |
| 14 | `xiaoye-juzu-skill/SKILL.md` | 670 | 版本状态 | ### §47 R05生产门禁（2027-01-01，未冻结待第五轮独立复核） | ### §47 R05生产门禁（2027-01-01）〔V1.0.0发布时状态注记：原标注「未冻结待第五轮独立复核」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 同§45处理 |
| 15 | `xiaoye-juzu-skill/SKILL.md` | 675 | 版本状态 | ### §48 R05.1生产门禁安全加固（2027-01-01，未冻结待独立复核） | ### §48 R05.1生产门禁安全加固（2027-01-01）〔V1.0.0发布时状态注记：原标注「未冻结待独立复核」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 同§45处理；§48内UNPROTECTED/未验证标注不动 |
| 16 | `xiaoye-juzu-skill/SKILL.md` | 682 | 版本状态 | ## §49 R05架构条款【PROPOSED·CORE】 | ## §49 R05架构条款【CORE】〔V1.0.0发布时状态注记：原标注「【PROPOSED·CORE】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | PROPOSED标注改为发布时状态注记，CORE归属保留 |
| 17 | `xiaoye-juzu-skill/SKILL.md` | 690 | 版本状态 | ## R06 生产环境约束【PROPOSED】 | ## R06 生产环境约束〔V1.0.0发布时状态注记：原标注「【PROPOSED】」，为发布前历史状态；随V1.0.0 RELEASED / CONTROLLED PILOT 发布，未验证/未校准项仍按原文标注，不因发布视为已验证〕 | 同上 |
| 18 | `xiaoye-juzu-skill/skill.yaml` | 3 | 元数据 | description: 大模型拟人化剧组短剧（《今晚必须交片》）全流程：Kimi编剧GLM统筹Gemini审片WorkBuddy评审、人物图与三视图角色卡、完整资料包、H3六段式提示词、开机验收卡与防崩规则。 | description: 通用短剧生产剧组Skill（CORE）：剧本锁定、资产管理、镜头生产、质量控制、审批与版本治理，跨题材跨项目；特定题材/班底/风格/工具在PROJECT PROFILE定义，模型专属编译在MODEL ADAPTER（当前默认H3）。 | 旧项目描述同步为SKILL.md frontmatter通用描述（逐字一致） |

判断说明（章节级状态标注）：§45/§46/§47/§48/§49/R06（剧组）与 R05/R06/D08（导演）及导演 CHANGELOG 文件头的「未冻结/PROPOSED」标注与V1.0.0发布事实直接矛盾，统一改为「V1.0.0发布时状态注记」形式：原标注原文保留在注记内作为历史信息，规则条文一字未删；注记明示未验证/未校准项仍按原文标注（如§46「未校准待验证」、§48「UNPROTECTED/未验证」均原样保留），不宣称已验证。导演内部技术版本 2.0.3 与套装 V1.0.0 不同维度，保留并加注。规则行中的状态词（如剧组§44.9「未批准稿进G1」P0条文）属规则语义，未动。

## SHA256 清单

### 被改文件（改前=正式版，改后=副本）

| 文件 | 改前 SHA256（正式版） | 改后 SHA256（副本） | diff行 |
|---|---|---|---|
| `cinematic-director/CHANGELOG.md` | `71db5b41fbcb9b4d0654dc22298b19b021961dd41f72056ddcb50b1e84956cfb` | `e282cf76ff593e326186b65dc7621ac3ef690f8ec6426c33e3e281ebed31e15b` | 1 |
| `cinematic-director/SKILL.md` | `03e828dbd1626b72ad02dee0d80b75e0fe05da2242bccf0e89ad327034d53d2d` | `558c0cadc30caa656713a14544ba1b612bcf6d3760835068a1b3420b5a9652b8` | 1,2,16,261,269,279,281 |
| `xiaoye-juzu-skill/SKILL.md` | `3d33059e8bc721fbce16252e66ed3592f142e5a1c7ac10130f18d56f4d4755ae` | `54e4feb6b987039c3e1af206490c939424204c8836d43911dc1d089bcbc11d53` | 1,2,16,652,668,670,675,682,690 |
| `xiaoye-juzu-skill/skill.yaml` | `27196a7b21f8be4b4c459d16003eb426df4cb2987717d9051a06d8f3f31747ee` | `7ce29c9bada5610b0f3b7c0a89a458bf1cbc2626109162effea6c7be26ef9cee` | 3 |

### 未改文件（56个，副本与正式版一致）

| 文件 | SHA256（副本=正式版） |
|---|---|
| `cinematic-director/INTEGRATION_WITH_PARENT_SKILL.md` | `c2cf742694476348815fc8ae6aaf4bc2e78324dcdd8d8696f2576baf900e2aaf` |
| `cinematic-director/MANIFEST.md` | `d88b2524460419a86f7e0856a70fe410c3a86b3fcefa193147f309553c363756` |
| `cinematic-director/MUSE_CODE_INSTALL_AND_CALL.md` | `62a5d11658dfa1e1585c59a32d2d9b9f72ca725abb2246a481f44458109a78f9` |
| `cinematic-director/README.md` | `9f82fbc967d6beff6d2c8c10bf39aea839668370015cab5b080debfb1c4005c8` |
| `cinematic-director/evals/README.md` | `e8352d51f7a771691606158996fb019a86ff6a2144750f7b458cf248409fd18c` |
| `cinematic-director/evals/acceptance-checklist.md` | `9ead76ca1f83e271c82dd3f8d375cbe0cd1953292fb53bd9e60e48edb2f24bd9` |
| `cinematic-director/evals/director-capability-evals.md` | `783632c59945ad73953a70e4bdb557ea29ddfbae271ff12918f4c507ef6e1969` |
| `cinematic-director/evals/expected-behavior.json` | `40fee5c51199f2d362508ae2b4b784d1951c35e740728caececf4d47eaf2fc07` |
| `cinematic-director/evals/test-cases.md` | `a1c130d97e05c52393a82cf6555b33f8d8fbd357ba037e28424f805fd1bb9906` |
| `cinematic-director/references/action-director.md` | `b8cc896490adc30b4b63be5ffcaaa123a7513fffaf21d00afda006999a51fbc1` |
| `cinematic-director/references/blocking.md` | `869552ea99f9170c2370b9f7d4bbe581aecadfe659527fe7efac80d1f147bca6` |
| `cinematic-director/references/camera-movement.md` | `28404397a59ef1d31f9b41fb20360b84e4a6efd750eb5e553ea893ea4c59c036` |
| `cinematic-director/references/comfyui-workflow.md` | `83c331f0f0c3927bde722969aa5a48fb7987dfb5f2bb6b988ff83bcd6093836a` |
| `cinematic-director/references/continuity.md` | `aabb3075ff5c77179fd05023946d0ba6c11dbf69ab0ab46cc42a4c8283645bcf` |
| `cinematic-director/references/coverage-director.md` | `6ea1389e0132f482f428feb12ae85167a7f44e5a41b8af21b0bcd89ed7999f53` |
| `cinematic-director/references/d11-emotion-driven-camera.md` | `952b92468d3d8b2a3d9d03a68a8396dcb44cfb174f91fd96c43b4cdee08b6de8` |
| `cinematic-director/references/d12-character-camera-blocking.md` | `a4eee88f26afbe55b7f01275a277f6235f5efe2610c95b6228b98a8236812810` |
| `cinematic-director/references/d13-sequence-visual-storytelling.md` | `9f6fa39a885a77efd1366c18c5cb4999a7c822671bb82cf53559d1c29cffb534` |
| `cinematic-director/references/d14-camera-movement-qc.md` | `29a572f12ffcf973ecbc25d43abb0dd7197e61dd278b9799525b0dab02350460` |
| `cinematic-director/references/d15-visual-consistency.md` | `8d27f688efb3b724489c308717c80d557c9303edda32813b57ff5f62263af07d` |
| `cinematic-director/references/decision-engine.md` | `8b8b46e49fbf6e89693831a146939b538b11d05aa0687ca7dc1f0427144fca85` |
| `cinematic-director/references/editing-director.md` | `896aa0359c61cd128fef232621f250b078701fb6b745a097410b7dd2006f1c58` |
| `cinematic-director/references/editing-sound.md` | `0d3b8fe94d0c96dc5648bcc62ced0f3781b2efb83f4303d356981c22dcb629b2` |
| `cinematic-director/references/h3-adapter.md` | `a609a50a6f4f44f6f902235fbd97d41b5ff8131af757578517b2c50a66f49f5c` |
| `cinematic-director/references/lens-composition.md` | `b9e2f11b4c570dbdc534974fd7863c51d5a6849d136fda5e9f7222053eb1dd16` |
| `cinematic-director/references/lighting-color.md` | `e904b61c6f46f4e05a8e3965bc2635a72f5173003ef4eecbf7c6d2cfe6058f26` |
| `cinematic-director/references/performance-director.md` | `12e70053fef1670e9d3643ecfdbf2a8f94a4e2dab4d02cc5ad1a36d3ac125c72` |
| `cinematic-director/references/qc-repair.md` | `577e546012fc3027a696bb71e13716c1d6aad51d63ebc69be10b8bedde07393d` |
| `cinematic-director/references/shot-language.md` | `ad7fc52a9ccf9109c9fa44b8b1ae15f806d17234fab7a3892eb4f023c8a076fc` |
| `cinematic-director/references/source-integration.md` | `a219dc1e421901bd13ad92c3dd4f91ec632eaeaa70fa701324ca469adbfe092e` |
| `cinematic-director/templates/D08-universal-shot-card.md` | `100f500c85dfb1f7be00df1bb61e25e8b03f5c14614b126fa64507069dc0556e` |
| `cinematic-director/templates/EPxx-D01-director-book-v1.0.md` | `27e542f7f8b881b75210264403e324840124b9a012e9ed6b5a5fe079a04daaa9` |
| `cinematic-director/templates/EPxx-D02-emotional-beats-v1.0.md` | `55d9a7cd8341e91743b14ed08a615b4dd6b04aecd5ef0106798f3da6c46a04c2` |
| `cinematic-director/templates/EPxx-D03-visual-strategy-v1.0.md` | `6d02b89c64a8150138bfb4485a5986c62627804e13de5efa240c568d2869df05` |
| `cinematic-director/templates/EPxx-D04-blocking-v1.0.md` | `7841b70d83ac3697e6bcb3d1b6570389d1fbbdc10c48ace26c8c351802625337` |
| `cinematic-director/templates/EPxx-D05-shot-plan-v1.0.md` | `8d6c9fa36a5b697a7407d792a3e5b28102d56ccc21951742eb3c8d360c2fac39` |
| `cinematic-director/templates/EPxx-D06-movement-register-v1.0.md` | `00f3708062a378d22683ea2ebb4abd3d8847f0a1452f85c32732efc11313406e` |
| `cinematic-director/templates/EPxx-D07-keyframe-pack-v1.0.md` | `1620b08ef635be5029c79d3cd75d7f3c35f01728a99db69571fa2a8093727c2c` |
| `cinematic-director/templates/EPxx-D08-H3-prompt-pack-v1.0.md` | `76f3aea1116b1b9cfd3839108c7c6ad3a8bb58e84d6d29160c3a2bd0399f5622` |
| `cinematic-director/templates/EPxx-D09-shot-QC-v1.0.md` | `2fb82bf36f1e5fefd9594f780c5d712848fafb5c737f020969b2d77dd83a367b` |
| `cinematic-director/templates/EPxx-D10-episode-director-review-v1.0.md` | `8475654e11f987493b9ef211ec87887a7e050dff35bbf64e6e5145aaf0627db8` |
| `cinematic-director/templates/EPxx-D11-emotion-camera-v1.1.md` | `d8e51a587ee7d11b7b3fbf917b2068bd9e8cc51ef03ed4f60e886d83aea5ccd3` |
| `cinematic-director/templates/EPxx-D12-character-camera-blocking-v1.1.md` | `2a229bee47c2b7edd7df1c037fd9cf0ecb77e4e34b78433929bf6370ccf32e21` |
| `cinematic-director/templates/EPxx-D13-sequence-visual-design-v1.1.md` | `244bd6fa5de72f80a19d7fd2d2b7e14614c64a617d04a9e866dc8869e310f0bb` |
| `cinematic-director/templates/EPxx-D14-camera-movement-QC-v1.1.md` | `f8dfdfcbf42aadf3a764ede3ea4bf447b9d020046e48560419b51c0b1d1f95ab` |
| `cinematic-director/templates/EPxx-D15-visual-consistency-report-v1.1.md` | `f01a7134df37834d4336822bde6047feedbbf06d25cfde18e578a4536bb4025c` |
| `cinematic-director/templates/README-D01-D10.md` | `ea16d76299d89ddd00069f278c40336c59527ced9fad66a38a9a360efc7b2f2e` |
| `cinematic-director/templates/blocking-sheet.md` | `e507a37e262646302b9461766cd68dabd037c9ee7dc26bac1a7e06a7c306c955` |
| `cinematic-director/templates/cinematic-qc.md` | `f01a12074e10b3f8ca84434d5fdaec6c25b7beb3af49bfb2815cedf9bae08b12` |
| `cinematic-director/templates/director-book.md` | `65a922364d730afc0bf63f24a6c2f8c1ff046e76fcb94d45fbe62cf03a758125` |
| `cinematic-director/templates/director-shot-card.md` | `60a0171b6564d12236ffaeb357be999ce7d557e4f9f008effd6a893be05933b4` |
| `cinematic-director/templates/h3-shot-prompt.md` | `5db51a9adaafae3593e7bbb2a66538ba37d1f285420b27f4f69129c28efc2121` |
| `cinematic-director/templates/keyframe-brief.md` | `e578cd48701aef5e5c33884500460c2d3cb05b0c618097653045ad76bfc35c0e` |
| `cinematic-director/templates/movement-exception-register.csv` | `01f49b7d802afb6e174b607bca2e193d8108ec7612bc66fbfed95839ab211750` |
| `cinematic-director/templates/shot-plan.csv` | `78e98756e360ff03de8cc50358b31fc63be1e886ac7fc5582c4776e29d64b4f6` |
| `cinematic-director/versions/cinematic-director-v1.0.0-20270101.tar.gz` | `7d3156f3ea9d84dc724eeaa42bc03b3f7cbd961d07f24b89ae8cf1669dc276fa` |

## 语义未变证明

方法（脚本 `batch0_edits.py verify`，原始结果 `batch0_verify.json`，逐行diff `BATCH0_DIFF.md`）：

1. **登记式精确替换**：18处改动全部以「改前片段→改后片段」登记在脚本中，执行时断言每处改前片段在文件中恰好命中1次；无登记外编辑。
2. **逐行diff对账**：4个被改文件改前/改后行数不变；diff行集合与登记改动行一一对应（剧组SKILL 9行、skill.yaml 1行、导演SKILL 7行、导演CHANGELOG 1行），无额外差异行。
3. **逆替换逐字节还原**：对副本逐处把改后片段换回改前片段，4个文件均与正式版**逐字节一致**——即副本与正式版的全部差异恰好就是登记的18处横幅/版本/元数据片段，规则条文零改动。
4. **未改文件全量比对**：其余 56 个副本文件SHA256与正式版逐一相同。
5. **正式版未动**：执行前后正式版63个文件SHA快照diff为空。
6. **残留扫描**：副本中已无「V1.0.0-RC / 未批准·不覆盖正式版 / ；不冻结」现行表述；「未冻结待…」「PROPOSED」仅出现在发布时状态注记引用的原标注及V1.0.1清理版自身横幅中。

结果：**全部通过**。所有改动行均属横幅/版本状态/元数据类别，生产规则语义未变。

## 回滚说明

- **当前回滚**：正式版未被修改，弃用/删除本副本目录即完成回滚，在用版不受任何影响。
- **将来若批准替换**（须甲方另行批准，本报告不构成批准）：① 先对正式版两目录做带日期备份并登记SHA；② 将副本两目录整体替换正式版（剧组备份文件SKILL-backup-*不在副本内，替换时保留正式版原备份，勿误删）；③ 替换后复跑 `batch0_edits.py verify` 改指向新正式版核对SHA与diff，并做一次Skill加载冒烟检查；④ 登记新版本状态（届时才可讨论是否去掉PROPOSED/非量产声明，NOT_INTEGRATED是否变更另行拍板）；⑤ 若替换后发现问题，用①的备份整体还原并核对SHA。

## 附件

- `BATCH0_DIFF.md` — 4个被改文件的逐行 unified diff
- `batch0_edits.py` — 18处改动登记表 + apply/verify 脚本（verify可复跑）
- `batch0_verify.json` — 机器可读验证结果（逐项差异、SHA、未改清单）
