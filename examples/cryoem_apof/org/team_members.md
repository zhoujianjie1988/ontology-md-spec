---
meta:
  id: "team:demo_structbio"
  name: "结构生物学示范课题组"
  description: "负责大分子复合物冷冻电镜解析与分析方法学开发的课题组档案与成员权限表。"
  access: "L2-V"
  sanitized: true
  state: "active"
spec:
  default_access: "L1-P"
  shared_storage_policy: "原始大文件留存对象存储或专用数据盘，MD 协议文件存对象存储多版本桶"
  members:
    - { id: "user:pi_demo", name: "课题组 PI", role: "pi", approve_scopes: ["all"], description: "拥有跨组脱敏发布与算力预算终审权" }
    - { id: "user:researcher_a", name: "研究员 A", role: "member", approve_scopes: ["project_run", "file_purge"], description: "负责单颗粒前处理与 2D 清洗探索" }
---

## 课题组协作约定
1. 未发表项目默认 `L1-V` 项目内协作，跨组共享须经 6 项脱敏清单核验与 PI 审批；
2. 探索中保留淘汰运行与软删节点记录，清理大文件仅变更 `ref.tier: purged`。
