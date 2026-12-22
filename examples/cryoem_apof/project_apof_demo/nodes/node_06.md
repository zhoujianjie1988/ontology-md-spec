---
meta:
  id: "node:apof_demo/node_06"
  name: "2D 颗粒清洗"
  description: "通过多轮二维无参考分类剔除噪声与冰污染，筛选满足 G3 标尺的高质量颗粒堆栈。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T09:00:00+08:00"
  access: "L1-V"
  state: "active"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"
  node_state: "active"
  flows_from: ["node:apof_demo/node_05"]
  replaces: null
  splits_from: null
  active_run: "run:apof_demo/run_06_r2"
---

## 节点假设与目标
通过调节掩模直径，在保留 >= 30,000 颗粒前提下获得 <= 6.0 A 清晰二级结构主类。当前主选指针经 `choice_03` 锁定为非最新的 `run_06_r2`。
