---
meta:
  id: "run:apof_demo/run_06_r2"
  name: "2D 颗粒清洗第 2 次试跑 (mask=180 · 采纳旧版)"
  description: "基于 run_06_r1 收缩掩模直径至 180 A，消除相邻颗粒串扰，获得 14 个清晰主类（4.8 A）。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T10:15:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", session: "sess_01", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_06"
  based_on: ["run:apof_demo/run_05_r1"]
  retry_of: "run:apof_demo/run_06_r1"
  outcome: "adopted"
  experience:
    motivation: "消除 r1 在 200 A 下的边缘重影"
    reason: "180 A 刚好包裹完整颗粒且剔除邻近干扰，通过 G3 全部硬指标与人工判读"
spec:
  tool_ref: "tool:relion.class2d@v5.0.1"
  flow_ref: "flow:cryoem.extract_to_2d@v1"
  params: { mask_diameter_A: 180, nr_classes: 50, use_vdam: true, nr_mpi: 1 }
  metrics:
    best_res_A: { value: 4.8, unit: "A", direction: "lower_is_better", description: "最佳类平均分辨率" }
    selected_particles: { value: 41200, unit: "particles", direction: "higher_is_better", description: "有效保留颗粒数" }
  cost: { gpu_hours: 0.4, duration_min: 24 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_06_r2/run_it025_data.star"
  contract: "cryoem.class2d_result@v1"
  hash_mode: "sha256"
  hash: "sha256:example_7a91b2e4"
  tier: "hot"
---

## 客观观察
14 个主要类别二级结构锐利、无邻近重影，经 `choice_03` 跳过更新的 `r3` 选定为 `node_06` 的 `active_run`。
