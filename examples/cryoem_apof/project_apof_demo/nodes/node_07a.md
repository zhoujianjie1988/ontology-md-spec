---
meta:
  id: "node:apof_demo/node_07a"
  name: "分支 A：严苛高锐度筛选"
  description: "基于 node_06 主选结果 r2，仅保留分辨率最优、二级结构最锐利的头部 2D 类别。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T15:00:00+08:00"
  access: "L1-V"
  state: "active"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"
  node_state: "active"
  flows_from: ["node:apof_demo/node_06"]
  replaces: null
  splits_from: null
  active_run: "run:apof_demo/run_07a_r1"
---

## 分支假设
优先追求信噪比与高锐度主视角颗粒。
