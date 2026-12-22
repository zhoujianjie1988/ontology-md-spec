---
meta:
  id: "kb:cryoem.mask180_crosstalk@v1"
  name: "2D 类平均图边缘重影与相邻颗粒串扰排查指南"
  description: "针对高密度冰层下 2D 类平均图边缘重影的根因定位与掩模收缩恢复方案（经脱敏由示范项目反哺沉淀）。"
  owner: "team:demo_structbio"
  created_at: "2026-12-22T10:05:00+08:00"
  access: "L2-P"
  sanitized: true
  state: "active"
  trace: { approved_by: "user:pi_demo" }
  derived_from: ["run:apof_demo/run_06_r1", "run:apof_demo/run_06_r2", "trace:apof_demo/trace_01"]
spec:
  kb_type: "diagnostic"
  domain: "cryoem"
  applies_to: ["tool:relion.class2d@v5.0.1"]
  symptoms:
    - "2D 类平均图主颗粒外围出现环状模糊或第二颗影子"
    - "最佳分辨率停留在 7–9 A 难以收敛"
  root_causes:
    - { cause: "mask_diameter_A 设置过大，把相邻颗粒包入圆形掩模", verify_method: "对比粒子间距与 mask 直径" }
  recovery_actions:
    - "按 20 A 步长收缩 mask_diameter_A（如 200 -> 180 A）新建运行对比，同时警惕过小（150 A）切边失真"
  confidence: "high"
---

## 正反例复盘摘要
在示范项目中，`mask=200 A` 存在串扰（`run_06_r1` 淘汰），缩至 `180 A` 恢复清晰二级结构（`run_06_r2` 采纳），继续缩至 `150 A` 则切边颗粒数不足（`run_06_r3` 淘汰）。本知识经 6 项脱敏清单核验并由 PI 审批发布至 `L2-P` 跨组共享视图。
