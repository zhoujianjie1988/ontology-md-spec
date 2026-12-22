---
meta:
  id: "rubric:cryoem.g3_class2d@v1"
  name: "G3 门控：2D 颗粒清洗合格评判标准"
  description: "用于对比多轮 2D 分类运行并拍板选型的只读评判标尺，探索期内严禁执行方修改阈值。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T10:20:00+08:00"
  access: "L2-V"
  sanitized: true
  state: "active"
spec:
  readonly: true
  target_capability: "cryoem.class2d"
  auto_checks:
    - { metric: "best_res_A", op: "<=", threshold: 6.0, direction: "lower_is_better", level: "required", description: "最佳类分辨率须 <= 6.0 A" }
    - { metric: "selected_particles", op: ">=", threshold: 30000, direction: "higher_is_better", level: "required", description: "有效保留颗粒数须 >= 30000" }
  human_review_items:
    - "检查类平均图是否呈现清晰二级结构且无明显相邻颗粒重影"
    - "检查颗粒取向覆盖面是否均衡"
  llm_audit_prompts:
    - "核查 mask_diameter_A 是否过小切边或过大串扰"
---

## 判读指引
若多个运行同时通过硬指标，优先选择二级结构锐利且无边缘串扰的运行。
