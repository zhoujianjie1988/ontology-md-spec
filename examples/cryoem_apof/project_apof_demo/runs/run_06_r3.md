---
meta:
  id: "run:apof_demo/run_06_r3"
  name: "2D 颗粒清洗第 3 次试跑 (mask=150 · 最新但淘汰)"
  description: "继续收缩掩模至 150 A 探测下界，发生切边失真且有效颗粒骤降至 22,500，未达 G3 门槛。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T13:10:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", session: "sess_01", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_06"
  based_on: ["run:apof_demo/run_05_r1"]
  retry_of: "run:apof_demo/run_06_r2"
  outcome: "rejected"
  experience:
    motivation: "验证能否进一步收紧掩模提高信噪比"
    reason: "150 A 过紧切掉颗粒外缘，颗粒数低于 30,000 硬门槛"
spec:
  tool_ref: "tool:relion.class2d@v5.0.1"
  flow_ref: "flow:cryoem.extract_to_2d@v1"
  params: { mask_diameter_A: 150, nr_classes: 50, use_vdam: true, nr_mpi: 1 }
  metrics:
    best_res_A: { value: 5.9, unit: "A", direction: "lower_is_better", description: "最佳类平均分辨率" }
    selected_particles: { value: 22500, unit: "particles", direction: "higher_is_better", description: "有效保留颗粒数" }
  cost: { gpu_hours: 0.35, duration_min: 21 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_06_r3/run_it025_data.star"
  contract: "cryoem.class2d_result@v1"
  hash_mode: "sha256"
  hash: "sha256:example_603f009a"
  tier: "purged"
---

## 客观观察
虽为时间上最新运行，但因切边失真且颗粒数不达标而被 `choice_03` 淘汰；物理大文件已清理（`tier: purged`），MD 永久保留。
