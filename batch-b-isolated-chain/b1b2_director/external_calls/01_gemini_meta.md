# 外部调用01 · Gemini审片岗
- 模型：gemini-3.5-flash-lite（免费层，CONNECTOR.md默认；调用前已 models 只读探活成功）
- 通道：python3 ~/workspace/custom-connectors/custom.gemini/bin/gemini.py generate --max-tokens 2048
- 结果：exit=0，耗时约4s，finishReason=STOP
- usage：prompt 840 / candidates 988 / total 1828 tokens，serviceTier=standard
- 提示词：01_gemini_prompt.txt；原始返回：01_gemini_response.json；stderr：01_gemini_stderr.txt（空）
- 证据级别：MODEL_EXECUTED（审片岗 independent_reviewer/visual_qc，与导演产出者不同）
