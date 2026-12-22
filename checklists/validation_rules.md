# MD + 本体图谱联合 12 条一致性校验规则

本清单将原有纯 MD 文件校验与本体图谱拓扑/接口约束合二为一，可由自动化脚本（参考 [tools/validate_spec.py](../tools/validate_spec.py)）或同步网关在入图前强制执行。

| 编号 | 规则名称 | 校验对象 | 严格判定条件 | 违反处理 |
| :---: | :--- | :--- | :--- | :--- |
| **V01** | **全局主键唯一与前缀合规** | 所有 MD & `ops/*.json` | `meta.id` 全局唯一，且前缀必须与所属对象类型严格匹配（如 `data:`、`tool:`、`node:`、`run:`、`choice:`、`trace:`、`evt:`） | 阻断入图 |
| **V02** | **三档必填合规** | 所有 MD | 日常运行至少满足一档 5 必填字段（`meta.id/name/description` + `explore.node_id/based_on`）；团队协作满足二档；跨组共享满足三档 | 阻断或提示补全 |
| **V03** | **跨对象引用可解析** | 所有关系引用字段 | `node_id`、`based_on`、`retry_of`、`tool_ref`、`flow_ref`、`rubric_ref`、`derived_from`、`consults/invokes/produces` 均能解析到已有节点（允许通过两阶段延迟队列补链；`node_id` 允许隐式建节点） | 进待补链队列或告警 |
| **V04** | **`based_on` 严格无环（DAG）** | `ExecutionRun` | 沿 `ExecutionRun.based_on` 构成的有向图严禁存在环路，且所有目标必须实现 **`Artifact`** 接口（`DatasetSnapshot` 或 `ExecutionRun`） | 强拦截 |
| **V05** | **`retry_of` 同域约束** | `ExecutionRun` | `retry_of` 目标必须与当前运行同属一个 `Project` 且同属一个 `ExplorationNode` | 强拦截 |
| **V06** | **`active_run` 归属合法** | `ExplorationNode` | `Node.active_run` 指向的 `Run` 必须满足 `belongs_to_node == 该 Node`，且 `Run.outcome != removed` | 强拦截 |
| **V07** | **上游产物可用性** | 新建 `ExecutionRun` | 引用上游 `Artifact` 时，上游 `tier` 不得为 `purged`（物理大文件未清理） | 强拦截 |
| **V08** | **只读标尺防篡改** | `Rubric` | 所有 `Rubric` 必须声明 `spec.readonly: true`，探索期内禁止修改自动阈值与核心评判项 | 强拦截 |
| **V09** | **核心客观事实锁定** | 已完成 `ExecutionRun` | 完成后禁止修改输入、`node_id`、参数、客观指标与原始哈希；本体仅允许受控回写 `outcome`、`tier`、`access`、`approved_by` 与事后批注 | 拒绝覆写 |
| **V10** | **串联守卫强制校验** | `ExecutionRun` + `FlowRule` | 匹配 `FlowRule` 时，违反 `severity: hard_block` 守卫（如 VDAM 时 `nr_mpi > 1`）的运行必须拦截 | 强拦截 |
| **V11** | **外层软演化零物理删除** | `ExplorationNode` | 节点撤销/替换仅允许更新 `node_state` 为 `removed` / `superseded` 并保留其下历史 `Run`，严禁物理抹除 | 强拦截 |
| **V12** | **演化事件合法性** | `EvolutionEvent` (`ops/*.json`) | 必须包含有效 `id`、`ts`、`project_id`、`op`（13 类标准枚举之一）、`target` 与有效 `by`（`Actor`） | 阻断入图 |
