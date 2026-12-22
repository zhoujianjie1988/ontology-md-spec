---
meta:
  id: "node:apof_demo/node_06_del"
  name: "2D 前额外低通滤波试验（已撤销）"
  description: "尝试在 2D 分类前额外做强低通滤波，验证后确认损失高分辨细节，已软删撤销。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T09:30:00+08:00"
  access: "L1-V"
  state: "removed"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"
  node_state: "removed"
  flows_from: ["node:apof_demo/node_05"]
  replaces: null
  splits_from: null
  active_run: null
---

## 撤销原因
额外强低通滤波反而削弱二级结构信号，按软演化原则将 `node_state` 置为 `removed`，保留节点记录防后人重复踩坑。
