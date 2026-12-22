# 冷冻电镜双层本体实战样例终态全景图（`proj:apof_demo`）

本样例目录完整演示了从静态入图、双层动态探索、智能体轨迹沉淀到成果回流静态库的端到端闭环（已全部通过 `python3 tools/validate_spec.py` 12 条联合一致性校验）。

## 目录导览
- **组织与智能体**：[team_members.md](../org/team_members.md) · [AGENT_spa_assistant.md](../org/AGENT_spa_assistant.md)
- **既有静态资产**：[data_apof_60eer.md](../static/data_apof_60eer.md) · [tool_relion_class2d.md](../static/tool_relion_class2d.md) · [flow_extract_to_2d.md](../static/flow_extract_to_2d.md) · [rubric_g3_class2d.md](../static/rubric_g3_class2d.md) · [kb_vdam_mpi1.md](../static/kb_vdam_mpi1.md)
- **动态双层探索**：[project.md](project.md) · `nodes/`（6 节点含 1 软删） · `runs/`（7 次运行含 3 轮试错跳最新选旧版 & 多父合并） · [choice_03.md](choices/choice_03.md) · [trace_01.md](traces/trace_01.md) · `ops/`（5 条不可变演化微事件）
- **回流静态新资产**：[data_apof_clean.md](../static/data_apof_clean.md)（`generated_by -> run_08_r1`） · [kb_mask180_crosstalk.md](../static/kb_mask180_crosstalk.md)（`derived_from -> r1/r2/trace_01`）

## 全域双层本体串联全景图

```mermaid
flowchart TB
    subgraph S_IN["静态资源域（既有静态实例）"]
        direction LR
        DS0["Dataset\ndata:cryoem.apof_demo_60eer"]
        SNAP1["DatasetSnapshot\nsnap_v1_60eer [Artifact]"]
        TOOL1["Tool\ntool:relion.class2d@v5.0.1"]
        FLOW1["FlowRule\nflow:cryoem.extract_to_2d@v1"]
        RUB1["Rubric (只读)\nrubric:cryoem.g3_class2d@v1"]
        KB1["Knowledge\nkb:cryoem.vdam_mpi1@v1"]
        U1["User: researcher_a [Actor]"]
        AG1["Agent: spa_assistant@v1 [Actor]"]
        DS0 -->|"has_snapshot"| SNAP1
        TOOL1 -.->|"constrained_by"| FLOW1
        KB1 -.->|"applies_to"| TOOL1
    end

    subgraph D_NODE["动态外层：ExplorationNode（宏观拓扑演化）"]
        direction LR
        N5["node_05 (active)"]
        N6X["node_06_del (removed · 软删)"]
        N6["node_06 (active)"]
        N7A["node_07a (分支A)"]
        N7B["node_07b (分支B)"]
        N8["node_08 (合并点)"]
        N6 -->|"flows_from"| N5
        N6X -.->|"flows_from"| N5
        N7A & N7B -->|"flows_from"| N6
        N8 -->|"flows_from"| N7A & N7B
    end

    subgraph D_RUN["动态内层：ExecutionRun + Decision + AgentTrace"]
        direction TB
        R5["run_05_r1 (adopted)"]
        R6_1["run_06_r1 (rejected · purged)"]
        R6_2["run_06_r2 (adopted · 选旧版)"]
        R6_3["run_06_r3 (rejected · 最新)"]
        CH3["choice_03 (跳r3选r2)"]
        R7A["run_07a_r1 (adopted)"]
        R7B["run_07b_r1 (adopted)"]
        R8["run_08_r1 (多父合并)"]
        TR1["trace_01 (智能体轨迹)"]
        R6_1 & R6_2 & R6_3 -->|"based_on"| R5
        R6_3 -.->|"retry_of"| R6_2 -.->|"retry_of"| R6_1
        R7A & R7B ==>|"based_on (锁旧版r2)"| R6_2
        R8 ==>|"based_on (多父合并)"| R7A & R7B
        CH3 -->|"adopts"| R6_2
        CH3 -.->|"rejects"| R6_1 & R6_3
        TR1 -->|"produces"| R6_2 & CH3
    end

    subgraph S_OUT["回流静态资源域（供下个项目直接复用）"]
        direction LR
        SNAP2["新快照: data:cryoem.apof_clean#snap_v2 [Artifact]"]
        KB2["新排错知识: kb:cryoem.mask180_crosstalk@v1 (L2-P)"]
    end

    R5 ==>|"based_on (起点直连Artifact)"| SNAP1
    N6 ==>|"active_run"| R6_2
    R6_2 -->|"uses_tool"| TOOL1
    R6_2 -->|"validated_by"| FLOW1
    CH3 -->|"evaluated_by"| RUB1
    TR1 -->|"executed_by"| AG1
    TR1 -->|"approved_by"| U1
    TR1 -->|"consults"| KB1
    TR1 -->|"invokes"| TOOL1
    SNAP2 ==>|"generated_by"| R8
    KB2 ==>|"derived_from"| R6_1 & R6_2 & TR1
```
