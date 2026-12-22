---
meta:
  id: "run:apof_demo/run_06_r1"
  name: "2D 颗粒清洗第 1 次试跑 (mask=200 · 淘汰)"
  description: "采用默认 mask=200 A 首跑 2D 分类，类平均图边缘出现邻近颗粒重影，分辨率仅 7.4 A。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T09:20:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", session: "sess_01", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_06"
  based_on: ["run:apof_demo/run_05_r1"]
  retry_of: null
  outcome: "rejected"
  experience:
    motivation: "先按工具默认 200 A 掩模建立基线"
    reason: "掩模过大包入邻近颗粒导致边缘串扰，未通过 G3 标尺 <= 6.0 A 要求"
spec:
  tool_ref: "tool:relion.class2d@v5.0.1"
  flow_ref: "flow:cryoem.extract_to_2d@v1"
  params: { mask_diameter_A: 200, nr_classes: 50, use_vdam: true, nr_mpi: 1 }
  metrics:
    best_res_A: { value: 7.4, unit: "A", direction: "lower_is_better", description: "最佳类平均分辨率" }
    selected_particles: { value: 43000, unit: "particles", direction: "higher_is_better", description: "候选颗粒数" }
  cost: { gpu_hours: 0.4, duration_min: 25 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_06_r1/run_it025_data.star"
  contract: "cryoem.class2d_result@v1"
  hash_mode: "sha256"
  hash: "sha256:example_601c8811"
  tier: "purged"
---

## 客观观察
200 A 掩模下边缘出现第二颗颗粒虚影，未达标。后续大物理文件已释放（`tier: purged`），但本 MD 与本体节点永久保留作为排错知识反例。
