---
meta:
  id: "node:apof_demo/node_08"
  name: "双分支粒子去重合并"
  description: "在未知探索汇合点合并分支 A 与分支 B 产物并去重，兼顾主视角锐度与稀缺视角完整度。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T17:00:00+08:00"
  access: "L1-V"
  state: "active"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"
  node_state: "active"
  flows_from: ["node:apof_demo/node_07a", "node:apof_demo/node_07b"]
  replaces: null
  splits_from: null
  active_run: "run:apof_demo/run_08_r1"
---

## 合并目标
将分支 A 与分支 B 的优势合流，形成最终晋升回静态库的高质量颗粒快照。
