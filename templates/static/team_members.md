---
meta:
  id: "team:<team_id>"
  name: "<课题组或团队名称>"
  description: "<团队核心业务范围与协作定位>"
  access: "L1-V"
  state: "active"
spec:
  default_access: "L1-P"
  shared_storage_policy: "<原始大文件与对象存储 MD 管理约定>"
  members:
    - { id: "user:<pi_id>", name: "<PI 角色>", role: "pi", approve_scopes: ["all"], description: "拥有跨组脱敏发布与算力预算终审权" }
    - { id: "user:<member_id>", name: "<成员角色>", role: "member", approve_scopes: ["project_run", "file_purge"], description: "负责日常分析探索与试错记录" }
---

## 团队协作约定
1. 未公开项目保持 `L1-*` 权限，跨组发布前须过 6 项脱敏清单并经 PI 审批；
2. 成员阶段性交接前须确认 `Decision` 拍板记录与关键节点 `active_run` 已同步。
