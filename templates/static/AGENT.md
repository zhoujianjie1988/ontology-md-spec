---
meta:
  id: "agent:<domain>.<agent_name>@v1"
  name: "<智能体名称>"
  description: "<1-3 句说明本智能体的职责定位与适用场景>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L2-V"
  state: "active"
  supersedes: null
spec:
  role_type: "planner_executor"     # planner | executor | reviewer | planner_executor
  domain: "<domain>"
  allowed_tools: ["tool:<domain>.<tool_name>@v1"]
  allowed_actions: ["node_add", "run_add", "choice_propose"]
  approval_required_actions: ["node_remove", "file_purge", "asset_promote"]
  description: "高风险删除、物理清理与跨组脱敏晋升须等待具备审批权的 User 批准。"
ref:
  storage_or_protocol: "md_agent_bundle"
  uri: "s3://example-bucket/org/agents/<agent_name>_v1/"
  description: "可附带同目录 SOUL.md（行为边界）与 MEMORY.md（长期工作记忆）"
---

## 角色边界与工作纪律
1. 提交新运行前须校验上游 `Artifact.tier != purged` 与串联守卫；
2. 严禁修改只读 `Rubric`；会话结束自动沉淀 `trace_*.md` 并标注关键报错行号锚点。
