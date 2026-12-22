---
meta:
  id: "node:<project_id>/<node_id>"
  name: "<逻辑探索节点名称>"
  description: "<1-2 句描述本环节的探索意图与预期产出>"
  owner: "user:<member_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L1-V"
  state: "active"
explore:
  project_id: "proj:<project_id>"
  node_kind: "compute"              # compute | experiment | design | literature | decision_gate | custom
  node_state: "active"              # active | superseded | removed
  flows_from: ["node:<project_id>/<prev_node_id>"]
  replaces: null                    # 替换旧节点时填旧 node ID
  splits_from: null                 # 拆分自旧节点时填旧 node ID
  active_run: null                  # 当前主选运行指针（由 Decision 拍板后更新）
---

## 节点假设与目标
说明本逻辑探索节点要验证的核心假设及退出条件。
