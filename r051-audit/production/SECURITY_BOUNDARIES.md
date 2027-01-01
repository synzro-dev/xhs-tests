# SECURITY_BOUNDARIES (R05.1-1.1.0, 2027-01-01)
| 入口 | 强制验签 | 原子nonce | 验证生成器 | 状态 | 证据 |
|---|---|---|---|---|---|
| 本地执行器 gate_executor.py | 是 | 是(SQLite) | 是(白名单+argv) | 已实测 T62-T85 | test-logs |
| 本地生成器 generator_stub.py | 是(独立验签) | 是 | 是(自SHA) | 已实测 | test-logs |
| API本地集成 api_gate_server.py (/workstation,/cloud,/batch,/queue) | 是(服务端) | 是 | 是 | 本地集成已实测 T86-T93 | test-logs |
| 真实工作站 H3 API | 否(未部署验签模块) | 否 | 否 | **UNPROTECTED 未验证** | 无真实环境证据 |
| 真实云端生成 API | 否(第三方未接入) | 否 | 否 | **UNPROTECTED 未验证** | 无真实环境证据 |
| 批量/队列真实入口 | 否 | 否 | 否 | **UNPROTECTED**，生产范围须关闭或接入后才放行 | — |
结论：本地链真实阻断；真实工作站/云端入口未服务端验签前，不得宣称全入口保护，EP06不得经未保护入口生成。
