---
meta:
  id: "proj:apof_demo"
  name: "Apoferritin 单颗粒高分辨解析示范项目"
  description: "基于 60 张 EER 示范电影验证外层节点软删演化、同节点 3 次试跑跳最新选旧版、双分支合并、智能体轨迹沉淀与成果回流静态库完整闭环。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T11:00:00+08:00"
  access: "L1-V"
  state: "active"
features:
  domain: "cryoem"
  description: "研究对象：Apoferritin 高对称球状蛋白（~440 kDa，直径 ~130 A），目标获得高质量清洗颗粒堆栈供后续 3D 精修。"
  keywords:
    symmetry: { value: "O", description: "八面体对称性" }
    target_resolution: { value: "<=3.0A", description: "项目目标分辨率" }
spec:
  pi: "user:pi_demo"
  lead: "user:researcher_a"
  dmp:
    retention_policy: "采纳主干产物长期留存；淘汰运行物理大文件清理并标 tier=purged，MD 与本体节点永久保留"
    deliverables: ["清洗合并粒子堆栈快照 data:cryoem.apof_clean#snap_v2", "排错知识 kb:cryoem.mask180_crosstalk@v1", "双层本体全景复盘"]
---

## 新人快速接手 3 步引导
1. 先看 [summary_graph.md](summary_graph.md) 中的外层 `ExplorationNode` 拓扑图，了解生效主干节点与已撤销节点 `node_06_del`；
2. 展开 `node_06` 下的 3 次试跑与 `choice_03.md`，理解为何跳过最新 `r3` 选用旧版 `r2`；
3. 查看 `run_08_r1.md` 与回流的静态快照 `data:cryoem.apof_clean#snap_v2`，直接开展下一步 3D 精修。
