---
meta:
  id: "trace:apof_demo/trace_01"
  name: "2D 清洗报错排查与掩模调参交互轨迹"
  description: "记录智能体定位 VDAM MPI 报错、召回排错知识、协助完成 r2 调参与 G3 对比拍板的全过程。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T14:30:00+08:00"
  access: "L1-V"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", session: "sess_01", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  consults: ["kb:cryoem.vdam_mpi1@v1", "rubric:cryoem.g3_class2d@v1"]
  invokes: ["tool:relion.class2d@v5.0.1"]
  produces: ["run:apof_demo/run_06_r2", "choice:apof_demo/choice_03"]
spec:
  cost: { llm_tokens_in: 18400, llm_tokens_out: 3200, tool_calls: 6 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/traces-raw/apof_demo/sess_01.jsonl"
  description: "全量原始 Prompt、工具入参/出参与标准错误输出日志"
  tier: "cold"
---

## 关键交互脉络与行号锚点
1. **报错拦截**：首次提交误设 `nr_mpi=4` 触发报错，见 `sess_01.jsonl#L118-L142`；智能体召回 `kb:cryoem.vdam_mpi1@v1` 修正为 `nr_mpi=1`；
2. **调参建议**：对比 `run_06_r1` 边缘重影，建议收缩掩模至 180 A 并执行 `run_06_r2`（`sess_01.jsonl#L290-L335`）；
3. **辅助拍板**：对照只读 `rubric:cryoem.g3_class2d@v1` 输出三轮对比表，由 `user:researcher_a` 最终批准采纳 `run_06_r2`。
