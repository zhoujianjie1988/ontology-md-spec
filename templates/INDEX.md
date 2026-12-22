# 空白 Markdown & JSON 模板库导航（`templates/`）

直接复制对应模板即可开始填写。日常快速探索**只需从 `00_minimal_run.md` 起步**（仅 5 个必填字段，隐式自动建节点）。

## 一、日常极简起步模板（第一档 · 5 字段）
| 模板文件 | 适用场景 | 说明 |
| :--- | :--- | :--- |
| [00_minimal_run.md](00_minimal_run.md) | **日常单次探索试跑** | 仅填 `meta.id/name/description` + `explore.node_id/based_on` 即可合法入图 |

## 二、静态资源模板（`templates/static/` · 跨项目复用）
| 模板文件 | 本体对象 | 关键特性 |
| :--- | :--- | :--- |
| [static/team_members.md](static/team_members.md) | `Team` + `User` (1→N) | 小团队合写，定义角色与审批范围 |
| [static/AGENT.md](static/AGENT.md) | `Agent@ver` | MD 直接定义智能体角色、允许动作与审批红线 |
| [static/data.md](static/data.md) | `Dataset` + `DatasetSnapshot` (1→N) | 三层数据模型 + `snapshots[]`（支持 `physical_sample`）+ `derived_from` 回流 |
| [static/tool.md](static/tool.md) | `Tool@ver` | 输入输出契约、参数说明、`error_domain` 失效边界、部署要求 + `derived_from` |
| [static/flow.md](static/flow.md) | `FlowRule@ver` | 局部可连接性契约与跨步守卫（不写死全流程图）+ `derived_from` |
| [static/rubric.md](static/rubric.md) | `Rubric@ver` | `readonly: true` 只读锁定 + 自动/人工/AI 三轨裁判 |
| [static/knowledge_rule.md](static/knowledge_rule.md) | `Knowledge@ver` (`rule`) | 正向经验规则 + `derived_from` 证据回溯 + `sanitized` |
| [static/knowledge_diagnostic.md](static/knowledge_diagnostic.md) | `Knowledge@ver` (`diagnostic`) | 异常排错指南（症状/根因/验证/恢复）+ 正反例 `derived_from` |

## 三、动态双层探索模板（`templates/dynamic/` · 归属具体项目）
| 模板文件 | 本体对象 | 关键特性 |
| :--- | :--- | :--- |
| [dynamic/project.md](dynamic/project.md) | `Project` | 立项定型锚点：目标、研究对象前提、轻量 DMP、新人 3 步交接引导 |
| [dynamic/node.md](dynamic/node.md) | `ExplorationNode` | 外层逻辑节点（按需显式声明）：6 种节点拓扑变化 + `active_run` 主选指针 |
| [dynamic/run.md](dynamic/run.md) | `ExecutionRun` | 内层单次运行完整二/三档版：精确 `based_on`、`retry_of`、`cost` 与锁定事实 |
| [dynamic/choice.md](dynamic/choice.md) | `Decision` | 横向对比拍板：对照只读 `Rubric` 选旧版、切 `active_run` |
| [dynamic/trace.md](dynamic/trace.md) | `AgentTrace` | 智能体轨迹：外置 `.jsonl` 行号锚点 + `consults/invokes/produces` 三向挂边 |
| [dynamic/evolution_event.json](dynamic/evolution_event.json) | `EvolutionEvent` | 适配对象存储的不可变微事件分片（13 类标准 `op` 枚举） |
