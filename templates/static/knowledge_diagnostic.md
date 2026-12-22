---
meta:
  id: "kb:<domain>.<diag_id>@v1"
  name: "<异常排错指南名称>"
  description: "<1-3 句概括典型故障症状、根因定位与恢复方案>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L2-P"
  sanitized: true
  state: "active"
  derived_from: ["run:<proj>/<fail_rid>", "run:<proj>/<ok_rid>", "trace:<proj>/<tid>"]
spec:
  kb_type: "diagnostic"
  domain: "<domain>"
  applies_to: ["tool:<domain>.<tool_name>@v1"]
  symptoms:
    - "<可观察到的报错信息或异常指标表现>"
  root_causes:
    - { cause: "<核心根因>", verify_method: "<如何快速核实确认>" }
  recovery_actions:
    - "<具体可执行的恢复或调参步骤>"
  confidence: "high"
---

## 正反例复盘摘要
记录失败运行与救回运行的脱敏关键差异。
