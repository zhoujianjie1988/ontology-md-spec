---
meta:
  id: "choice:apof_demo/choice_03"
  name: "node_06 三轮 2D 清洗对比拍板（跳过最新 r3 选旧版 r2）"
  description: "对照只读标尺 G3 对比 r1/r2/r3 三次试跑，决定采纳非最新的 r2 并切换 node_06 主选指针。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T14:20:00+08:00"
  access: "L1-V"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  target_node_id: "node:apof_demo/node_06"
  rubric_ref: "rubric:cryoem.g3_class2d@v1"
  candidates: ["run:apof_demo/run_06_r1", "run:apof_demo/run_06_r2", "run:apof_demo/run_06_r3"]
  adopted: ["run:apof_demo/run_06_r2"]
  rejected: ["run:apof_demo/run_06_r1", "run:apof_demo/run_06_r3"]
---

## 横向对比表
| 运行 ID | 掩模直径 | 最佳分辨率 | 保留颗粒数 | 人工判读 | 结论 |
| :--- | :---: | :---: | :---: | :--- | :---: |
| `run_06_r1` | 200 A | 7.4 A | 43,000 | 邻近颗粒重影 | 淘汰 |
| **`run_06_r2`** | **180 A** | **4.8 A** | **41,200** | **二级结构锐利、视角全** | **采纳 (`active_run`)** |
| `run_06_r3` *(最新)* | 150 A | 5.9 A | 22,500 | 切掉颗粒外缘、颗粒数不达标 | 淘汰 |
