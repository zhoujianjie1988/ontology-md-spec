---
meta:
  id: "run:apof_demo/run_07b_r1"
  name: "分支 B：宽松补全稀缺视角类别"
  description: "精确基于旧版 run_06_r2，补回包含稀缺侧视角的 6 个中高质量类别（16,800 颗粒）。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T15:40:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_07b"
  based_on: ["run:apof_demo/run_06_r2"]
  retry_of: null
  outcome: "adopted"
spec:
  params: { selection_mode: "rare_view_supplement" }
  metrics:
    selected_particles: { value: 16800, unit: "particles", direction: "higher_is_better", description: "补全分支颗粒数" }
  cost: { gpu_hours: 0.1, duration_min: 6 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_07b_r1/rare_view_particles.star"
  contract: "cryoem.particle_stack@v1"
  hash_mode: "sha256"
  hash: "sha256:example_70b44510"
  tier: "hot"
---

## 观察摘要
成功找回侧视角颗粒，拟在下游与分支 A 合并去重。
