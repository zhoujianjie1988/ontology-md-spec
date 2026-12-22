# Contributing to `ontology-md-spec`

感谢关注并参与 `ontology-md-spec`（「MD + 本体图谱」双层资产管理与探索式工作流设计规范）的共建！

## 欢迎贡献的方向
1. **跨领域双层实战样例（`examples/<domain>_<case>/`）**：例如生物信息学、药物化学、AI 模型微调、材料实验（含 `physical_sample`）、软件架构预研等；
2. **本体平台适配器参考映射**：将 `ontology/*.yaml` 映射至主流本体平台或图数据库（如 Foundry / Neo4j / DuckDB）的无侵入参考转换脚本；
3. **校验工具增强（`tools/validate_spec.py`）**：补充更细粒度的契约校验或自动 Mermaid 图谱生成能力；
4. **文档与双语完善**：改进中英文表达、补充跨领域场景说明。

## 提交前强制核对清单
提交 Pull Request 前，请确保满足以下 4 条质量红线：
1. **通过联合一致性校验**：在仓库根目录运行 `python3 tools/validate_spec.py`，必须 0 报错通过；
2. **通过 6 项脱敏红线**：详见 [checklists/deidentification_checklist.md](checklists/deidentification_checklist.md)，严禁包含真实内网地址、SSH 凭据、API Key、真实个人标识或未公开敏感数据；
3. **不破坏极简起步体验**：任何对模板的扩展均不得增加第一档日常探索的必填字段门槛（维持 `run_*.md` 5 个核心必填字段）；
4. **保持通用设计规范定位**：严禁将具体行业步骤写死为顶层 `ObjectType`，也不混入单一商业软件的产品 UI 操作说明。
