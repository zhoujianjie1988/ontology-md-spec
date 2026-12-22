---
meta:
  id: "proj:<project_id>"
  name: "<项目名称>"
  description: "<1-3 句概括项目背景、研究对象与核心交付目标>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L1-V"
  state: "active"
features:
  domain: "<domain>"
  description: "<研究对象核心前提、先验边界与目标指标>"
  keywords:
    target_goal: { value: "<goal_keyword>", description: "<目标说明>" }
spec:
  pi: "user:<pi_id>"
  lead: "user:<lead_id>"
  dmp:
    retention_policy: "采纳主干产物长期留存；淘汰分支物理大文件按需清理，MD 与本体节点永久保留"
    deliverables: ["<核心交付物 1>", "<全过程双层本体血缘与复盘报告>"]
---

## 新人快速接手 3 步引导
1. 先看本体外层 `ExplorationNode` 拓扑图，区分当前生效主干节点与已撤销节点；
2. 展开各节点 `active_run` 与对应 `choice_*.md`，掌握关键参数选型与分叉合并原因；
3. 按只读 `Rubric` 与关联排错知识接续后续探索。
