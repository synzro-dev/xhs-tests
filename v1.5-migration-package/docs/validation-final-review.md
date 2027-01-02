# V1.5 最终独立复核记录（GPT 审查后证据收尾，2027-01-02）

基线 commit：a9507d6a8c5a3cfbdb24ab660275fad91472d4fa（分支 v1.5-release）。
本轮只做证据收尾：未修改两正式 Skill 专业正文、未加规则、未改 V1.5 版本、未启动短剧制作。
旧验证报告 validation-writer/director/patch-independent 保留为历史记录，本文件为新增最终复核。

## 1 最终文件重新核对（本地实测 SHA256）
命令：sha256sum（custom-skills 下四文件）
| 文件 | 实测 | 交付报告期望 | 结果 |
|---|---|---|---|
| cinematic-director/SKILL.md | 3312edb8e1c256425bc8cf84d18583d5523815c0eae2f98c33df5df28abd5f47 | 同左 | 一致 |
| xiaoye-juzu-skill/SKILL.md | 55df2ce66d383d7148f045ef980fb697851c63848d4db4555c1e48074463d692 | 同左 | 一致 |
| xiaoye-juzu-skill/references/writer-method-v15.md | 537c1b3b5f8f84e9a2acb02fa4f0ade2a48f334ea41fb8de985970f9a919e523 | 同左 | 一致 |
| xiaoye-juzu-skill/skill.yaml | 6542cd51862447706ee2f34401f31af92a76e3ed21184d0a8b26e2936e312e17 | 同左 | 一致 |

## 2 两处过期描述修正（已核最终文件）
- 导演 README 第2行现为：「实验五件（01-04/06；05 不存在，编号跳号保留不补造，详见 SKILL.md 三分清单）…未集成清单见 SKILL.md 本体「V1.5 三分清单」。」已指向 SKILL.md 三分清单，不再是「05见下注」。
- 剧组 MANIFEST-V15 首行现为：「本文件为 V1.5 现行文件清单（剧组目录无旧 MANIFEST.md，本文件为唯一清单）。」已明确无旧 MANIFEST.md，旧模板句已消除。
- validation-patch-independent.md 已加更正注（原文保留为历史）。

## 3 V1.0 tar.gz 本地 sha256sum 实跑
命令：
```
sha256sum ~/workspace/custom-skills/cinematic-director/versions/cinematic-director-v1.0.0-20270101.tar.gz
```
输出：
```
7d3156f3ea9d84dc724eeaa42bc03b3f7cbd961d07f24b89ae8cf1669dc276fa  /home/hatch/workspace/custom-skills/cinematic-director/versions/cinematic-director-v1.0.0-20270101.tar.gz
```
期望值（交付报告 §6.5）：7d3156f3ea9d84dc724eeaa42bc03b3f7cbd961d07f24b89ae8cf1669dc276fa — 一致。

## 4 V1.0 回滚副本 SHA 复核
- MANIFEST_SHA256.txt 实测 SHA256：35e23775c4fcaddebecaf1804218e6cee3337169e41497b855e638b4105684d8（与交付报告一致）
- 清单内记录：cinematic-director/SKILL.md 03e828db…d53d2d；xiaoye-juzu-skill/SKILL.md 3d33059e…55ae
- 备份实文件 sha256sum：导演 03e828dbd1626b72ad02dee0d80b75e0fe05da2242bccf0e89ad327034d53d2d；剧组 3d33059e8bc721fbce16252e66ed3592f142e5a1c7ac10130f18d56f4d4755ae — 与清单及 V1.0 期望一致。
- 回滚结论维持：副本演练通过，未在正式路径实际回滚。

## 5 V1.5 当前加载路径
- 导演：~/workspace/custom-skills/cinematic-director/（SKILL.md SHA 3312edb8…）
- 编剧/剧组：~/workspace/custom-skills/xiaoye-juzu-skill/（SKILL.md SHA 55df2ce6…）
即默认调用路径，版本标识 V1.5，无新旧混用。

## 结论
六项收尾完成，证据链闭合。未验证项不变：成片实现可靠性（第二阶段，未启动）。
