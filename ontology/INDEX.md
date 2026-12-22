# 本体图谱 Schema 声明导航（`ontology/`）

> 本目录是 `ontology-md-spec` 的**机器与人双读本体声明层**，同时作为 **AI 智能体 / 大模型的首屏全局地图**（总计约 1,500 tokens，建议按需先读本索引再精准跳读具体 `.md` 实例）。

## 声明文件清单

| 文件 | 核心内容 | 用途 |
| :--- | :--- | :--- |
| [interfaces.yaml](interfaces.yaml) | **3 个跨界抽象接口**：`Artifact`、`Actor`、`Evidence` | 消除静态快照与动态运行、人与智能体、动态证据与静态回流的跨类型断层 |
| [object_types.yaml](object_types.yaml) | **15 类标准本体对象**：9 类静态资源 + 6 类动态双层探索对象 | 规范主键前缀、必填属性、生命周期枚举与实现接口 |
| [link_types.yaml](link_types.yaml) | **4 组 18 条标准关系**：静态内部、静→动赋能、动态双层内部、动→静回流 | 规范起点、终点、基数（`1:1/1:N/M:N`）及图谱硬约束（如 `based_on` 无环） |
| [md_mapping.yaml](md_mapping.yaml) | **MD ↔ 本体映射与分区真源矩阵** | 明确 1:1 / 1:N 展开规则、隐式建节点规则、以及 MD 单向同步 vs. 本体受控回写边界 |

## 30 秒速记核心规则（面向大模型与同步网关）
1. **外层 `ExplorationNode` 管结构演化**（`active | superseded | removed`，软删不物理删），**内层 `ExecutionRun` 管不可变试跑与精确血缘**；
2. **`based_on` 永远指向精确 `Interface: Artifact`**（具体的 `data:<id>#<snap>` 或 `run:<proj>/<rid>`），严禁模糊指向 `Node` 且严禁成环；
3. **日常探索仅需 5 字段 `run_*.md`**，若目标 `node_id` 尚不存在则自动隐式创建 `ExplorationNode`；
4. **`AgentTrace` 三向挂边**：连主责（`executed_by / approved_by`）、连静态依赖（`consults / invokes`）、连动态产物（`produces`）；
5. **字段级真源**：声明内容与锁定客观事实由 MD 单向同步入本体；`node_state`、`active_run`、`outcome`、`access`、`tier`、`approved_by` 允许由本体受控回写 MD。
