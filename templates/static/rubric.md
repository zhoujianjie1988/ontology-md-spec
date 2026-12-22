---
meta:
  id: "rubric:<domain>.<rubric_id>@v1"
  name: "<只读评判标准名称>"
  description: "<用于对比多轮运行并拍板选型的只读评判标准，探索期内严禁执行方修改>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L2-V"
  state: "active"
spec:
  readonly: true                    # 【硬约束】必须为 true，探索期锁死只读
  target_capability: "<domain>.<capability>"
  auto_checks:
    - { metric: "<metric_key>", op: "<=", threshold: 5.0, direction: "lower_is_better", level: "required", description: "<硬指标合格线说明>" }
  human_review_items:
    - "<人工必看诊断图或关键质检要点>"
  llm_audit_prompts:
    - "<大模型辅助初审须核查的异常风险项>"
---

## 判读指引
多个候选运行同时满足硬指标时的优先权衡原则。
