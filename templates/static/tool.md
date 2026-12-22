---
meta:
  id: "tool:<domain>.<tool_name>@v1"
  name: "<工具或模型名称>"
  description: "<1-3 句说明核心功能、输入输出与典型场景>"
  owner: "team:<team_id>"
  created_at: "2026-12-22T09:00:00+08:00"
  access: "L2-V"
  state: "active"
  supersedes: null
  derived_from: []                  # 由某探索运行训练/验证晋升时填 ["run:<proj>/<rid>"] -> promoted_from 边
spec:
  domain: "<domain>"
  inputs:
    - { name: "input_main", contract: "<domain>.<input_contract>@v1", required: true, description: "<输入契约说明>" }
  outputs:
    - { name: "output_main", contract: "<domain>.<output_contract>@v1", description: "<输出契约说明>" }
  params:
    key_param: { type: "number", default: 100, unit: "<unit>", description: "<参数含义与调参方向说明>" }
  error_domain:
    - { condition: "<触发失效的条件表达式>", severity: "hard_block", description: "<为什么会失效及规避建议>" }
impl:
  storage_or_protocol: "cli_package"        # cli_package | http_api | mcp_tool | python_inline | gui_interactive
  uri: "<command_or_endpoint>"
  deployment:
    runtime: "<OS / Runtime / Version>"
    hardware_req: "<GPU / CPU / RAM 要求>"
    description: "<部署注意事项>"
---

## 使用说明与调参经验
补充推荐默认配置与常见边界注意事项。
