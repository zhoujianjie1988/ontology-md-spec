---
meta:
  id: "run:apof_demo/run_08_r1"
  name: "双分支粒子去重合并与联合验证"
  description: "合并分支 A（高锐度）与分支 B（稀缺侧视角）颗粒并去重，获得 46,800 个高质量颗粒（取向完整度 0.94）。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T17:30:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", approved_by: "user:pi_demo" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_08"
  based_on: ["run:apof_demo/run_07a_r1", "run:apof_demo/run_07b_r1"]
  retry_of: null
  outcome: "adopted"
spec:
  params: { dedup_radius_px: 8 }
  metrics:
    merged_particles: { value: 46800, unit: "particles", direction: "higher_is_better", description: "去重合并后颗粒数" }
    orientation_completeness: { value: 0.94, unit: "ratio", direction: "higher_is_better", description: "取向覆盖完整度" }
  cost: { gpu_hours: 0.15, duration_min: 9 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_08_r1/merged_particles.star"
  contract: "cryoem.particle_stack@v1"
  hash_mode: "sha256"
  hash: "sha256:example_801e9920"
  tier: "hot"
---

## 客观观察与回流
多父合并同时兼顾分辨率与各向同性，已由 PI 审批晋升回静态库快照 `data:cryoem.apof_clean#snap_v2`。
