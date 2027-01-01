# H3 Adapter完整示例与测试报告
示例与证据在compile-evidence/：01通用镜头卡输入（EP06 S03）→02完整H3六段式输出→verify_compile.py可复现脚本→03校验结果。
校验：六段顺序PASS；detailed 384词（方法：英文词token计数，区间350-500）；台词三句逐字PASS；VOICE_LOCK PASS；music N/A PASS；LOCK句PASS。
未通过：资产ID引用FAIL、守卫独立主体FAIL、单手推篮物理FAIL——旧提示词须按新规返工。
三者区分：结构编译通过（六段/词数/台词）≠生成前门禁通过（资产/物理未过）≠实际成片通过（未生成，未验证）。互不替代。
复现：python3 compile-evidence/verify_compile.py
