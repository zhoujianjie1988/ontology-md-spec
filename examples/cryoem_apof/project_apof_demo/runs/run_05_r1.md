---
meta:
  id: "run:apof_demo/run_05_r1"
  name: "初始单颗粒提取运行 r1"
  description: "直接消费静态数据快照 snap_v1_60eer 完成前处理与粒子提取，产出 52,000 个原始单颗粒堆栈。"
  owner: "user:researcher_a"
  created_at: "2026-12-20T15:30:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_05"
  based_on: ["data:cryoem.apof_demo_60eer#snap_v1_60eer"]
  retry_of: null
  outcome: "adopted"
spec:
  params: { box_size_px: 256, rescale_px: 128 }
  metrics:
    extracted_particles: { value: 52000, unit: "particles", direction: "higher_is_better", description: "初始提取颗粒总数" }
  cost: { gpu_hours: 0.3, duration_min: 18 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_05_r1/particles.star"
  contract: "cryoem.particle_stack@v1"
  hash_mode: "sha256"
  hash: "sha256:example_105a9f01"
  tier: "hot"
---

## 观察摘要
起点通过 `Interface: Artifact` 直接连向静态快照 `data:cryoem.apof_demo_60eer#snap_v1_60eer`，提取颗粒分布均匀。
