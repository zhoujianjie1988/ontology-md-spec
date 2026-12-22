---
meta:
  id: "kb:cryoem.vdam_mpi1@v1"
  name: "RELION 5 VDAM 2D 分类固定使用单 MPI 进程"
  description: "在 RELION 5 启用 VDAM 梯度算法进行 2D 分类时，固定配置 nr_mpi=1 以避免进程崩溃。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T10:30:00+08:00"
  access: "L2-V"
  sanitized: true
  state: "active"
  derived_from: []
spec:
  kb_type: "rule"
  domain: "cryoem"
  applies_to: ["tool:relion.class2d@v5.0.1"]
  applies_when: "使用 RELION 5.0.1 且开启 --grad (VDAM)"
  recommended_actions:
    - "将 nr_mpi 固定设为 1，并发算力分配给单卡 GPU 与 nr_threads"
  confidence: "high"
---

## 原理说明
VDAM 为单进程梯度更新架构，多 MPI 分配会在启动阶段直接失败。
