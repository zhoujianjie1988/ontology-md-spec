---
meta:
  id: "node:apof_demo/node_05"
  name: "单颗粒提取"
  description: "基于运动校正与 CTF 筛选后的电镜数据提取单颗粒堆栈，为 2D 清洗提供统一输入。"
  owner: "user:researcher_a"
  created_at: "2026-12-20T14:00:00+08:00"
  access: "L1-V"
  state: "active"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"
  node_state: "active"
  flows_from: []
  replaces: null
  splits_from: null
  active_run: "run:apof_demo/run_05_r1"
---

## 节点目标
从示范 60 EER 电影数据提取初始单颗粒堆栈（box=256 px）。
