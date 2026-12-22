# 「MD + 本体图谱」双层资产管理与探索式工作流设计规范（`ontology-md-spec`）

[![Version](https://img.shields.io/badge/spec-v1.0.0-blue.svg)](spec/v1.0/specification.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)
[![Language](https://img.shields.io/badge/docs-中文%20%7C%20English-orange.svg)](README.en.md)

> **一套跨领域通用、面向“人类 + AI 智能体协同”的「Markdown 协议 + 本体图谱」双层设计规范。**
> 以 **对象存储中的 Markdown** 作为人类、智能体与已有数据/工具/知识管理模块的统一内容协议，以 **本体图谱模型** 作为全局实体整合、探索过程双重演化（节点拓扑变化 + 同节点多次试跑）与智能体轨迹沉淀闭环的核心骨架。

[English README](README.en.md) · [完整自包含规范 (v1.0)](spec/v1.0/specification.md) · [七角色评审纪要](spec/v1.0/design_rationale.md) · [本体 Schema 声明](ontology/INDEX.md) · [空白模板库](templates/INDEX.md) · [冷冻电镜双层样例](examples/cryoem_apof/project_apof_demo/summary_graph.md)

---

## 为什么需要「MD + 本体图谱」双层规范？

在科研分析（如冷冻电镜、新材料实验、生物信息）、AI 模型研发及复杂方案预研中，已有平台通常同时面临三大断层：

1. **静态资产孤岛**：数据、工具、知识、评判标准与智能体分散在各自管理模块中，保留 MD 利于人机共读，但缺少全局图谱把它们串成一张网；
2. **探索过程存在“双重动态变化”**：外层**探索节点本身在变**（随时新增、撤销删除、中间插入、替换拆分、改接连线），内层**同一个节点又要改参跑多次**（跳过最新选旧版、从不同旧版分叉、在未知点临时合并）——把二者拍扁成一层会迅速糊成一团，把流程写死又会失去探索灵活性；
3. **智能体轨迹与探索成果有去无回**：智能体调用工具与排错的过程散落在孤立日志里，结题产出的新数据、新工具与正反例教训手工抄回静态库后丢掉了完整溯源链。

`ontology-md-spec` 不绑定具体行业流程，也不作单一商业本体软件的功能说明书，而是用一套**同构双视图规范**彻底打通 MD 协议层与本体图谱层。

---

## 30 秒看懂核心设计：双层探索本体 + 4 大断层消除

* **外层 `ExplorationNode`（宏观拓扑演化）**：管节点增、删（软删 `removed`）、插、换（`replaces`）、拆（`splits_from`）与 `active_run` 主选指针；
* **内层 `ExecutionRun`（微观不可变运行）**：管同节点多次调参（`retry_of`）、跳过最新选旧版、以及严格无环的精确数据血缘（`based_on` 永远指向精确 `Artifact` 接口，绝不模糊指向 `Node`）；
* **3 个抽象接口消除静动断层**：`Artifact`（统一静态快照与动态运行）、`Actor`（统一人员与智能体）、`Evidence`（统一全过程正反例证据，支撑成果带血缘回流静态库）。

```mermaid
flowchart TB
    subgraph S_IN["静态资源域（既有数据/工具/知识/标尺/主体）"]
        direction LR
        SNAP1["DatasetSnapshot\n(实现 Artifact)"]
        TOOL["Tool + FlowRule\n+ 只读 Rubric + Knowledge"]
        ACT["User / Agent\n(实现 Actor)"]
    end

    subgraph D_NODE["动态外层：ExplorationNode（管增/删/插/换/分叉/合并）"]
        direction LR
        N5["node_05\n(active)"]
        N6X["node_06_del\n(removed · 软删保留)"]
        N6["node_06\n(active)"]
        N7A["node_07a\n(分支A)"]
        N7B["node_07b\n(分支B)"]
        N8["node_08\n(临时合并)"]
        N6 -->|"flows_from"| N5
        N6X -.->|"flows_from"| N5
        N7A & N7B -->|"flows_from"| N6
        N8 -->|"flows_from"| N7A & N7B
    end

    subgraph D_RUN["动态内层：ExecutionRun + Decision + AgentTrace（管跑多次/选旧版/轨迹挂钩）"]
        direction LR
        R5["run_05_r1"]
        R6_1["run_06_r1\n(rejected)"]
        R6_2["run_06_r2\n(adopted · 选旧版)"]
        R6_3["run_06_r3\n(rejected · 最新)"]
        R8["run_08_r1\n(多父合并)"]
        TR["trace_01\n(三向挂接轨迹)"]
        R6_1 & R6_2 & R6_3 -->|"based_on"| R5
        R6_3 -.->|"retry_of"| R6_2 -.->|"retry_of"| R6_1
        R8 ==>|"based_on (经分支A/B)"| R6_2
        TR -->|"produces"| R6_2
    end

    subgraph S_OUT["回流静态资源域（供下个新项目直接复用）"]
        direction LR
        SNAP2["新 DatasetSnapshot\n(generated_by -> run_08_r1)"]
        KB2["新排错 Knowledge\n(derived_from -> r1/r2/trace_01)"]
    end

    R5 ==>|"based_on (起点直连Artifact)"| SNAP1
    N6 ==>|"active_run"| R6_2
    R6_2 -->|"uses_tool / validated_by"| TOOL
    TR -->|"executed_by"| ACT
    TR -->|"consults / invokes"| TOOL
    SNAP2 ==>|"generated_by"| R8
    KB2 ==>|"derived_from"| R6_2 & TR
```

---

## 一线零增负：日常探索仅需 5 个必填字段（隐式自动建节点）

拆成双层本体后，一线研究员日常试跑**不需要手工维护多份文件**！只需复制 [templates/00_minimal_run.md](templates/00_minimal_run.md)，填写 **5 个必填字段** 即可合法入图（若 `node_id` 尚不存在，本体按规范自动隐式创建外层 `ExplorationNode` 并推导 `flows_from`）：

```markdown
---
meta:
  id: "run:apof_demo/run_06_r2"
  name: "2D 颗粒清洗第 2 次试跑 (mask=180)"
  description: "基于 r1 收缩掩模至 180 A，验证能否消除相邻颗粒串扰。"
explore:
  node_id: "node:apof_demo/node_06"
  based_on: ["run:apof_demo/run_05_r1"]
---

将 mask 从 200 缩至 180 A 后得到 14 个清晰主类（4.8 A），颗粒数 41,200，决定采纳。
```

---

## 仓库导航

| 目录 / 文件 | 内容说明 |
| :--- | :--- |
| [spec/v1.0/specification.md](spec/v1.0/specification.md) | **完整自包含规范全文（8 章 + 附录）**：定位、公共 MD 基础规范、静态资源规范、双层动态探索本体规范、全域整合与映射契约、12 条联合校验、第 3/4/5 章递进式冷冻电镜微场景、第 7 章完整实例与 6 步 SOP |
| [spec/v1.0/design_rationale.md](spec/v1.0/design_rationale.md) | **七角色三轮交叉评审与质量终审纪要**：总体架构师、本体专家、数据专家、标准专家、大模型专家、一线用户、科研 PI 交叉质询定稿记录 |
| [ontology/](ontology/INDEX.md) | **人机双读本体 Schema 声明层**：[抽象接口](ontology/interfaces.yaml) · [15 类对象](ontology/object_types.yaml) · [4 组 18 条关系](ontology/link_types.yaml) · [MD↔本体映射与真源矩阵](ontology/md_mapping.yaml) |
| [templates/](templates/INDEX.md) | **开箱即用的空白模板集**：[5 字段极简起步模板](templates/00_minimal_run.md)、8 类静态主体模板、6 类动态双层模板（含对象存储不可变微事件 `evolution_event.json`） |
| [examples/cryoem_apof/](examples/cryoem_apof/project_apof_demo/summary_graph.md) | **端到端冷冻电镜双层实战样例**：完整涵盖静态入图、软删节点、3 次试跑跳最新选旧版、双分支合并、智能体三向轨迹、对象存储 `ops/*.json` 分片与新数据/新知识回流静态库 |
| [checklists/](checklists/) | **实操核对清单**：[12 条联合一致性校验规则](checklists/validation_rules.md) · [6 项 `L2-P` 脱敏发布清单](checklists/deidentification_checklist.md) |
| [tools/validate_spec.py](tools/validate_spec.py) | **轻量联合一致性校验脚本**：一行命令自动校验本体 Schema、全部模板与冷冻电镜样例（覆盖 `based_on` 无环、`retry_of` 同域、`active_run` 归属、`Rubric` 只读、脱敏红线等） |

---

## 快速校验示例

```bash
python3 tools/validate_spec.py
```

---

## 开源协议与贡献

欢迎提交 Issue 或 Pull Request 贡献新的跨领域双层样例或本体平台映射适配器，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。
本项目遵循 [Apache License 2.0](LICENSE) 开源协议。
