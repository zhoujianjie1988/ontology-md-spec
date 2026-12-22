---
meta:
  id: "data:cryoem.apof_clean"
  name: "Apoferritin 清洗合并后高质量颗粒集"
  description: "由示范项目双分支合并运行 run_08_r1 晋升回流至静态库的干净单颗粒堆栈，可供后续 3D 精修新项目直接消费。"
  owner: "team:demo_structbio"
  source_type: "compute"
  created_at: "2026-12-22T10:00:00+08:00"
  access: "L2-V"
  sanitized: true
  state: "active"
  derived_from: ["run:apof_demo/run_08_r1"]
features:
  domain: "cryoem"
  contract: "cryoem.particle_stack@v1"
  description: "兼顾分支 A 高锐度主视角与分支 B 侧视角补全的清洗后颗粒集。"
  numeric:
    particle_count: { value: 46800, unit: "particles", description: "合并去重后的有效颗粒总数" }
    orientation_completeness: { value: 0.94, unit: "ratio", description: "取向覆盖完整度" }
  keywords:
    stage: { value: "cleaned_2d_merged", description: "已完成 2D 清洗与双分支去重合并" }
snapshots:
  - id: "snap_v2"
    created_at: "2026-12-22T10:00:00+08:00"
    description: "清洗合并去重后的 46,800 颗粒 STAR 与堆栈"
    storage_or_protocol: "object_storage"
    uri: "s3://example-bucket/cryoem/apof_clean/snap_v2/"
    format: "MRCS + STAR"
    size_bytes: 1845493760
    hash_mode: "sha256"
    hash: "sha256:example_9b31f0a2"
    tier: "hot"
---

## 回流溯源说明
通过 `meta.derived_from` 在本体中自动建立 `generated_by -> run:apof_demo/run_08_r1` 回流边，供下一个新项目直接 `based_on` 本快照 `data:cryoem.apof_clean#snap_v2`。
