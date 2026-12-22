---
meta:
  id: "trace:<project_id>/<trace_id>"
  name: "<智能体交互轨迹标题>"
  description: "<1-2 句总结本次会话解决的问题、调用的工具与产出的探索记录>"
  owner: "user:<member_id>"
  created_at: "2026-12-22T14:30:00+08:00"
  access: "L1-V"
  trace: { user: "user:<member_id>", agent: "agent:<domain>.<agent_name>@v1", session: "<session_id>", approved_by: "user:<member_id>" }
explore:
  project_id: "proj:<project_id>"
  consults: ["kb:<domain>.<rule_id>@v1", "rubric:<domain>.<rubric_id>@v1"]
  invokes: ["tool:<domain>.<tool_name>@v1"]
  produces: ["run:<project_id>/<run_id>", "choice:<project_id>/<choice_id>"]
spec:
  cost: { llm_tokens_in: 12000, llm_tokens_out: 2500, tool_calls: 4 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/traces-raw/<project_id>/<session_id>.jsonl"
  description: "全量原始 Prompt、工具入参/出参与标准错误输出日志"
  tier: "cold"
---

## 关键交互脉络与行号锚点
1. **异常排查**：描述关键报错与恢复动作（附原始日志精确行号锚点，如 `<session_id>.jsonl#L118-L142`）；
2. **产出确认**：说明生成的运行/决策节点及人类最终审批意见。
