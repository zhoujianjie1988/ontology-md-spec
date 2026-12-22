---
meta:
  id: "data:<domain>.<dataset_id>"
  name: "<数据集名称>"
  description: "<1-3 句描述数据来源、采集条件与典型用途>"
  owner: "team:<team_id>"
  source_type: "instrument"         # instrument | compute | external | curated
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L1-V"
  citation: "<标准数据引用格式（选填）>"
  state: "active"
  derived_from: []                  # 由某探索运行产出时填 ["run:<proj>/<rid>"] -> 本体 generated_by 边
features:
  domain: "<domain>"
  contract: "<domain>.<data_contract>@v1"
  description: "<该数据集的领域特征背景>"
  numeric:                          # 量化领域按需填写；非数值领域直接省略
    sample_metric: { value: 1.0, unit: "<unit>", description: "<指标物理意义>" }
  keywords:
    modality: { value: "<category>", description: "<分类说明>" }
snapshots:                          # 1->N 展开为独立 DatasetSnapshot 节点（实现 Artifact 接口）
  - id: "snap_v1"
    created_at: "2026-12-22T09:00:00+08:00"
    description: "<本快照具体包含内容>"
    storage_or_protocol: "object_storage"   # object_storage | ssh_disk | local_fs | physical_sample
    uri: "s3://example-bucket/<domain>/<dataset_id>/snap_v1/"
    format: "<file_format>"
    size_bytes: 0
    hash_mode: "sha256"             # sha256 | perceptual_manifest
    hash: "sha256:<placeholder>"
    tier: "hot"                     # hot | cold | purged
---

## 采集与使用说明
在此补充采集背景、质量观察或实体样品保存条件。
