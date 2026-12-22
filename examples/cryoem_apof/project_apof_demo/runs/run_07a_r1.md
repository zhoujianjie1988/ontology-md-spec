---
meta:
  id: "run:apof_demo/run_07a_r1"
  name: "分支 A：严苛筛选高锐度类别"
  description: "精确基于旧版 run_06_r2，仅挑选前 10 个最锐利 2D 主类（35,400 颗粒）。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T15:30:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_07a"
  based_on: ["run:apof_demo/run_06_r2"]
  retry_of: null
  outcome: "adopted"
spec:
  params: { selection_mode: "strict_top10" }
  metrics:
    selected_particles: { value: 35400, unit: "particles", direction: "higher_is_better", description: "严苛分支颗粒数" }
  cost: { gpu_hours: 0.1, duration_min: 6 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_07a_r1/strict_particles.star"
  contract: "cryoem.particle_stack@v1"
  hash_mode: "sha256"
  hash: "sha256:example_70a11230"
  tier: "hot"
---

## 观察摘要
严苛筛选保留高锐度主视角，但部分稀缺侧视角被过滤。
