# 「MD + 本体图谱」双层资产管理与探索式工作流设计规范（v1.0 · 完整自包含版）

> **文档性质**：跨领域通用架构与建模设计规范（完整自包含，不依赖外部前序文档，不绑定特定行业流程，不作单一本体产品的软件功能说明书）
> **评审状态**：七角色交叉评审优化定稿（总体架构师、本体专家、数据与建模专家、国家与行业标准专家、大模型与智能体专家、一线跨行业用户代表、科研项目 PI；评审过程见 [ontology_md_7role_review.md](./design_rationale.md)）
> **核心底座前提**：Markdown 存放在对象存储中，作为人类、智能体与已有管理模块（数据/工具/知识等）的统一内容协议；已有本体平台承接全局图谱串联、动作治理与对外赋能。

---

## 目录
- [第 1 章：项目定位、双视图架构与设计原则](#第-1-章项目定位双视图架构与设计原则)
- [第 2 章：公共 MD 基础规范（所有主体共用）](#第-2-章公共-md-基础规范所有主体共用)
- [第 3 章：静态资源规范（MD 标准模板 + 本体对象模型）](#第-3-章静态资源规范md-标准模板--本体对象模型)
- [第 4 章：动态探索“双层本体”规范（MD 标准模板 + 双层本体模型）](#第-4-章动态探索双层本体规范md-标准模板--双层本体模型)
- [第 5 章：全域整合、映射契约与对外赋能规范](#第-5-章全域整合映射契约与对外赋能规范)
- [第 6 章：统一字段字典、联合一致性校验与脱敏发布清单](#第-6-章统一字段字典联合一致性校验与脱敏发布清单)
- [第 7 章：端到端完整实战样例（冷冻电镜单颗粒分析）](#第-7-章端到端完整实战样例冷冻电镜单颗粒分析)
- [第 8 章：全生命周期 6 步 SOP 与对象存储分区参考](#第-8-章全生命周期-6-步-sop-与对象存储分区参考)
- [附录：参考标准清单与七角色评审裁决索引](#附录参考标准清单与七角色评审裁决索引)

---

## 第 1 章：项目定位、双视图架构与设计原则

### 1.1 项目定位
本规范是一套面向**“人类 + AI 智能体协同”**的跨领域通用设计规范，解决在**同时拥有 MD 体系与本体平台**的前提下，如何用一套同构模型同时管好：
1. **多模块静态资产**：团队/人员、智能体、数据/快照、工具/模型、串联规则、只读评判标准、经验知识——消除各业务管理模块之间的孤岛；
2. **双重动态的探索过程**：外层探索节点的自由增、删、插、换、拆、合与改连线（**图结构演化**），叠加内层单节点的多次改参试跑、跳过最新选旧版、多分支并行与未知点临时合并（**运行血缘演化**）；
3. **人机协同与闭环赋能**：智能体基于本体 + MD 开展工作、操作轨迹自动沉淀入图、动态成果与正反例经验带完整血缘回流静态库，并统一面向 **智能体（第一优先）、跨团队复用、外部业务系统** 对外赋能。

* **是什么**：一套**架构与建模设计规范**（统一 MD 内容协议 + 双层本体图谱模型 + 映射与赋能契约）。
* **不是什么**：不是单一行业的专用软件，不是某家本体产品的软件功能说明书，也不强制推倒重写已有的数据/工具/知识管理模块。

### 1.2 双视图同构分工：MD 管什么 vs. 本体图谱管什么

MD 规范与本体图谱规范不是两张皮，而是**同一领域模型的两种等价视图**：

| 维度 | Markdown 协议层（单点内容视图 · 存对象存储） | 本体图谱层（全局整合视图 · 已有本体平台） |
| :--- | :--- | :--- |
| **核心职责** | 承载每个对象的四段式结构化头信息（YAML）与人机双读自然语言正文、图表、实验观察 | 承载跨对象、跨模块的标准对象类型（`ObjectType`）、抽象接口（`Interface`）、强类型关系（`LinkType`）与演化事件 |
| **服务主体** | 人类一线人员、大模型精读/编写、已有数据/工具/知识管理模块的读写与版本底稿 | 全局血缘溯源、宏观/微观双层探索视图、影响分析、权限控制、智能体图谱定位与对外赋能 |
| **设计铁律** | **极简起步**（日常单次试跑仅需 5 个核心字段，其余自动补全）；完成后客观事实锁定不覆写 | **跨领域稳定 Schema**（绝不把具体行业步骤写死为 `ObjectType`，所有探索节点与运行均落入通用双层对象实例） |

### 1.3 总体逻辑架构图

```mermaid
flowchart TB
    subgraph MD_LAYER["一、MD 内容协议层（对象存储 · 供人、智能体与数据/工具/知识等管理模块统一读写）"]
        M_BASE["公共 MD 基础规范：四段头信息(meta/features|spec/ref|impl/extras) · 三档渐进填写 · 多层级 description · 7级权限(L0~L2-V)"]
        M_S["静态主体 MD\nTeam/User · Agent · Data · Tool · Flow · Rubric · Knowledge"]
        M_P["项目与轨迹 MD\nproject.md · trace_*.md (+ 原始 .jsonl)"]
        M_E["探索双层 MD\nnode_*.md (按需) · run_*.md (5字段起步) · choice_*.md · 演化事件分片"]
        M_BASE --> M_S & M_P & M_E
    end

    subgraph ONTO_LAYER["二、统一本体图谱规范层（全局建模与串联骨架）"]
        direction TB
        subgraph DOM_STATIC["静态资源域（跨项目复用）"]
            O_S["Team / User / Agent\nDataset & DatasetSnapshot\nTool / FlowRule / Rubric / Knowledge"]
        end

        subgraph DOM_BRIDGE["全域整合桥接层（消除 4 大静动断层）"]
            O_B["项目锚点: Project\n抽象接口: Artifact (快照+运行) · Actor (人+智能体) · Evidence (全过程正反证据)"]
        end

        subgraph DOM_DYN["动态探索双层域（项目内自由演化）"]
            O_D1["外层：ExplorationNode (逻辑节点) + EvolutionEvent (增/删/插/换/拆/改连线)"]
            O_D2["内层：ExecutionRun (多次不可变运行 · based_on/retry_of) + Decision + AgentTrace"]
            O_D1 <-->|"belongs_to_node / active_run"| O_D2
        end

        DOM_STATIC <-->|"接口桥接 · 静态赋能约束 · 动态成果与经验回流"| DOM_BRIDGE
        DOM_BRIDGE <-->|"项目归属 · 精确血缘 · 轨迹三向绑定"| DOM_DYN
    end

    subgraph ENABLE_LAYER["三、对外赋能契约层（共享同一本体 + MD 语义底座）"]
        direction LR
        E1["P0: 智能体协同与轨迹反哺\n图谱定位 -> 精读MD -> 护栏动作 -> 轨迹入图"]
        E2["P1: 跨团队脱敏复用\nL2-P/V 权限视图 · 相似项目与排错召回"]
        E3["P2: 外部业务系统对接\n标准血缘/校验契约 · 结题合规导出"]
    end

    MD_LAYER <-->|"1:1 / 1:N 映射契约 + 字段级分区真源"| ONTO_LAYER
    ONTO_LAYER --> ENABLE_LAYER
    E1 -.->|"产出新 Node / Run / Choice / Trace MD"| MD_LAYER
```

### 1.4 五条核心设计原则与文件拆合准则
1. **人机双读，按需写清 `description` 并严控上下文预算**：文件顶部必写简介；易歧义参数、专业缩写指标（必标优劣方向）、自定义与兜底字段附带 `description`；大数组明细一律外置引用。
2. **统一四段 MD，三档渐进填写，一线零增负**：日常探索只需写 1 份 5 字段 `run_*.md` 即可合法入图，节点与高级治理字段由规则隐式推导或平台自动补全。
3. **评判标准与试错过程隔离**：项目目标与评判标准（`Rubric`）探索期间保持只读，防止执行方边试错边放宽合格线。
4. **外层软演化不删历史，内层每次运行不可变**：删除或替换探索节点仅改状态不物理删文件；同节点每次试跑新建独立 `.md` 不覆盖；释放空间仅清理外部物理大文件，永久保留 `.md` 与本体节点。
5. **稳定主键互引，人机贡献可追溯**：所有对象采用带语义前缀的全局稳定主键，操作人、智能体版本与审批人显式入图，支撑跨人交接、智能体评测与学术 AI 贡献披露。

#### 何时单独建 `.md` 文件 vs. 何时合并写（防过度拆碎）
* **必须单独建 `.md` 文件**：完成后需锁定不覆盖的（`run_*.md`）、需跨项目单独引用或独立定密的（数据集、工具/模型、只读标尺、单条知识、复杂智能体）、需独立记录的对比决策与轨迹（`choice_*.md`、`trace_*.md`）；
* **建议合并写进 1 份文件**：体量小且同步变化的（小团队 3–10 人合写 `team_members.md`；项目背景与研究对象前提合写 `project.md`）；
* **按需显式、默认隐式**：`node_*.md` 日常可由 `run_*.md` 的 `node_id` 自动隐式生成，仅在事前规划、记录环节假设或显式替换/拆分/撤销节点时单独建档。

---

## 第 2 章：公共 MD 基础规范（所有主体共用）

### 2.1 统一四段头信息骨架

所有静态主体与动态主体均共享同一套四段式 YAML 头信息结构，确保人类、大模型与同步解析器拥有 100% 一致的阅读预期：

```markdown
---
# 1. 基础信息区（跨领域 100% 一致）
meta:
  id: "..."                         # 【一档必填】带语义前缀的全局唯一主键（见 2.2）
  name: "..."                       # 【一档必填】人类可读清晰名称
  description: "..."                # 【一档必填】1–3 句（建议 60–100 字）说清用途与适用场景
  owner: "..."                      # 【二档】归属团队或个人（team:<id> | user:<id>）
  source_type: "..."                # 【三档】instrument | compute | external | curated
  created_at: "..."                 # 【二档】ISO-8601 时间戳
  access: "L1-V"                    # 【三档，默认 L1-V】7 级权限（见 2.4）
  state: "active"                   # 【默认 active】draft | active | deprecated | superseded | removed
  supersedes: null                  # 【选填】替代的旧版同主体 ID（版本演进链）
  derived_from: []                  # 【选填】静态资产的动态溯源证据（如 ["run:apof_demo/run_08_r1"]，闭合动态->静态回流）

# 2. 业务特征与接口区（唯一随领域扩展的核心区）
features:                           # 数据/项目侧重 features；工具/规则/标尺侧重 spec
  domain: "..."                     # 所属领域标识（如 cryoem / materials / ml / product）
  description: "..."                # 本对象在该领域的特征背景概述
  numeric:                          # 【量化领域按需启用；非数值/方案类领域直接省略】
    <key>: { value: 0.4403, unit: "A/px", description: "字段含义与物理意义" }
  keywords:                         # 离散关键词特征，支持分类过滤与相似匹配
    <key>: { value: "Falcon4_EER", description: "关键词说明" }
  custom:                           # 受控自定义特征（建议 <= 3 项，建议必填 description）
    <key>: { value: "...", description: "自定义特征含义说明" }

# 3. 外部存储与调用指针区（跨领域 100% 一致）
ref:                                # 工具类可命名为 impl
  storage_or_protocol: "..."        # object_storage | ssh_disk | local_fs | physical_sample | cli_package | http_api | mcp_tool | python_inline | gui_interactive | md_agent_bundle
  uri: "..."                        # 外部地址或实物库位号（s3:// | oss:// | ssh:// | file:// | shelf://）
  description: "..."                # 外部文件、实物试样或服务接口的具体内容与注意事项
  hash_mode: "sha256"               # 【三档】sha256 | perceptual_manifest
  hash: "sha256:..."                # 【三档】完整性校验指纹
  tier: "hot"                       # 【默认 hot】hot | cold | purged（物理大文件已清理，永久保留本MD与本体节点）

# 4. 其他兜底区（选填：容纳前三段放不下的特殊情况）
extras:
  <custom_key>:
    value: "..."
    description: "..."              # 【建议必填】防止临时字段沦为无人看懂的黑盒
---

## 详细说明与正文
面向人与大模型阅读的自然语言阐述、表格、流程图、可视化缩略图、可选内嵌轻脚本或事后批注。
```

### 2.2 三档渐进填写标准与统一引用前缀

| 填写档位 | 适用场景 | 必填字段 |
| :--- | :--- | :--- |
| **第一档：日常极简档** | 个人快速探索与日常试跑 | 静态主体仅 3 字段（`meta.id`、`meta.name`、`meta.description`）；动态运行 `run_*.md` 仅 **5 个字段**（加 `explore.node_id`、`explore.based_on`），外加正文即可生效并自动入图 |
| **第二档：团队协作档** | 多人课题组、智能体常态协作 | 在一档基础上补齐 `owner`、`created_at`、`features`、`trace`、`retry_of` 与易歧义参数/指标的 `description`（优先由管理模块或同步网关自动填充） |
| **第三档：共享归档档** | 跨课题组共享、结题汇交、论文复现 | 补齐 `access (L0~L2-V)`、`hash`、`sanitized: true`、学术引用 `citation` 与数据管理约定 `dmp` |

**全局统一主键前缀（MD 引用与本体节点主键 100% 一致）**：
* **静态主体**：`team:<id>`（团队） · `user:<id>`（人员） · `agent:<id>@<ver>`（智能体） · `data:<id>`（数据集） · `data:<id>#<snap>`（数据快照） · `tool:<id>@<ver>`（工具/模型） · `flow:<id>@<ver>`（串联规则） · `rubric:<id>@<ver>`（只读标尺） · `kb:<id>@<ver>`（经验知识）；
* **动态主体**：`proj:<id>`（项目） · `node:<proj>/<nid>`（探索节点） · `run:<proj>/<rid>`（单次运行） · `choice:<proj>/<cid>`（对比决策） · `trace:<proj>/<tid>`（智能体轨迹） · `evt:<proj>/<eid>`（演化事件）。

### 2.3 多层级 `description` 编写与大模型三级阅读纪律
1. **三级阅读顺序**：先通过本体图谱或目录摘要读 `id + name + 一句话 description`（每条 ≤ 100 字）→ 精准命中后按需拉取目标 `.md` 全文进上下文 → 仅在执行或排错时沿 `ref` 访问外部大文件或 `.jsonl` 行号片段；
2. **重点加 `description` 的 5 类位置**：① 输入/输出端口与易歧义参数（写明单位与调参方向）；② 专业缩写指标（必标 `direction: higher_is_better / lower_is_better`）；③ 多版本快照与产出文件说明；④ 串联守卫与失效边界原因；⑤ `features.custom` 与 `extras` 兜底字段（强烈建议必填）；
3. **严禁大数组进头部**：原始曲线数组、海量列表与大二进制文件一律外置并在 `ref` 中引用。

### 2.4 7 级权限控制（`L0 ~ L2-V`）与双门禁规约

| 级别 | 发现范围 | 可见程度 | 对外开放区块 | 对象存储与本体图谱双门禁要求 |
| :--- | :--- | :--- | :--- | :--- |
| **`L0`** | 不可发现 | 不可见 | 全部隐藏 | 存私有区，**禁止同步进入公共本体图谱** |
| **`L1-0`** | 定向（项目/组） | 不可见 | 仅 `meta` | 入图携带项目 ACL，仅定向可见摘要 |
| **`L1-P`** | 定向（项目/组） | 部分可见 | `meta + features/spec` + 脱敏正文 | 隐藏 `ref` 原始地址，供定向合作方查看特征 |
| **`L1-V`** | 定向（项目/组） | 全部可见 | 全部四段及 `ref` | **项目内部协作默认档**，带项目级 ACL 入图 |
| **`L2-0`** | 全局（跨组） | 不可见 | 仅 `meta` | 全局可查归属防重复立项，需申请授权 |
| **`L2-P`** | 全局（跨组） | 部分可见 | `meta + features/spec` + 脱敏正文 | **推荐跨组共享档**：须过 6 项脱敏清单、`sanitized: true` 且隐藏私有 `ref.uri` |
| **`L2-V`** | 全局（跨组） | 全部可见 | 全部公开 | 公共基准集、通用工具、公开知识 |

### 2.5 内容锁定与事后更新边界
* **静态主体与项目档案**：通过升版本号演进（`@v1 → @v2`），旧版保留，新旧用 `meta.supersedes` 关联；
* **单次运行（`run_*.md`）**：完成后**锁定**主键、时间、`node_id`、`based_on`、`retry_of`、参数、客观指标、`ref` 原始路径与哈希、原始观察正文；**仅允许事后受控更新** `explore.outcome`、`ref.tier`、可选经验总结及文末 `## 事后批注`。

---

## 第 3 章：静态资源规范（MD 标准模板 + 本体对象模型）

静态资源域对应平台中已有的 **组织、智能体、数据、工具、规则、知识** 等管理模块。本章为每一类静态主体同时定义 **本体对象模型** 与 **可直接套用的标准 MD 模板**。

### 3.1 静态资源本体对象总表（9 类 `ObjectType`）

| 本体对象类型 | 主键格式 | 实现的抽象接口 | 静态域内部核心关系 |
| :--- | :--- | :--- | :--- |
| **`Team`** | `team:<id>` | `GovernedAsset` | `Team —has_member (1:N)→ User` |
| **`User`** | `user:<id>` | **`Actor`**, `GovernedAsset` | `User —member_of→ Team` |
| **`Agent`** | `agent:<id>@<ver>` | **`Actor`**, `GovernedAsset` | `Agent —supersedes→ Agent` |
| **`Dataset`** | `data:<id>` | `GovernedAsset` | `Dataset —has_snapshot (1:N)→ DatasetSnapshot` |
| **`DatasetSnapshot`** | `data:<id>#<snap>` | **`Artifact`**, `GovernedAsset` | 拆自 `data.md` 的 `snapshots[]`，最小静态消费单元 |
| **`Tool`** | `tool:<id>@<ver>` | `GovernedAsset` | `Tool —constrained_by→ FlowRule`；`Tool —supersedes→ Tool` |
| **`FlowRule`** | `flow:<id>@<ver>` | `GovernedAsset` | 局部可连接性契约与跨步守卫（不写死全流程图） |
| **`Rubric`** | `rubric:<id>@<ver>` | `GovernedAsset` | `Rubric —evaluates_capability→ Tool`（`readonly: true`） |
| **`Knowledge`** | `kb:<id>@<ver>` | `GovernedAsset` | `Knowledge —applies_to→ Tool / Dataset`；`Knowledge —supersedes→ Knowledge` |

### 3.2 静态主体标准 MD 模板大全

#### 3.2.1 团队与人员（`Team` / `User` · 小团队合写版，映射 1→N）

```markdown
---
meta:
  id: "team:demo_structbio"
  name: "结构生物学示范课题组"
  description: "负责大分子复合物冷冻电镜解析与分析方法学开发的课题组档案与成员权限表。"
  access: "L1-V"
  state: "active"
spec:
  default_access: "L1-P"
  shared_storage_policy: "原始大文件留存对象存储或专用数据盘，MD 协议文件存对象存储多版本桶"
  members:
    - { id: "user:pi_demo", name: "课题组 PI", role: "pi", approve_scopes: ["all"], description: "拥有跨组脱敏发布与算力预算终审权" }
    - { id: "user:researcher_a", name: "研究员 A", role: "member", approve_scopes: ["project_run", "file_purge"], description: "负责单颗粒前处理与 2D 清洗探索" }
---
## 课题组协作约定
1. 未发表项目保持 `L1-*` 权限，未经 PI 审批不得进入 `L2-P` 共享视图；
2. 成员交接前须确认在研项目的 `Decision` 拍板记录与关键节点状态已更新。
```

#### 3.2.2 智能体（`Agent` · `AGENT.md` 模板，复杂智能体可配 `SOUL.md` / `MEMORY.md`）

```markdown
---
meta:
  id: "agent:cryoem.spa_assistant@v1"
  name: "冷冻电镜单颗粒分析协同智能体"
  description: "协助科研人员执行参数建议、串联契约预检、多轮结果对比与排错知识召回的专用智能体。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T09:00:00+08:00"
  access: "L2-V"
  state: "active"
  supersedes: null
spec:
  role_type: "planner_executor"     # planner | executor | reviewer(只读裁判) | planner_executor
  domain: "cryoem"
  allowed_tools: ["tool:relion.class2d@v5.0.1", "tool:relion.extract@v5.0.1"]
  allowed_actions: ["node_add", "run_add", "choice_propose"]
  approval_required_actions: ["node_remove", "file_purge", "asset_promote"]
  description: "高风险删除、物理清理与跨组脱敏晋升必须挂起等待具备审批权的 User 批准。"
ref:
  storage_or_protocol: "md_agent_bundle"
  uri: "s3://example-bucket/org/agents/spa_assistant_v1/"
  description: "含本文件及可选 SOUL.md（行为边界）、MEMORY.md（长期工作记忆）"
---
## 角色边界与工作纪律
1. 每次提交新运行前须先检查上游 `Artifact.tier != purged` 且契约匹配；
2. 严禁修改只读 `Rubric` 阈值；每次交互结束自动沉淀 `trace_*.md` 并标注关键报错行号锚点。
```

#### 3.2.3 数据与快照（`Dataset` + `DatasetSnapshot` · 映射 1→N，含 `derived_from` 回流字段）

```markdown
---
meta:
  id: "data:cryoem.apof_demo_60eer"
  name: "Apoferritin 60 EER 示范电影集"
  description: "300 kV Falcon4 实采风格的 60 张单颗粒 EER 示范电影与增益参考，用于 SPA 全链路验证。"
  owner: "team:demo_structbio"
  source_type: "instrument"         # instrument | compute | external | curated
  created_at: "2026-12-20T09:30:00+08:00"
  access: "L2-V"
  citation: "Open CryoEM Benchmark Dataset Example (2026). Apoferritin 60 EER Demo v1."
  state: "active"
  derived_from: []                  # 若本数据由某项目探索产出，填 ["run:<proj>/<rid>"] -> 本体 generated_by 边
features:
  domain: "cryoem"
  contract: "cryoem.movie_set@v1"
  description: "薄冰均匀、高对称性球状蛋白基准集。"
  numeric:
    pixel_size_A: { value: 0.4403, unit: "A/px", description: "超分辨原始像素尺寸" }
    voltage_kv: { value: 300, unit: "kV", description: "电镜加速电压" }
    total_dose: { value: 40.0, unit: "e-/A^2", description: "单张电影累计电子剂量" }
  keywords:
    camera: { value: "Falcon4_EER", description: "电子事件流格式" }
    sample_class: { value: "soluble_protein", description: "可溶球状蛋白" }
snapshots:                          # 【1->N 本体展开】每条快照自动生成独立 DatasetSnapshot 节点（实现 Artifact 接口）
  - id: "snap_v1_60eer"
    created_at: "2026-12-20T09:30:00+08:00"
    description: "60 张 EER 电影 + Gain + 参数表"
    storage_or_protocol: "object_storage"   # 湿实验/实体样品填写 physical_sample + shelf:// 库位号
    uri: "s3://example-bucket/cryoem/apof_demo_60eer/snap_v1/"
    format: "EER + Gain + STAR"
    size_bytes: 8160437862
    hash_mode: "perceptual_manifest"
    hash: "sha256:example_c49e1de00ab5"
    tier: "hot"
---
## 采集与使用说明
示范公开数据集条目，真实大文件托管于对象存储；作为探索起点时，下游通过 `data:cryoem.apof_demo_60eer#snap_v1_60eer` 引用。
```

#### 3.2.4 工具与模型（`Tool` · 含参数、失效边界、部署环境与 `derived_from`）

```markdown
---
meta:
  id: "tool:relion.class2d@v5.0.1"
  name: "RELION 5.0.1 2D 分类（VDAM/EM）"
  description: "对提取后的单颗粒堆栈执行二维无参考分类与噪声清洗，输出按类平均图与粒子归属表。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T10:00:00+08:00"
  access: "L2-V"
  state: "active"
  supersedes: null
  derived_from: []                  # 若本工具/模型由某探索尝试训练或验证晋升，填 ["run:<proj>/<rid>"] -> promoted_from 边
spec:
  domain: "cryoem"
  inputs:
    - { name: "particles_star", contract: "cryoem.particle_stack@v1", required: true, description: "提取后的单颗粒 STAR 堆栈" }
  outputs:
    - { name: "classified_star", contract: "cryoem.class2d_result@v1", description: "2D 分类粒子归属表与类平均图" }
  params:
    mask_diameter_A: { type: "number", default: 200, unit: "A", description: "圆形掩模直径；略大于颗粒直径，过大引入邻近串扰，过小截断边缘" }
    nr_classes: { type: "integer", default: 50, description: "2D 类别数，通常按每类 500–2000 颗粒估算" }
    use_vdam: { type: "boolean", default: true, description: "启用 VDAM 梯度算法加速收敛" }
    nr_mpi: { type: "integer", default: 1, description: "MPI 进程数；启用 VDAM 时必须固定为 1" }
  error_domain:                     # 失效边界（借鉴 IEEE 2791 BCO）
    - { condition: "use_vdam == true && nr_mpi > 1", severity: "hard_block", description: "RELION 5 VDAM 算法不支持多 MPI 进程，强行设置会直接报错崩溃" }
    - { condition: "mask_diameter_A < particle_diameter_A", severity: "warning", description: "掩模小于颗粒直径会切掉边缘二级结构，导致分辨率虚高或失真" }
impl:                               # 运行与部署环境直接归入工具，不另设独立“环境”主体
  storage_or_protocol: "cli_package"
  uri: "relion_refine --grad"
  deployment:
    runtime: "Linux / CUDA 12.x / RELION 5.0.1"
    hardware_req: "1x GPU (>= 24 GB VRAM), >= 64 GB RAM"
    description: "单卡 GPU 即可高效运行，无需多机 MPI"
---
## 使用建议
高密度颗粒视野中建议先按略大于颗粒外径 15–20% 试跑，若出现相邻颗粒重影则按步长 20 A 收缩掩模。
```

#### 3.2.5 上下游串联规则（`FlowRule` · 三层递进判定，不写死全流程图）

```mermaid
flowchart LR
    U["上游 Artifact 输出"] --> L1["第 1 层: 接口契约匹配\ncontract 兼容或匹配格式适配器"]
    L1 -->|"通过"| L2["第 2 层: 局部拓扑与参数守卫\n推荐/禁止级别 + 跨步参数联动约束"]
    L2 -->|"通过"| L3["第 3 层: 实例状态与多输入对齐\n上游 tier!=purged + 多路输入不变量一致"]
    L3 -->|"通过"| OK["允许连接并建立 based_on"]
    L1 -.->|"不兼容"| BLK["拦截并提示原因"]
    L2 -.->|"违反硬守卫"| BLK
    L3 -.->|"已清理/未对齐"| BLK
```

```markdown
---
meta:
  id: "flow:cryoem.extract_to_2d@v1"
  name: "粒子提取到 2D 分类串联规则"
  description: "校验上游粒子提取产物能否合法进入 RELION 2D 分类，并拦截像素尺寸不一致或 VDAM MPI 误配。"
  owner: "team:demo_structbio"
  access: "L2-V"
  state: "active"
  derived_from: []                  # 成熟项目主干沉淀时填 ["proj:<id>"] -> 本体 distilled_from 边
spec:
  domain: "cryoem"
  upstream_contract: "cryoem.particle_stack@v1"
  downstream_tool_ref: "tool:relion.class2d@v5.0.1"
  relation_level: "recommended"     # recommended | allowed | loop_allowed | forbidden
  guards:
    - { expr: "upstream.tier != 'purged'", severity: "hard_block", description: "上游提取物理堆栈未被清理" }
    - { expr: "downstream.params.use_vdam == false || downstream.params.nr_mpi == 1", severity: "hard_block", description: "VDAM 模式强制 nr_mpi=1" }
    - { expr: "multi_input.pixel_size_A_equal == true", severity: "hard_block", description: "多分支合并输入时像素尺寸必须一致" }
---
## 串联说明
仅定义“提取堆栈 → 2D 分类”的局部合法性与守卫条件，不限制项目在之前或之后自由增删其他探索节点。
```

#### 3.2.6 只读评判标准（`Rubric` · 三轨裁判，探索期锁定只读）

```markdown
---
meta:
  id: "rubric:cryoem.g3_class2d@v1"
  name: "G3 门控：2D 颗粒清洗合格评判标准"
  description: "用于对比多轮 2D 分类运行并拍板选型的只读评判标尺，探索期内严禁执行方修改阈值。"
  owner: "team:demo_structbio"
  access: "L2-V"
  state: "active"
spec:
  readonly: true                    # 【硬约束】探索期内只读锁定
  target_capability: "cryoem.class2d"
  auto_checks:                      # 第 1 轨：自动硬指标
    - { metric: "best_res_A", op: "<=", threshold: 6.0, direction: "lower_is_better", level: "required", description: "最佳类分辨率须 <= 6.0 A" }
    - { metric: "selected_particles", op: ">=", threshold: 30000, direction: "higher_is_better", level: "required", description: "有效保留颗粒数须 >= 30000" }
  human_review_items:               # 第 2 轨：人工必看诊断图
    - "检查类平均图是否呈现清晰二级结构特征且无明显相邻颗粒串扰重影"
    - "检查颗粒取向分布是否覆盖多视角而非单一优势取向"
  llm_audit_prompts:                # 第 3 轨：大模型辅助初审核查项
    - "核查 mask_diameter_A 是否接近颗粒外径下限导致边缘被切"
    - "核查与前序运行相比是否出现颗粒数骤降超过 50% 的过紧筛选风险"
---
## 判读指引
若存在多个运行均通过自动硬指标，优先选择二级结构锐利、无邻近串扰且保留颗粒覆盖面更全的运行。
```

#### 3.2.7 经验知识（`Knowledge` · 正向规则与异常排错两套标准模板，均含 `derived_from`）

**（A）正向经验规则（`kb_type: rule`）**：
```markdown
---
meta:
  id: "kb:cryoem.vdam_mpi1@v1"
  name: "RELION 5 VDAM 2D 分类固定使用单 MPI 进程"
  description: "在 RELION 5 启用 VDAM 梯度算法进行 2D 分类或初始建模时，固定配置 nr_mpi=1 以避免进程崩溃。"
  owner: "team:demo_structbio"
  access: "L2-V"
  sanitized: true
  state: "active"
  derived_from: ["run:apof_demo/run_06_r1"]   # 本体 derived_from 边 -> Evidence 接口
spec:
  kb_type: "rule"
  domain: "cryoem"
  applies_to: ["tool:relion.class2d@v5.0.1"]
  applies_when: "使用 RELION 5.0.1 且开启 --grad (VDAM)"
  recommended_actions:
    - "将 nr_mpi 设为 1，算力并发优先分配给单卡 GPU 与 nr_threads"
  confidence: "high"
---
## 原理与验证说明
VDAM 为单进程梯度更新架构，多 MPI 分配在启动阶段即会报错中断。
```

**（B）异常排错指南（`kb_type: diagnostic`）**：
```markdown
---
meta:
  id: "kb:cryoem.mask180_crosstalk@v1"
  name: "2D 类平均图边缘重影与相邻颗粒串扰排查指南"
  description: "针对高密度冰层下 2D 类平均图边缘发虚或出现邻近颗粒重影的定位、验证与掩模收缩恢复方案。"
  owner: "team:demo_structbio"
  access: "L2-P"
  sanitized: true
  state: "active"
  derived_from: ["run:apof_demo/run_06_r1", "run:apof_demo/run_06_r2", "trace:apof_demo/trace_01"]
spec:
  kb_type: "diagnostic"
  domain: "cryoem"
  applies_to: ["tool:relion.class2d@v5.0.1"]
  symptoms:
    - "2D 类平均图主颗粒外围出现环状模糊或第二颗影子"
    - "最佳分辨率停留在 7–9 A 难以收敛"
  root_causes:
    - { cause: "mask_diameter_A 设置过大，把相邻颗粒包入圆形掩模", verify_method: "对比粒子盒中颗粒实际间距与 mask 直径" }
  recovery_actions:
    - "按 20 A 步长收缩 mask_diameter_A（如 200 -> 180 A）新建运行对比，同时警惕过小（如 150 A）切掉边缘"
  confidence: "high"
---
## 正反例复盘摘要
在示范项目中，`mask=200 A` 存在边缘串扰（`run_06_r1` 淘汰），缩至 `180 A` 恢复清晰二级结构（`run_06_r2` 采纳），继续缩至 `150 A` 则切边失真（`run_06_r3` 淘汰）。
```

### 3.3 冷冻电镜场景辅助说明：项目开干前，静态资产在本体图谱的“什么地方、加什么”？

假设课题组准备启动 Apoferritin 单颗粒解析，管理员和研究员先在数据、工具、知识管理模块中登记好静态 MD。此时**还没有任何项目探索**，本体图谱的 **【静态资源域】** 会按以下位置精准长出基础骨架：

| 业务动作（写了什么 MD） | 本体图谱的【什么地方】 | 具体【加了什么节点、接口与边】 | 为什么要这样加（对用户的直接用处） |
| :--- | :--- | :--- | :--- |
| **1. 登记团队与智能体**<br>`team_members.md` + `AGENT.md` | **静态区 · 组织与主体子区** | • 加节点：`team:demo_structbio`、`user:pi_demo`、`user:researcher_a`、`agent:cryoem.spa_assistant@v1`<br>• 打接口标签：人和智能体均挂 **`Actor`** 接口<br>• 加边：`Team —has_member→ User` | 后续任何探索与审批，图谱都能准确识别是谁执行、谁有权限拍板。 |
| **2. 登记 60 张 EER 电影集**<br>`data_apof_60eer.md` | **静态区 · 数据子区** | • **1 份 MD 拆加 2 个节点**：先加 `Dataset (data:apof_demo_60eer)`，再展开 `snapshots[]` 加 **`DatasetSnapshot (data:apof_demo_60eer#snap_v1_60eer)`**<br>• 打接口标签：给快照节点挂 **`Artifact`** 接口（带 `contract: cryoem.movie_set@v1` 与 `tier: hot`）<br>• 加边：`Dataset —has_snapshot→ DatasetSnapshot` | 原始 8GB 电影文件留在对象存储，图谱里拆出最小可消费快照节点，后面项目第 1 步就能直接用 `based_on` 连过来。 |
| **3. 登记工具与串联守卫**<br>`tool_class2d.md` + `flow_extract_2d.md` | **静态区 · 工具与规则子区** | • 加节点：`Tool (tool:relion.class2d@v5.0.1)` 与 `FlowRule (flow:cryoem.extract_to_2d@v1)`<br>• 加边：`Tool —constrained_by→ FlowRule` | 不写死全流程图，只把“提取→2D 分类”的契约与硬守卫（如 VDAM 必须 `nr_mpi=1`）挂在工具旁，未来运行随时触发预检。 |
| **4. 登记只读标尺与已有避坑知识**<br>`rubric_g3.md` + `kb_vdam_mpi1.md` | **静态区 · 评判与知识子区** | • 加节点：`Rubric (rubric:cryoem.g3_class2d@v1)`（属性 `readonly: true` 锁死）与 `Knowledge (kb:cryoem.vdam_mpi1@v1)`<br>• 加边：`Rubric —evaluates_capability→ Tool`、`Knowledge —applies_to→ Tool` | 裁判标尺与避坑知识提前挂到对应工具上；后续调这个工具时，智能体沿图谱就能直接召回避坑规则、按只读标尺打分。 |

> **本阶段图谱状态一句话看懂**：此时静态资源域已经把“人/智能体（`Actor`）、可消费数据快照（`Artifact`）、带守卫的工具、只读标尺、避坑知识”各归其位并提前连好，**静待动态项目接入**。

---

## 第 4 章：动态探索“双层本体”规范（MD 标准模板 + 双层本体模型）

本章专门攻克探索型工作的核心痛点：**外层“探索节点与拓扑结构”自由增删插换改连线，叠加内层“同节点跑多次、跳最新选旧版、多分支并行与未知点临时合并”**。

### 4.1 双层解耦原理：外层管“节点结构演化”，内层管“不可变运行血缘”

```mermaid
flowchart TB
    PROJ["项目锚点: Project\n(立项目标 · 研究对象 · 权限边界)"]

    subgraph L1["外层：ExplorationNode 宏观拓扑演化层（管增/删/插/换/拆/改连线）"]
        direction LR
        N5["Node: node_05\n(state: active)"]
        N6["Node: node_06\n(state: active)"]
        N6X["Node: node_06_del\n(state: removed · 软删保留)"]
        N6OLD["Node: node_06_old\n(state: superseded · 被替换)"]
        N7A["Node: node_07a\n(分支A · active)"]
        N7B["Node: node_07b\n(分支B · active)"]
        N8["Node: node_08\n(合并点 · active)"]

        N6 -->|"flows_from"| N5
        N6X -.->|"flows_from (已撤销)"| N5
        N6 -.->|"replaces"| N6OLD
        N7A -->|"flows_from"| N6
        N7B -->|"flows_from"| N6
        N8 -->|"flows_from"| N7A
        N8 -->|"flows_from"| N7B
    end

    subgraph L2["内层：ExecutionRun 微观不可变运行层（管跑多次/选旧版/精确跨分支血缘）"]
        direction LR
        R5["Run: run_05_r1\n(adopted)"]
        R6_1["Run: run_06_r1\n(rejected)"]
        R6_2["Run: run_06_r2\n(adopted · 非最新被选)"]
        R6_3["Run: run_06_r3\n(rejected · 最新未选)"]
        R7A["Run: run_07a_r1\n(adopted)"]
        R7B["Run: run_07b_r1\n(adopted)"]
        R8["Run: run_08_r1\n(adopted · 多父合并)"]

        R6_1 -->|"based_on"| R5
        R6_2 ==>|"based_on"| R5
        R6_3 -.->|"based_on"| R5
        R6_2 -.->|"retry_of"| R6_1
        R6_3 -.->|"retry_of"| R6_2
        R7A ==>|"based_on (精确锁旧版r2)"| R6_2
        R7B ==>|"based_on (精确锁旧版r2)"| R6_2
        R8 ==>|"based_on"| R7A
        R8 ==>|"based_on"| R7B
    end

    N6 ==>|"active_run (主选指针指向 r2)"| R6_2
    R6_1 & R6_2 & R6_3 -.->|"belongs_to_node"| N6
    R7A -.->|"belongs_to_node"| N7A
    R7B -.->|"belongs_to_node"| N7B
    R8 -.->|"belongs_to_node"| N8
    L1 -.->|"均 belongs_to"| PROJ
```

### 4.2 动态探索域 6 类标准对象（`ObjectType`）

| 本体对象类型 | 主键格式 | 实现的接口 | 核心职责与关键属性 |
| :--- | :--- | :--- | :--- |
| **`Project`** | `proj:<id>` | `Evidence`, `GovernedAsset` | **项目锚点**：立项即定型，记录目标、研究对象前提、负责人/PI、DMP 与新人交接引导 |
| **`ExplorationNode`** *(外层节点)* | `node:<proj>/<nid>` | `Evidence`, `GovernedAsset` | **逻辑探索位置**：`node_kind (compute/experiment/design/literature/decision_gate/custom)`、`node_state (active/superseded/removed)`、可选主选指针 `active_run` |
| **`ExecutionRun`** *(内层运行)* | `run:<proj>/<rid>` | **`Artifact`**, `Evidence`, `GovernedAsset` | **不可变单次试跑**：锁定输入/参数/客观指标/产出指针；`outcome (candidate/adopted/rejected/removed)`、可选 `cost`；`tool_ref` 可选以兼容非计算探索 |
| **`Decision`** *(对比拍板)* | `choice:<proj>/<cid>` | `Evidence`, `GovernedAsset` | **多选一/分叉/剪枝决策**：按需创建；对照只读 `Rubric` 拍板采纳与淘汰，并切换 `Node.active_run` |
| **`AgentTrace`** *(操作轨迹)* | `trace:<proj>/<tid>` | `Evidence`, `GovernedAsset` | **智能体精炼交互轨迹**：双轨沉淀（全量原始 `.jsonl` 外置 + 正文精确行号锚点），三向挂接主体、静态依赖与动态产物 |
| **`EvolutionEvent`** *(演化事件)* | `evt:<proj>/<eid>` | `GovernedAsset` | **不可变拓扑与治理事件流**：完整记录节点增删插换改连线与治理操作，支持历史图谱回放 |

### 4.3 六种“节点变化”与四种“多次运行”的标准本体规则

#### （A）外层节点变化的 6 种标准模式（全部软演化、零物理删除）
1. **新增节点（`node_add`）**：新建 `Node`（`state: active`），建 `flows_from` 指向逻辑上游节点（起点可不连）；
2. **删除/撤销节点（`node_remove`）**：`Node.node_state` 置为 `removed`（其下历史 `Run` 均保留可查，复盘不丢现场）；
3. **中间插入节点（`node_insert`）**：新建 `Node_mid`，原 `Node_down —flows_from→ Node_up` 标为 `rewired`，新建 `Node_mid → Node_up` 与 `Node_down → Node_mid`；
4. **替换节点（`node_replace`）**：旧节点置 `superseded`，新节点建 `replaces → Node_old` 并接管后续连线；
5. **拆分/合并节点（`node_split` / `node_merge`）**：1 拆 2 时旧节点置 `superseded`，新节点连 `splits_from → Node_old`；2 合 1 时新节点连 `merges_from → [Node_1, Node_2]`；
6. **改接上游连线（`edge_rewire`）**：下游旧 `flows_from` 边标 `rewired`，新建 `flows_from` 指向更早的历史节点。

#### （B）内层多次运行与分支合并的 4 条黄金规则
1. **同节点跑多次绝不覆盖**：每次试跑新建 1 个 `ExecutionRun`，用 `belongs_to_node` 挂入同一个 `ExplorationNode`，用 `retry_of (M:1)` 串联参数迭代链；
2. **跳过最新选旧版**：由 `Decision` 拍板 `adopts → r2`、`rejects → r1, r3`，并将外层节点的 `active_run` 指针切换至 `r2`；
3. **精准血缘锁定（防后续重跑污染历史）**：下游 `Run` 的 **`based_on` 永远指向精确的上游 `Artifact`（具体的 `DatasetSnapshot` 或具体的某一次 `Run`，绝不模糊指向 `Node`）**；哪怕 `node_06` 明天又跑出 `r4`，已完成的 `run_07a_r1` 血缘纹丝不动；
4. **同节点多旧版分叉 & 任意未知点临时合并**：既支持同源分叉（`run_07a_r1` 与 `run_07b_r1` 均 `based_on → run_06_r2`），也支持从被淘汰旧版另拉试验分支（`based_on → run_06_r1`）；合并时在新节点 `Run` 中声明 `based_on: [run_07a_r1, run_07b_r1]` 即可在任意未知点合流。

### 4.4 零增负设计：5 字段极简起步与隐式建节点规则
* **日常 90% 探索只需新建 1 份 `run_*.md`（仅 5 个必填字段）**：`meta.id`、`meta.name`、`meta.description`、`explore.node_id`、`explore.based_on`；
* **本体隐式建节点**：若 `explore.node_id` 尚无显式 `node_*.md`，同步入图时自动隐式实例化对应 `ExplorationNode`（`state: active`），并沿 `based_on` 上游运行所属节点自动推导外层 `flows_from` 边；
* **按需显式写 `node_*.md`**：仅在事前规划节点、记录复杂环节假设或执行替换/拆分/删除/改连线时单独编写。

### 4.5 动态主体标准 MD 模板大全

#### 4.5.1 项目档案（`project.md` · 立项即定型）
```markdown
---
meta:
  id: "proj:apof_demo"
  name: "Apoferritin 单颗粒高分辨解析示范项目"
  description: "基于 60 张 EER 示范电影验证多轮 2D 试错、选旧版、双分支合并与轨迹沉淀闭环。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T11:00:00+08:00"
  access: "L1-V"
  state: "active"
features:
  domain: "cryoem"
  description: "研究对象：高对称性 Apoferritin 球状蛋白（约 440 kDa，直径 ~130 A），目标获得 <= 3.0 A 初始重构。"
  keywords:
    symmetry: { value: "O", description: "八面体对称性" }
    target_resolution: { value: "<=3.0A", description: "项目目标分辨率" }
spec:
  pi: "user:pi_demo"
  lead: "user:researcher_a"
  dmp:                              # 轻量数据管理约定（借鉴 GB/T 46406—2025）
    retention_policy: "采纳主干产物长期留存；淘汰分支物理大文件结题前清理，MD 与本体节点永久保留"
    deliverables: ["清洗后粒子堆栈快照", "最终重构图", "全过程双层本体血缘与复盘报告"]
---
## 新人快速接手 3 步引导
1. 先看本体宏观 `ExplorationNode` 拓扑图，了解当前生效主干节点与已撤销节点；
2. 展开各节点 `active_run` 与对应 `choice_*.md`，掌握为什么跳过旧参数或分叉合并；
3. 按 `rubric:cryoem.g3_class2d@v1` 与关联排错知识接续后续分析。
```

#### 4.5.2 探索节点（`node_*.md` · 按需显式声明）
```markdown
---
meta:
  id: "node:apof_demo/node_06"
  name: "2D 颗粒清洗"
  description: "通过多轮二维分类剔除坏颗粒与冰污染，为后续双分支筛选提供高质量粒子堆栈。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T09:00:00+08:00"
  access: "L1-V"
  state: "active"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"              # compute | experiment | design | literature | decision_gate | custom
  node_state: "active"              # active | superseded | removed
  flows_from: ["node:apof_demo/node_05"]
  replaces: null                    # 替换旧节点时填旧 node ID
  splits_from: null                 # 拆分自旧节点时填旧 node ID
  active_run: "run:apof_demo/run_06_r2"   # 当前主选运行指针（由 Decision 拍板更新）
---
## 节点假设与目标
预期通过调节掩模直径与类别数，在保留 >= 30,000 颗粒前提下使主类分辨率优于 6.0 A。
```

#### 4.5.3 单次运行（`run_*.md` · 极简 5 字段版 & 完整协作版）

**（A）第一档极简起步版（日常探索仅填 5 字段即可入图）**：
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

**（B）第二/三档完整协作归档版**：
```markdown
---
meta:
  id: "run:apof_demo/run_06_r2"
  name: "2D 颗粒清洗第 2 次试跑 (mask=180)"
  description: "基于 run_06_r1 收缩掩模直径至 180 A，消除相邻颗粒串扰，获得 14 个清晰主类。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T10:15:00+08:00"
  access: "L1-V"
  state: "active"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", session: "sess_01", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_06"
  based_on: ["run:apof_demo/run_05_r1"]
  retry_of: "run:apof_demo/run_06_r1"
  outcome: "adopted"                # candidate | adopted | rejected | removed
  experience:                       # 纯可选，不强迫手填
    motivation: "r1 在 mask=200 A 时边缘存在邻近颗粒重影"
    reason: "180 A 刚好包住完整颗粒且剔除邻近干扰"
spec:
  tool_ref: "tool:relion.class2d@v5.0.1"      # 非计算/方案探索可省略
  flow_ref: "flow:cryoem.extract_to_2d@v1"
  params: { mask_diameter_A: 180, nr_classes: 50, use_vdam: true, nr_mpi: 1 }
  metrics:
    best_res_A: { value: 4.8, unit: "A", direction: "lower_is_better", description: "最佳类平均分辨率" }
    selected_particles: { value: 41200, unit: "particles", direction: "higher_is_better", description: "入选有效颗粒数" }
  cost: { gpu_hours: 0.4, duration_min: 24 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_06_r2/run_it025_data.star"
  contract: "cryoem.class2d_result@v1"
  hash_mode: "sha256"
  hash: "sha256:example_7a91b2e4"
  tier: "hot"
---
## 客观观察与诊断
14 个主要类别二级结构锐利，无邻近重影，通过 `rubric:cryoem.g3_class2d@v1` 全部自动与人工检查项。
```

#### 4.5.4 对比与决策（`choice_*.md` · 按需编写，切换 `active_run`）
```markdown
---
meta:
  id: "choice:apof_demo/choice_03"
  name: "node_06 三轮 2D 清洗对比拍板（跳过最新 r3 选 r2）"
  description: "对照只读标尺 G3 对比 r1/r2/r3 三次试跑，决定采纳非最新的 r2 并切换 node_06 主选指针。"
  owner: "user:researcher_a"
  created_at: "2026-12-21T14:20:00+08:00"
  access: "L1-V"
  trace: { user: "user:researcher_a", agent: "agent:cryoem.spa_assistant@v1", approved_by: "user:researcher_a" }
explore:
  project_id: "proj:apof_demo"
  target_node_id: "node:apof_demo/node_06"
  rubric_ref: "rubric:cryoem.g3_class2d@v1"
  candidates: ["run:apof_demo/run_06_r1", "run:apof_demo/run_06_r2", "run:apof_demo/run_06_r3"]
  adopted: ["run:apof_demo/run_06_r2"]
  rejected: ["run:apof_demo/run_06_r1", "run:apof_demo/run_06_r3"]
---
## 横向对比表
| 运行 ID | 掩模直径 | 最佳分辨率 | 保留颗粒数 | 人工判读 | 结论 |
| :--- | :---: | :---: | :---: | :--- | :---: |
| `run_06_r1` | 200 A | 7.4 A | 43,000 | 邻近颗粒重影 | 淘汰 |
| **`run_06_r2`** | **180 A** | **4.8 A** | **41,200** | **二级结构锐利、视角全** | **采纳 (active_run)** |
| `run_06_r3` *(最新)* | 150 A | 5.9 A | 22,500 | 切掉颗粒外缘、颗粒数不达标 | 淘汰 |
```

#### 4.5.5 智能体操作轨迹（`trace_*.md` · 双轨沉淀 + 行号锚点 + 三向挂边）
```markdown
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
  consults: ["kb:cryoem.vdam_mpi1@v1", "rubric:cryoem.g3_class2d@v1"]    # 静态依赖边
  invokes: ["tool:relion.class2d@v5.0.1"]                               # 静态工具调用边
  produces: ["run:apof_demo/run_06_r2", "choice:apof_demo/choice_03"]   # 动态产物边（也可指向 Node / Event）
spec:
  cost: { llm_tokens_in: 18400, llm_tokens_out: 3200, tool_calls: 6 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/traces-raw/apof_demo/sess_01.jsonl"         # 全量原始调用流指针
  description: "完整 Prompt、工具入参/出参与标准错误输出原始日志"
  tier: "cold"
---
## 关键交互脉络与行号锚点
1. **报错拦截**：首次提交误设 `nr_mpi=4` 触发报错，详见原始日志 `sess_01.jsonl#L118-L142`；智能体召回 `kb:cryoem.vdam_mpi1@v1` 修正为 `nr_mpi=1`；
2. **调参建议**：对比 `run_06_r1` 边缘重影，建议收缩掩模至 180 A 并执行 `run_06_r2`（`sess_01.jsonl#L290-L335`）；
3. **辅助拍板**：对照只读 `rubric:cryoem.g3_class2d@v1` 输出三轮对比表，由 `user:researcher_a` 最终批准采纳 `run_06_r2`。
```

#### 4.5.6 演化事件分片（`EvolutionEvent` · 适配对象存储的不可变微事件）
对象存储不支持多端安全原地追加同一个 `ops.jsonl`，实时运行态采用不可变微事件分片 `ops/<ts>_<eid>.json`（结题归档时可自动拼接为单文件 `ops.jsonl` + 速览表 `ledger.tsv`）：

```json
{
  "id": "evt:apof_demo/evt_20261221_009",
  "ts": "2026-12-21T14:21:00+08:00",
  "project_id": "proj:apof_demo",
  "op": "run_adopt",
  "target": "run:apof_demo/run_06_r2",
  "target_node": "node:apof_demo/node_06",
  "by": "user:researcher_a",
  "via_trace": "trace:apof_demo/trace_01",
  "detail": "依据 choice_03 跳过最新 r3 采纳 r2，切换 node_06.active_run"
}
```

**标准 `op` 枚举（13 类，覆盖外层拓扑演化 + 内层运行治理）**：
* **外层拓扑演化**：`node_add` · `node_insert` · `node_remove` · `node_replace` · `node_split` · `node_merge` · `edge_rewire`
* **内层运行与治理**：`run_add` · `run_adopt` · `choice_record` · `handoff` · `file_purge` · `asset_promote`

### 4.6 冷冻电镜场景辅助说明：边做边改节点、跑 3 次选旧版、双分支合并，本体图谱里“哪一层加什么、改什么”？

接续第 3 章，项目 `proj:apof_demo` 立项并跑完前置粒子提取（外层 `node_05`，内层 `run_05_r1`）后，进入最典型的非线性探索阶段。下面按时间顺序拆解 **5 个真实操作**，一眼看懂外层（`Node`）和内层（`Run`）分别是怎么动的：

| 业务操作步骤（研究员做了什么） | 本体图谱的【什么地方动了】 | 具体【加了什么 / 改了什么】 | 解决了什么传统痛点 |
| :--- | :--- | :--- | :--- |
| **动作 1：直接开始 2D 清洗第 1 次试跑**<br>只写了 1 份 5 字段 `run_06_r1.md`（`mask=200`，填 `node_id: node_06`） | **外层自动补节点 + 内层加运行** | • **外层**：检测到 `node_06` 尚不存在，自动隐式加节点 `ExplorationNode (node_06, state=active)`，并加边 `node_06 —flows_from→ node_05`<br>• **内层**：加节点 `ExecutionRun (run_06_r1, outcome=candidate)`，加边 `belongs_to_node → node_06` 与 `based_on → run_05_r1` | 一线不用先手工建节点再建运行，写 1 份极简 MD 就自动长出双层结构。 |
| **动作 2：临时插了个“强低通滤波”试验节点，验证无用后删掉**<br>新建 `node_06_del` 试跑后放弃 | **只改外层状态 + 追加事件（不物理删）** | • **外层**：加 `node_06_del`（`flows_from → node_05`）；决定放弃时**不删除该节点**，仅把 `node_06_del.node_state` 改为 **`removed`**<br>• **演化事件区**：加 1 条 `EvolutionEvent (op: node_remove, target: node_06_del)` | 默认主干视图可把 `removed` 节点折叠隐藏保持清爽，结题复盘时又能完整查出当初为何撤销。 |
| **动作 3：同一个节点 `node_06` 调参数又跑了 `r2 (mask=180)` 和 `r3 (mask=150)`** | **外层完全不动！只在内层追加** | • **外层**：**不新建 `Node`**（宏观画布依然只有 1 个干净的 `node_06`）<br>• **内层**：在 `node_06` 下再加 2 个不可变节点 `run_06_r2`、`run_06_r3`，均连 `belongs_to_node → node_06` 和 `based_on → run_05_r1`，并额外连调参链 **`run_06_r3 —retry_of→ run_06_r2 —retry_of→ run_06_r1`** | 彻底消除“跑 5 次主图就多 5 个同级节点糊成一团”的问题；宏观只看环节、点开才看多次试跑。 |
| **动作 4：对比 3 次结果，跳过最新 `r3`，拍板选用旧版 `r2`**<br>写 `choice_03.md` | **内层加决策 + 外层切主选指针** | • **内层**：加 `Decision (choice_03)`，加边 `adopts → run_06_r2`、`rejects → run_06_r1 & run_06_r3`、`evaluated_by → rubric:g3_class2d@v1`；同步把 `r2.outcome` 改为 `adopted`、`r1/r3` 改为 `rejected`<br>• **外层**：把 `node_06` 的 **`active_run` 主选指针指向 `run_06_r2`** | 清晰回答“同一个节点跑多次、怎么选非最新旧版继续”，且 `r1/r3` 淘汰现场永久留存。 |
| **动作 5：从 `r2` 拉出严苛/宽松两条分支，最后在未知点 `node_08` 合并** | **外层加 3 节点拓扑 + 内层锁精确多父血缘** | • **外层**：加 `node_07a`、`node_07b`（均 `flows_from → node_06`）与 `node_08`（两条 `flows_from` 分别指 `node_07a` 和 `node_07b`）<br>• **内层**：加 `run_07a_r1`、`run_07b_r1`，**两者的 `based_on` 都精准锁死旧版 `run_06_r2`**（哪怕 `node_06` 明天再跑 `r4` 也不会污染这里！）；合并时加 `run_08_r1`，其 **`based_on` 同时连出 2 条边指向 `run_07a_r1` 和 `run_07b_r1`** | 既看清宏观分叉与合流路线，又保证每一次运行的数据血缘精确无歧义、无环可溯。 |

---

## 第 5 章：全域整合、映射契约与对外赋能规范

### 5.1 消除静态与动态 4 大断层的核心机理
1. **消除输入类型断层**：`data.md` 1→N 拆出 `DatasetSnapshot`，与动态 `ExecutionRun` 共同实现 **`Interface: Artifact`** → 从起点静态快照到多分支合并全程收敛为唯一强类型边 `based_on (M:N, 无环)`；
2. **消除刚性规则与柔性探索断层**：静态 `FlowRule` 不写死全流程图，只做局部契约与守卫；动态 `Node/Run` 自由演化，运行时通过 `uses_tool / validated_by / evaluated_by` 按需挂接静态规则与只读 `Rubric`；
3. **消除人机主体与轨迹断层**：`User` 与 `Agent@ver` 共同实现 **`Interface: Actor`**；`AgentTrace` 作为三向粘合节点，同时连接人机主体、静态知识/工具与动态 `Node/Run/Choice/Event`；
4. **消除单向消耗断层**：`Project`、`ExplorationNode`、`ExecutionRun`（含失败尝试）、`Decision`、`AgentTrace` 共同实现 **`Interface: Evidence`**；静态主体通过 `derived_from` 映射出 4 条显式回流边，供下一个项目直接消费并反查历史证据。

### 5.2 三个跨界抽象接口（`Interfaces`）

| 抽象接口 | 实现该接口的对象类型 | 公共契约属性 |
| :--- | :--- | :--- |
| **`Artifact`** *(可消费产物)* | `DatasetSnapshot`、`ExecutionRun` | `artifact_id`、`contract`、`storage_uri`、`tier` |
| **`Actor`** *(执行主体)* | `User`、`Agent` | `actor_id`、`actor_type`、`role`、`approve_scopes` |
| **`Evidence`** *(可溯源依据)* | `Project`、`ExplorationNode`、`ExecutionRun`、`Decision`、`AgentTrace` | `evidence_id`、`project_id`、`access`、`summary` |

### 5.3 全域标准关系总表（4 组 18 条 `LinkTypes`）

| 分组 | 关系名 (`LinkType`) | 起点 → 终点 | 基数 | 核心本体约束 |
| :--- | :--- | :--- | :---: | :--- |
| **A. 静态内部** | `has_member` | `Team` → `User` | 1:N | 组织归属 |
| | `has_snapshot` | `Dataset` → `DatasetSnapshot` | 1:N | 1 份 `data.md` 展开为两级节点 |
| | `constrained_by` | `Tool` → `FlowRule` | M:N | 局部接口契约与守卫 |
| | `applies_to` | `Knowledge` → `Tool / Dataset` | M:N | 规则/排错适用边界 |
| | `supersedes` | 同类静态对象 → 旧版对象 | M:1 | 版本演进，旧版不删 |
| **B. 静态→动态** | `based_on` *(起点)* | `ExecutionRun` → `Artifact (Snapshot)` | M:N | 上游 `tier != purged`；契约匹配 |
| | `uses_tool` | `ExecutionRun` → `Tool@ver` | M:1 | 可选；若填须锁死版本号 |
| | `validated_by` | `ExecutionRun` → `FlowRule` | M:N | 串联契约校验记录 |
| | `evaluated_by` | `Decision / Run` → `Rubric` | M:N | 目标 `Rubric.readonly == true` |
| | `guided_by` / `consults` | `Run / Trace` → `Knowledge / Rubric` | M:N | 记录参考的历史规则与排错知识 |
| | `executed_by` / `approved_by` | `Node/Run/Decision/Trace` → `Actor` | M:N | `approved_by` 须具备对应审批权 |
| **C. 动态双层内部** | `belongs_to` | `Node/Run/Decision/Trace/Event` → `Project` | N:1 | 项目归属与权限边界 |
| | `flows_from` / `replaces` / `splits_from` | `ExplorationNode` → `ExplorationNode` | M:N | 外层宏观拓扑演化边（支持 `rewired` 状态） |
| | `belongs_to_node` / `active_run` | `ExecutionRun` ↔ `ExplorationNode` | N:1 / 1:1 | 双层挂接边（`active_run` 须归属该节点） |
| | `based_on` *(过程)* | `ExecutionRun` → `Artifact (Run)` | M:N | **强约束：严格无环（DAG）** |
| | `retry_of` | `ExecutionRun` → `ExecutionRun` | M:1 | 须同属一个 `Project` 与 `ExplorationNode` |
| | `compares` / `adopts` / `rejects` | `Decision` → `ExecutionRun` | M:N | `adopts` 与 `rejects` 互斥 |
| | `produces` | `AgentTrace` → `Node/Run/Decision/Event` | 1:N | 轨迹与动态产物三向焊死 |
| **D. 动态→静态** | `generated_by` | 新 `DatasetSnapshot` → `ExecutionRun` | 1:1 | 新静态快照供下个项目 `based_on` |
| | `promoted_from` | 新 `Tool` → `ExecutionRun` | 1:N | 新模型/脚本晋升工具库 |
| | `distilled_from` | 新 `FlowRule` → `Project` | 1:N | 成熟路线沉淀为串联规则 |
| | `derived_from` | 新 `Knowledge` → `Evidence` | M:N | 正反例 `Run`/`Decision`/`Trace` 反哺知识 |

### 5.4 MD ↔ 本体映射与字段级分区真源契约

| MD 文件（对象存储） | 映射粒度 | 映射的本体对象与边 | 读写真源边界 |
| :--- | :---: | :--- | :--- |
| `team_members.md` / `data_*.md` | **1 → N** | `Team`+`User` / `Dataset`+`DatasetSnapshot` | **MD → 本体单向主真源**：名称、描述、特征、参数、失效边界、客观指标、原始路径、正文内容 |
| `AGENT.md` / `tool_*.md` / `flow_*.md` / `rubric_*.md` / `kb_*.md` / `project.md` | 1 → 1 | 对应静态或项目对象 + `derived_from` 回流边 | 已有数据/工具/知识管理模块统一以 MD 为底层读写协议 |
| `node_*.md` *(按需)* | 1 → 1 | `ExplorationNode` + 拓扑演化边 | **本体 → MD 受控回写**：仅限 `node_state`、`active_run`、`explore.outcome`、`meta.access`、`ref.tier`、`approved_by` 与文末 `## 事后批注` |
| `run_*.md` *(日常 5 字段)* | **1 → 1 (+隐式1)** | `ExecutionRun` (+ 自动隐式 `ExplorationNode`) + `based_on`/`retry_of` | 同步须基于对象版本/哈希幂等执行；回写须带乐观锁与来源标记防止覆盖与循环同步 |
| `choice_*.md` / `trace_*.md` / `ops/*.json` | 1 → 1 | `Decision` / `AgentTrace` / `EvolutionEvent` | MD 正文同步挂载至对应本体节点供精准回读与语义召回 |

### 5.5 三大对外赋能标准语义视图契约
1. **P0 · 智能体协同与轨迹反哺视图**：支持“图谱精准定位（对象/边/只读标尺）→ 按需精读对应 MD 正文 → 走合法动作契约提交 `Node/Run/Choice` → 双轨沉淀 `AgentTrace` 入图并量化评测 `Agent@ver` 演进”；
2. **P1 · 跨团队脱敏复用视图**：严格按 `L2-P / L2-V` 权限视图投影（自动隐藏私有 `ref.uri` 且核验 `sanitized: true`），开放相似项目特征召回、跨项目工具采纳率与算力成本（`cost`）分析、以及带溯源的排错知识库；
3. **P2 · 外部业务系统与合规交付视图**：基于 `adopted` 主干子图与关联的静态快照、工具版本、`AgentTrace` 人机边界，提供标准血缘查询契约，并一键输出论文 Methods 溯源包、`W3C PROV` / `RO-Crate` 与结题三件套汇交清单。

### 5.6 冷冻电镜场景辅助说明：静态、动态与智能体轨迹怎么连成闭环？MD 和本体各自改哪儿？

接续第 4 章，把前面分开的“静态区”和“动态双层区”彻底打通，并看清智能体沉淀、双向真源与结题反哺在图谱的**什么地方加了什么**：

| 闭环场景动作 | 本体图谱的【什么地方】 | 具体【加了什么边 / 改了什么 / 谁同步给谁】 | 对业务与智能体的直接价值 |
| :--- | :--- | :--- | :--- |
| **1. 探索起点吃静态数据 + 调用静态工具校验** | **跨界桥接区（静态 ↔ 动态内层）** | • 第 1 步 `run_03_r1` 加边 **`based_on → data:apof_demo_60eer#snap_v1_60eer`**（因双方均实现 `Artifact` 接口，起点到终点无缝连成同一条 `based_on` 链）<br>• `run_06_r2` 加边 **`uses_tool → tool:relion.class2d@v5.0.1`** 与 **`validated_by → flow:extract_to_2d@v1`** | 查任何一张最终电镜图，顺着 `based_on` 一键就能追回原始 60 张 EER 快照与精确工具版本。 |
| **2. 智能体帮排错并协助跑完 `r2`，沉淀交互轨迹** | **轨迹粘合位（同时连静态区 + 动态区）** | • 加节点 `AgentTrace (trace_01)`（原始全量日志留在对象存储 `traces-raw/sess_01.jsonl`，正文带行号锚点）<br>• **同时加 3 组跨界边**：① 连主责 `executed_by → agent:spa_assistant@v1` & `approved_by → user:researcher_a`；② 连静态依赖 `consults → kb:vdam_mpi1` & `rubric:g3`、`invokes → tool:relion.class2d`；③ 连动态产物 **`produces → run_06_r2 & choice_03`** | 轨迹不再是孤立聊天记录——平台可直接统计某版智能体的采纳率、看过哪条知识救回了报错，支撑智能体持续进化。 |
| **3. 真源分工演示：研究员改 MD vs. PI 在本体审批** | **MD（对象存储）↔ 本体双向边界** | • 研究员补充 `run_06_r2.md` 的观察说明 → **对象存储 MD 单向同步更新**本体 `run_06_r2` 的描述与正文挂载<br>• PI 在本体平台审批通过“清理 `r1/r3` 物理大文件并晋升知识为 `L2-P`” → **仅由本体受控回写** `run_06_r1/r3.md` 的 `ref.tier: purged` 与新知识的 `access: L2-P`、`approved_by: user:pi_demo`（绝不动锁定正文） | 两边各管各的字段，彻底杜绝“改 MD 冲掉审批状态”或“平台回写冲毁人工记录”。 |
| **4. 结题成果与踩坑教训回流静态库（服务下个新项目）** | **静态资源域（新增节点 + 回流边）** | • 在静态数据区新增快照 **`data:apof_clean#snap_v2`**（挂 `Artifact` 接口），加回流边 **`generated_by → run_08_r1`**<br>• 在静态知识区新增排错知识 **`kb:mask180_crosstalk@v1`**（过 6 项脱敏清单、`sanitized: true`、`access: L2-P`），加 3 条回流边 **`derived_from → run_06_r1 (反例), run_06_r2 (正例), trace_01 (纠偏轨迹)`** | **闭环完成**：下个新项目启动时，静态区的新快照可直接被新项目 `based_on` 消费；其他课题组遇到 2D 边缘重影，跨组 `L2-P` 视图与智能体立刻自动召回这条带完整正反例溯源的排错知识。 |

> 以上第 3、4、5 章的分步微场景共同构成了完整的冷冻电镜图谱演进过程；对应的完整 MD 实例片段与终态全景闭环图汇总见 [第 7 章](#第-7-章端到端完整实战样例冷冻电镜单颗粒分析)。

---

## 第 6 章：统一字段字典、联合一致性校验与脱敏发布清单

### 6.1 统一核心字段字典与三档必填矩阵
*(标识：`M` = 必填，`O` = 选填)*

| 键路径 | 类型 | 一档(极简) | 二档(协作) | 三档(归档) | 合法枚举 / 格式约定与本体映射 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `meta.id` | string | **M** | **M** | **M** | 带语义前缀，全局唯一（本体节点主键） |
| `meta.name` | string | **M** | **M** | **M** | 人类可读简洁名称 |
| `meta.description` | string | **M** | **M** | **M** | 1–3 句语义摘要（≤100 字），供目录与大模型召回 |
| `meta.owner` | string | O | **M** | **M** | `team:<id>` 或 `user:<id>` |
| `meta.created_at` | string | O | **M** | **M** | ISO-8601 时间戳 |
| `meta.access` | enum | O | O | **M** | `L0 \| L1-0 \| L1-P \| L1-V \| L2-0 \| L2-P \| L2-V`（默认 `L1-V`） |
| `meta.state` | enum | O | O | **M** | `draft \| active \| deprecated \| superseded \| removed` |
| `meta.supersedes` | string | O | O | O | 旧版同主体 ID → `supersedes` 边 |
| `meta.derived_from` | list | O | O | O | 静态资产回流依据（`Evidence` IDs）→ 回流边 |
| `meta.trace` | object | O | **M** | **M** | `{ user, agent, session, approved_by }` → `Actor` 边 |
| `features.domain` | string | O | **M** | **M** | 小写英文领域标识（如 `cryoem`、`materials`、`ml`） |
| `features.numeric` / `keywords` | map | O | O / **M** | O / **M** | 数值特征（量化领域按需）+ 离散关键词特征 |
| `ref.storage_or_protocol` | enum | O | **M** | **M** | `object_storage \| ssh_disk \| local_fs \| physical_sample \| cli_package \| http_api \| mcp_tool \| python_inline \| gui_interactive \| md_agent_bundle` |
| `ref.uri` / `hash` / `tier` | string/enum | O | **M**/O/O | **M**/**M**/**M** | 外部指针、`sha256`/`perceptual_manifest`、`hot \| cold \| purged` |
| `explore.node_id` | string | **M** *(Run)* | **M** | **M** | 归属外层节点 `node:<proj>/<nid>`（不存在则隐式建节点） |
| `explore.node_kind` / `node_state` | enum | O | **M** *(Node)* | **M** | `compute\|experiment\|design\|literature\|decision_gate\|custom`；`active\|superseded\|removed` |
| `explore.active_run` | string | O | O | O | `Node` 当前主选运行 ID → `active_run` 指针 |
| `explore.based_on` | list | **M** *(Run)* | **M** | **M** | 精确指向 `Artifact`（`data:#snap` 或 `run:` IDs）→ `based_on` |
| `explore.retry_of` | string | O | O | O | 同节点前序运行 ID → `retry_of` |
| `explore.outcome` | enum | O | **M** *(Run)* | **M** | `candidate \| adopted \| rejected \| removed` |
| `explore.consults` / `invokes` / `produces` | list | O | **M** *(Trace)* | **M** | `AgentTrace` 三向挂边字段 |
| `spec.cost` | object | O | O | O | 可选资源开销（`gpu_hours / llm_tokens / lab_cost_cny / duration_min`） |
| `extras` | map | O | O | O | 任意兜底项，建议采用 `{ value, description }` |

### 6.2 MD + 本体图谱联合 12 条一致性校验规则
1. **主键唯一性**：全局作用域内不得出现重复 `meta.id`，且前缀必须匹配所属对象类型；
2. **三档必填合规**：所有 MD 至少满足一档必填，入共享视图须满足三档必填；
3. **跨对象引用可解析**：`node_id`、`based_on`、`retry_of`、`tool_ref`、`rubric_ref`、`derived_from`、`consults/invokes/produces` 均须在本体中存在目标节点（或处于有序延迟补链队列）；
4. **`based_on` 严格无环（DAG）**：沿 `ExecutionRun` 的 `based_on` 边严禁成环，且目标必须实现 `Artifact` 接口；
5. **`retry_of` 同域约束**：`retry_of` 目标须同属一个 `Project` 与同一个 `ExplorationNode`；
6. **`active_run` 归属约束**：`Node.active_run` 指向的 `Run` 必须满足 `belongs_to_node == 该 Node`，且状态不为 `removed`；
7. **上游产物可用性**：新建 `Run` 引用上游 `Artifact` 时，上游 `tier` 不得为 `purged`；
8. **只读标尺防篡改**：所有 `Rubric` 须声明 `spec.readonly: true`，探索期内禁止修改核心阈值；
9. **核心客观事实锁定**：已完成 `Run` 的输入、参数、客观指标与原始哈希受写保护，仅允许更新受控状态字段；
10. **串联守卫强制校验**：存在匹配 `FlowRule` 时，违反 `severity: hard_block` 守卫的运行必须拦截；
11. **软演化零物理删除**：`Node` 撤销或替换须保留节点与历史 `Run` 供溯源，禁止物理抹除；
12. **演化事件合法性**：所有 `EvolutionEvent` 必须具备合法 `op` 枚举、有效目标主键与 `Actor` 归属。

### 6.3 `L1 → L2-P / L2-V` 跨组脱敏发布 6 项强制检查清单
1. **剥离私有路径与主机名**：清除内部 IP、私密服务器别名、私有桶名与本地绝对路径（`L2-P` 须隐藏私有 `ref.uri`）；
2. **零凭据扫描**：严禁包含 API Key、SSH 密钥、Token、密码或内网鉴权串；
3. **敏感业务实体脱敏**：未发表靶点、专有配方、真实人员姓名与保密项目代号替换为公开占位符或泛化类别；
4. **私有证据降级**：`derived_from` 指向 `L1` 私有运行或轨迹时，对外视图仅暴露脱敏后的指标摘要与统计结论；
5. **显式脱敏标记**：文件头必须打上 `meta.sanitized: true`；
6. **审批留痕闭合**：须由具备跨组发布权限的 `User`（如 PI）在 `approved_by` 与 `EvolutionEvent (asset_promote)` 中签批留痕。

---

## 第 7 章：端到端完整实战样例（冷冻电镜单颗粒分析）

本样例完整串联：**静态资产入图 → 外层节点撤销（`node_06_del`）→ `node_06` 3 次试跑跳最新 `r3` 选旧版 `r2` → 从 `r2` 双分支并行并在 `node_08` 临时合并 → `trace_01` 三向挂接 → 新数据快照 `snap_v2` 与排错知识 `kb:mask180_crosstalk` 带血缘回流静态库**。

### 7.1 关键 MD 片段对照（补充第 3/4 章已展示的 `data`/`run_06_r2`/`choice_03`/`trace_01`）

**（1）被撤销的外层节点 `node_06_del.md`（软删保留现场）**：
```markdown
---
meta:
  id: "node:apof_demo/node_06_del"
  name: "2D 前额外低通滤波试验（已撤销）"
  description: "尝试在 2D 分类前额外做强低通滤波，验证后发现损失高分辨细节，已撤销该节点。"
explore:
  project_id: "proj:apof_demo"
  node_kind: "compute"
  node_state: "removed"             # 软删：默认拓扑图可折叠，复盘视图完整可查
  flows_from: ["node:apof_demo/node_05"]
---
试跑 1 次后确认无增益反而损失二级结构信号，撤销本节点，保留记录防后人重复踩坑。
```

**（2）未知点多父合并运行 `run_08_r1.md`（同时消费双分支产物）**：
```markdown
---
meta:
  id: "run:apof_demo/run_08_r1"
  name: "双分支粒子去重合并与联合验证"
  description: "合并分支 A（严苛高锐度）与分支 B（稀缺取向补全）的颗粒集合并去重，兼顾分辨率与取向完整度。"
explore:
  project_id: "proj:apof_demo"
  node_id: "node:apof_demo/node_08"
  based_on: ["run:apof_demo/run_07a_r1", "run:apof_demo/run_07b_r1"]   # 多父 M:N 合并
  outcome: "adopted"
spec:
  metrics: { merged_particles: 46800, orientation_completeness: 0.94 }
ref:
  storage_or_protocol: "object_storage"
  uri: "s3://example-bucket/apof_demo/run_08_r1/merged_particles.star"
  contract: "cryoem.particle_stack@v1"
  tier: "hot"
---
合并后既保留了分支 A 的高锐度主视角，又补齐了分支 B 的侧视角，随后晋升为静态快照 `data:apof_clean#snap_v2`。
```

### 7.2 全域双层本体串联实例图（MD 同步入图后的完整闭环全景）

```mermaid
flowchart TB
    subgraph S_IN["一、静态资源域（既有静态实例 · 跨项目共享）"]
        direction LR
        DS0["Dataset\ndata:apof_demo"]
        SNAP1["DatasetSnapshot\ndata:apof#snap_v1\n[实现: Artifact]"]
        TOOL1["Tool\ntool:relion.class2d@v5.0.1"]
        FLOW1["FlowRule\nflow:extract_to_2d@v1"]
        RUB1["Rubric (只读)\nrubric:g3_class2d@v1"]
        KB1["Knowledge (已有)\nkb:vdam_mpi1@v1"]
        U1["User: researcher_a\n[实现: Actor]"]
        AG1["Agent: spa_assistant@v1\n[实现: Actor]"]

        DS0 -->|"has_snapshot"| SNAP1
        TOOL1 -.->|"constrained_by"| FLOW1
        KB1 -.->|"applies_to"| TOOL1
    end

    PROJ["项目锚点: Project (proj:apof_demo) [实现: Evidence]"]
    PROJ -->|"owned_by"| U1

    subgraph D_NODE["二、动态外层：ExplorationNode 宏观拓扑演化层（管增/删/插/换/分叉/合并）"]
        direction LR
        N5["Node: node_05\n粒子提取 (active)"]
        N6X["Node: node_06_del\n额外滤波试验 (removed · 软删保留)"]
        N6["Node: node_06\n2D颗粒清洗 (active)"]
        N7A["Node: node_07a\n分支A: 严苛筛选 (active)"]
        N7B["Node: node_07b\n分支B: 宽松补全 (active)"]
        N8["Node: node_08\n双分支合并 (active)"]

        N6 -->|"flows_from"| N5
        N6X -.->|"flows_from (已撤销)"| N5
        N7A -->|"flows_from"| N6
        N7B -->|"flows_from"| N6
        N8 -->|"flows_from"| N7A
        N8 -->|"flows_from"| N7B
    end

    subgraph D_RUN["三、动态内层：ExecutionRun 不可变运行 + Decision + AgentTrace"]
        direction TB
        R5["Run: run_05_r1 (adopted)\n[Artifact, Evidence]"]
        R6_1["Run: run_06_r1\nmask=200 (rejected)\n[Artifact, Evidence]"]
        R6_2["Run: run_06_r2\nmask=180 (adopted · 选旧版)\n[Artifact, Evidence]"]
        R6_3["Run: run_06_r3\nmask=150 (rejected · 最新未选)\n[Artifact, Evidence]"]
        CH3["Decision: choice_03\n3选1拍板选 r2\n[Evidence]"]
        R7A["Run: run_07a_r1 (adopted)\n[Artifact]"]
        R7B["Run: run_07b_r1 (adopted)\n[Artifact]"]
        R8["Run: run_08_r1 (adopted)\n双分支合并 [Artifact, Evidence]"]
        TR1["AgentTrace: trace_01\n智能体交互与调参轨迹\n[Evidence]"]

        R6_1 -->|"based_on"| R5
        R6_2 ==>|"based_on"| R5
        R6_3 -.->|"based_on"| R5
        R6_2 -.->|"retry_of"| R6_1
        R6_3 -.->|"retry_of"| R6_2
        R7A ==>|"based_on (锁旧版r2)"| R6_2
        R7B ==>|"based_on (锁旧版r2)"| R6_2
        R8 ==>|"based_on (多父合并)"| R7A
        R8 ==>|"based_on (多父合并)"| R7B
        CH3 -->|"adopts"| R6_2
        CH3 -.->|"rejects"| R6_1
        CH3 -.->|"rejects"| R6_3
        TR1 -->|"produces"| R6_2
        TR1 -->|"produces"| CH3
    end

    subgraph S_OUT["四、回流沉淀至静态资源域（供下个项目直接复用 · 闭环完成）"]
        direction LR
        SNAP2["新 DatasetSnapshot\ndata:apof_clean#snap_v2\n[实现: Artifact -> 下个项目 based_on]"]
        KB2["新 Knowledge (排错知识)\nkb:mask180_crosstalk@v1"]
    end

    R5 ==>|"based_on (起点直连静态Artifact)"| SNAP1
    R5 -.->|"belongs_to_node"| N5
    R6_1 & R6_2 & R6_3 -.->|"belongs_to_node"| N6
    N6 ==>|"active_run (主选指针)"| R6_2
    R7A -.->|"belongs_to_node"| N7A
    R7B -.->|"belongs_to_node"| N7B
    R8 -.->|"belongs_to_node"| N8

    R6_2 -->|"uses_tool"| TOOL1
    R6_2 -->|"validated_by"| FLOW1
    CH3 -->|"evaluated_by (只读)"| RUB1

    TR1 -->|"executed_by"| AG1
    TR1 -->|"approved_by"| U1
    TR1 -->|"consults"| KB1
    TR1 -->|"invokes"| TOOL1

    SNAP2 ==>|"generated_by"| R8
    KB2 ==>|"derived_from (反例+正例+轨迹)"| R6_1
    KB2 ==>|"derived_from"| R6_2
    KB2 ==>|"derived_from"| TR1
```

---

## 第 8 章：全生命周期 6 步 SOP 与对象存储分区参考

### 8.1 项目全生命周期 6 步操作手册（SOP）

| 阶段 | 具体动作 | MD 协议层产出 | 本体图谱层联动变化 | 填写档位 |
| :--- | :--- | :--- | :--- | :---: |
| **第 1 步：立项建档** | 明确目标、研究对象前提、负责人/PI 与权限；按特征检索相似项目与排错知识 | `project.md` | 建 `Project` 锚点节点 + `owned_by` 边 | 一/二档 |
| **第 2 步：关联静态资产** | 在管理模块或 MD 侧登记原始数据快照、关键工具与只读标尺（已有则直接复用 ID） | `data_*.md` / `tool_*.md` / `rubric_*.md` | 建/复用静态节点，展开 `DatasetSnapshot (Artifact)` | 二档 |
| **第 3 步：双层探索与演进** | 每次正式尝试新建 `run_*.md`（指定 `node_id` 与 `based_on`）；节点增删插换时写 `node_*.md` 或记演化事件 | `run_*.md` + 按需 `node_*.md` + `ops/*.json` | 自动隐式/显式建 `Node` 拓扑边 + 不可变 `Run` 血缘边 + `EvolutionEvent` | **一档起步**（5 字段） |
| **第 4 步：横向对比与拍板** | 同节点多轮试跑或分支抉择时，对照只读 `Rubric` 写对比决策 | `choice_*.md` | 建 `Decision` 节点与 `adopts/rejects` 边，受控回写 `outcome` 与 `Node.active_run` | 二档 |
| **第 5 步：轨迹沉淀与空间清理** | 智能体会话结束双轨落盘轨迹；清理未采纳运行的大物理文件并将 `tier` 置为 `purged` | `trace_*.md` + `traces-raw/*.jsonl` | 建 `AgentTrace` 三向边；保留节点与 MD 永不删除 | 二档 |
| **第 6 步：结题复盘与脱敏回流** | 导出全景双层图谱与交付包；新数据、新工具、成熟规则与正反经验过 6 项脱敏清单并经 PI 审批回流静态库 | 带 `derived_from` 与 `sanitized: true` 的静态 MD | 建立 `generated_by / promoted_from / distilled_from / derived_from` 回流边，开放 `L2-P/V` 赋能 | 三档 |

### 8.2 四大长效运转闭环
1. **相似特征与排错召回闭环**：量化领域综合 `numeric + keywords`，非量化领域按 `keywords + description`，结合本体关系一键定位历史相似项目与排错轨迹；
2. **PI 治理、人才传承与学术合规闭环**：按项目或分支聚合 `cost` 及时止损；通过 `Project` 三步引导与双层视图消除离组断层；沿 `adopted` 主干自动输出论文 Methods、AI 贡献声明与结题汇交包；
3. **智能体轨迹驱动进化闭环**：按 `Agent@ver` 聚合 `AgentTrace` 的采纳率、试错轮次与人工纠偏频率，直接驱动 `AGENT.md` 与 `Knowledge` 迭代升级；
4. **低成本存储与跨项目复利闭环**：外部物理大文件冷热分级清理但永久保留 MD 与本体血缘节点，结题成果带证据回流静态库，供后续项目直接复用。

### 8.3 对象存储可选分区参考（非强制规范）

```text
s3://<bucket>/
├── private-l0/<user_id>/              # 个人草稿区（禁止同步公共本体）
├── workspace-l1/
│   ├── org/                           # 团队/人员与智能体 MD 组装包
│   ├── assets/                        # 跨项目静态主体：data/ tools/ flows/ rubrics/ knowledge/
│   └── projects/<proj_id>/            # project.md + nodes/ + runs/ + choices/ + traces/ + ops/*.json
├── shared-l2/                         # 经 6 项脱敏清单核验的 L2-P / L2-V 对外共享副本
└── traces-raw/<proj_id>/              # 智能体全量原始调用流 *.jsonl（配置生命周期热转冷）
```

---

## 附录：参考标准清单与七角色评审裁决索引

### A.1 国内外参考标准与理论来源

| 标准 / 经典体系 | 本规范吸收的核心设计 | 刻意未照搬的部分 |
| :--- | :--- | :--- |
| **Palantir Foundry Ontology 模型** | `ObjectType`、`Interface`、`LinkType`、`Action` 契约与运营语义分层 | 绑定特定商业软件的产品 UI 与专有引擎细节 |
| **VisTrails** *(Scheidegger et al., 2008)* & **W3C PROV** | 将“外层工作流拓扑演化（`Node` + `EvolutionEvent`）”与“内层执行血缘（`Run` + `based_on`）”解耦建模 | RDF/OWL 三元组繁琐语法与专有图形引擎 |
| **Git DAG 父指针模型** | 多父合并、跳过最新回溯旧版、不可变快照理念 | 失败直接 `reset` 抹除现场的做法 |
| **IBIS** *(Kunz & Rittel, 1970)* & **ADR (MADR)** | 按需编写的轻量对比决策记录（`Decision`） | — |
| **IEEE 2791—2020 (BioCompute Object)** & **Workflow Run RO-Crate** | `error_domain` 失效边界、核心客观事实锁定、结题可复现打包语义 | 冗长纯 JSON / JSON-LD 手写格式 |
| **GB/T 43707—2025**《科学数据溯源元数据》 | 数据集、活动、执行实体三维溯源语义 | 关系库/XML 全量编目格式 |
| **GB/T 46406—2025**《科研项目数据管理指南》 | `project.md` 轻量数据管理约定（DMP） | 行政审批流程表单 |
| **GB/T 39912—2021** / **GB/T 35294—2017** / **GB/T 46207—2025** | 结题三件套汇交、学术数据引用 `citation`、带前缀持久标识 | 强绑定特定数据中心或注册机构 |
| **GB/T 43697** & **GB/T 45288.2—2025** | 数据分类分级双门禁脱敏、大模型辅助评测三轨裁判 | 重型平台网关与行政合规模板 |
| **T/CSTM 00796—2022** & **MLCommons Croissant** / **Model Cards** | 原始数据与实物试样建档（`physical_sample`）、多快照数据集与模型限制声明 | 专有数据库表单与 JSON-LD |
| **Anthropic `SKILL.md` / MCP** · **Google A2A** · **OpenClaw** · **Karpathy `autoresearch`** · **Cursor `.mdc`** · **Dagster** | 三级阅读纪律、MD 定义智能体与角色隔离、只读标尺防刷分、条件召回知识、以数据契约为串联锚点 | 重型 RPC/服务端与丢弃失败尝试 |

### A.2 七角色交叉评审核心裁决索引
完整的两轮 8 项核心争议与裁决过程详见 [ontology_md_7role_review.md](./design_rationale.md)，关键裁决摘要：
1. 动态探索拆为外层 `ExplorationNode`（结构演化）+ 内层 `ExecutionRun`（精确不可变血缘），并用 `active_run` 衔接，防止跨分支血缘串乱；
2. 通过隐式建节点规则，一线日常试跑仅填 5 个核心字段即可合法入图，零增负；
3. `ExplorationNode.node_kind` 与可选 `tool_ref` 保障非计算、假设推演、湿实验与方案类探索同等适用；
4. 用 `Artifact / Actor / Evidence` 三个抽象接口 + 18 条显式关系彻底消除静态与动态 4 大断层；
5. 智能体轨迹采用“原始 `.jsonl` 外置 + 精炼 `trace_*.md` 三向入图”双轨沉淀，反哺知识与智能体迭代；
6. 字段级分区真源（MD 管声明内容与锁定事实、本体仅受控回写审定与治理状态）消除多端覆盖冲突。
