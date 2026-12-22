---
meta:
  id: "run:<project_id>/<run_id>"
  name: "<本次运行名称>"
  description: "<1-2 句概括本次试跑的参数变化与验证目的>"
  owner: "user:<member_id>"
  created_at: "2026-12-22T10:00:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:<member_id>", agent: "agent:<domain>.<agent_name>@v1", session: "<session_id>", approved_by: "user:<member_id>" }
explore:
  project_id: "proj:<project_id>"
  node_id: "node:<project_id>/<node_id>"
  based_on: ["<精确上游 Artifact ID：data:id#snap 或 run:proj/rid>"]
  retry_of: null                    # 同节点改参重跑时填前序 run ID
  outcome: "candidate"              # candidate | adopted | rejected | removed
  experience:                       # 纯可选，不强迫手填
    motivation: "<调参或试错动机（选填）>"
    reason: "<采纳或未采纳原因（选填）>"
spec:
  tool_ref: "tool:<domain>.<tool_name>@v1"     # 非计算/方案探索可省略
  flow_ref: "flow:<domain>.<flow_rule_id>@v1"  # 选填
  params:
    key_param: 180
  metrics:
    primary_metric: { value: 4.8, unit: "<unit>", direction: "lower_is_better", description: "<核心指标含义>" }
  cost: { gpu_hours: 0.4, duration_min: 24 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/<project_id>/<run_id>/output.ext"
  contract: "<domain>.<output_contract>@v1"
  hash_mode: "sha256"
  hash: "sha256:<placeholder>"
  tier: "hot"
---

## 客观观察与诊断
记录本次运行的关键结果、诊断图观察与异常说明（完成后锁定不覆写）。
