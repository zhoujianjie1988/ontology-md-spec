---
meta:
  id: "data:cryoem.apof_demo_60eer"
  name: "Apoferritin 60 EER 示范电影集"
  description: "300 kV Falcon4 实采风格的 60 张单颗粒 EER 示范电影与增益参考，用于 SPA 双层本体闭环验证。"
  owner: "team:demo_structbio"
  source_type: "instrument"
  created_at: "2026-12-20T09:30:00+08:00"
  access: "L2-V"
  sanitized: true
  citation: "Open CryoEM Benchmark Dataset Example (2026). Apoferritin 60 EER Demo v1."
  state: "active"
  derived_from: []
features:
  domain: "cryoem"
  contract: "cryoem.movie_set@v1"
  description: "薄冰均匀、高对称性球状蛋白基准集。"
  numeric:
    pixel_size_A: { value: 0.4403, unit: "A/px", description: "超分辨原始像素尺寸" }
    voltage_kv: { value: 300, unit: "kV", description: "电镜加速电压" }
    total_dose: { value: 40.0, unit: "e-/A^2", description: "单张电影累计电子剂量" }
  keywords:
    camera: { value: "Falcon4_EER", description: "电子事件流格式" }
    sample_class: { value: "soluble_protein", description: "可溶球状蛋白" }
snapshots:
  - id: "snap_v1_60eer"
    created_at: "2026-12-20T09:30:00+08:00"
    description: "60 张 EER 电影 + Gain + 参数表"
    storage_or_protocol: "object_storage"
    uri: "s3://example-bucket/cryoem/apof_demo_60eer/snap_v1/"
    format: "EER + Gain + STAR"
    size_bytes: 8160437862
    hash_mode: "perceptual_manifest"
    hash: "sha256:example_c49e1de00ab5"
    tier: "hot"
---

## 采集说明
示范公开数据集条目，本体展开为 `Dataset` + `DatasetSnapshot (data:cryoem.apof_demo_60eer#snap_v1_60eer)`。
