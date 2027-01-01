# H3 Adapter 完整工作流及实际调用示例
当前生产默认：本地工作站 MiniMax H3。PROFILE默认选择H3 Adapter。
## 工作流
1 通用镜头卡（CORE）：叙事功能/景别机位/调度/动作过程/表情视线/反应可读方案/首尾帧/资产ID引用/台词原文。
2 Adapter编译（D08通用接口）：镜头卡→H3六段式 subject_definitions→summary→retention_analysis→detailed_description→overall_soundscape→non_diegetic_music；台词逐字进标记+VOICE_LOCK；镜头模式LOCK/MOVE/COMPOUND登记一致；参考图槽位按资产分级。
3 机检（gate_executor唯一入口）：六段顺序、词数、台词原文、模式不矛盾、资产ID、SHA绑定。
4 先验→批量（批准后）：特殊运镜单镜先验，证据QC逐镜判定。
## 调用示例（EP06 S03，编译测试见07）
输入通用卡：功能=贿赂失败喜剧反差；LOCK中景；巴蒂递篮守卫单手推回母鸡离篮落地抱头退左阿智冷补刀；反应同框可读；台词三句原文。输出：完整H3 Prompt Pack（六段式），校验结果见07。示例只编译不生成。
