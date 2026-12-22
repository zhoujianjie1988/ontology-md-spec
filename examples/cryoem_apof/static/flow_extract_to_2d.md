---
meta:
  id: "flow:cryoem.extract_to_2d@v1"
  name: "粒子提取到 2D 分类串联规则"
  description: "校验上游粒子提取产物能否合法进入 RELION 2D 分类，并拦截像素尺寸不一致或 VDAM MPI 误配。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T10:10:00+08:00"
  access: "L2-V"
  sanitized: true
  state: "active"
  derived_from: []
spec:
  domain: "cryoem"
  upstream_contract: "cryoem.particle_stack@v1"
  downstream_tool_ref: "tool:relion.class2d@v5.0.1"
  relation_level: "recommended"
  guards:
    - { expr: "upstream.tier != 'purged'", severity: "hard_block", description: "上游提取物理堆栈未被清理" }
    - { expr: "downstream.params.use_vdam == false || downstream.params.nr_mpi == 1", severity: "hard_block", description: "VDAM 模式强制 nr_mpi=1" }
---

## 串联说明
局部契约与守卫规则，不限制项目自由增删其他探索节点。
