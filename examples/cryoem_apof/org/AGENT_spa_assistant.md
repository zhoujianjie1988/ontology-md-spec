---
meta:
  id: "agent:cryoem.spa_assistant@v1"
  name: "冷冻电镜单颗粒分析协同智能体"
  description: "协助科研人员执行参数建议、串联契约预检、多轮结果对比与排错知识召回的专用智能体。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T09:00:00+08:00"
  access: "L2-V"
  sanitized: true
  state: "active"
  supersedes: null
spec:
  role_type: "planner_executor"
  domain: "cryoem"
  allowed_tools: ["tool:relion.class2d@v5.0.1"]
  allowed_actions: ["node_add", "run_add", "choice_propose"]
  approval_required_actions: ["node_remove", "file_purge", "asset_promote"]
  description: "高风险删除、物理清理与跨组脱敏晋升必须挂起等待具备审批权的 User 批准。"
ref:
  storage_or_protocol: "md_agent_bundle"
  uri: "s3://example-bucket/org/agents/spa_assistant_v1/"
  description: "含本文件及可选 SOUL.md、MEMORY.md"
---

## 角色边界与工作纪律
1. 每次提交新运行前须先检查上游 `Artifact.tier != purged` 且契约匹配；
2. 严禁修改只读 `Rubric` 阈值；每次交互结束自动沉淀 `trace_*.md` 并标注关键报错行号锚点。
