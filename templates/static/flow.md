---
meta:
  id: "flow:<domain>.<flow_rule_id>@v1"
  name: "<上下游局部串联规则名称>"
  description: "<说明哪类上游契约可连接到哪个下游工具，以及必须满足的参数守卫>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L2-V"
  state: "active"
  derived_from: []                  # 由成熟项目主干提炼时填 ["proj:<id>"] -> 本体 distilled_from 边
spec:
  domain: "<domain>"
  upstream_contract: "<domain>.<input_contract>@v1"
  downstream_tool_ref: "tool:<domain>.<tool_name>@v1"
  relation_level: "recommended"     # recommended | allowed | loop_allowed | forbidden
  guards:
    - { expr: "upstream.tier != 'purged'", severity: "hard_block", description: "上游产物物理文件未被清理" }
    - { expr: "<自定义跨步参数守卫>", severity: "hard_block", description: "<守卫原因说明>" }
---

## 串联规则说明
本规则仅约束局部接口契约与守卫，不限定项目整体探索路径。
