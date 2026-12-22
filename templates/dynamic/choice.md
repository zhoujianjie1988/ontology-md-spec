---
meta:
  id: "choice:<project_id>/<choice_id>"
  name: "<对比与拍板决策名称>"
  description: "<1-2 句概括本次多选一/分叉/剪枝的决策结论>"
  owner: "user:<member_id>"
  created_at: "2026-12-22T14:00:00+08:00"
  access: "L1-V"
  trace: { user: "user:<member_id>", agent: "agent:<domain>.<agent_name>@v1", approved_by: "user:<member_id>" }
explore:
  project_id: "proj:<project_id>"
  target_node_id: "node:<project_id>/<node_id>"
  rubric_ref: "rubric:<domain>.<rubric_id>@v1"
  candidates: ["run:<project_id>/<r1>", "run:<project_id>/<r2>"]
  adopted: ["run:<project_id>/<r2>"]
  rejected: ["run:<project_id>/<r1>"]
---

## 横向对比表
| 运行 ID | 关键参数 | 核心指标 | 人工判读 | 结论 |
| :--- | :---: | :---: | :--- | :---: |
| `<r1>` | ... | ... | ... | 淘汰 |
| **`<r2>`** | **...** | **...** | **...** | **采纳 (`active_run`)** |
