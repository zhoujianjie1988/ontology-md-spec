---
meta:
  id: "kb:<domain>.<rule_id>@v1"
  name: "<正向经验规则名称>"
  description: "<1-3 句概括适用条件与推荐动作>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L2-P"
  sanitized: true
  state: "active"
  derived_from: ["run:<proj>/<rid>"]         # 回流边 -> Evidence 接口
spec:
  kb_type: "rule"
  domain: "<domain>"
  applies_to: ["tool:<domain>.<tool_name>@v1"]
  applies_when: "<触发本规则的精确前置条件>"
  recommended_actions:
    - "<具体可执行的推荐动作>"
  confidence: "high"                # low | medium | high
---

## 原理与验证摘要
说明该经验的生效边界与历史验证依据。
