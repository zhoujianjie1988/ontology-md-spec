# Changelog

All notable changes to `ontology-md-spec` are documented in this file.

## [1.0.0] - 2026-12-22

### Added
- **Self-Contained Specification (`spec/v1.0/specification.md`)**:
  - Dual-view architecture uniting **Markdown Protocol Layer** (object-storage backed, 4-part YAML frontmatter, 3-tier progressive authoring, 7-level `L0~L2-V` access) with **Operational Ontology Graph Layer**.
  - **Dual-Layer Exploration Ontology Model**: Decouples macro topological evolution (`ExplorationNode` with 6 soft-evolution patterns: add/remove/insert/replace/split/rewire + `active_run`) from micro immutable execution lineage (`ExecutionRun` with `based_on` DAG, `retry_of`, non-latest selection, ad-hoc branching & multi-parent merging), while keeping Tier-1 authoring at just **5 required fields** via implicit node creation.
  - **4-Disconnect Elimination & Closed-Loop Feedback**: 3 cross-domain abstract interfaces (`Artifact`, `Actor`, `Evidence`), 4 groups of 18 typed `LinkTypes`, 3-way `AgentTrace` precipitation, and explicit dynamic-to-static promotion links (`derived_from` / `generated_by` / `promoted_from` / `distilled_from`).
  - Progressive Cryo-EM scenario walkthroughs embedded directly in Chapters 3, 4, and 5, plus full end-to-end instance walkthrough in Chapter 7 and 6-step Lifecycle SOP in Chapter 8.
- **Machine-Readable Ontology Schema (`ontology/`)**: `interfaces.yaml`, `object_types.yaml`, `link_types.yaml`, `md_mapping.yaml`, and LLM-oriented `INDEX.md`.
- **7-Role Design Rationale (`spec/v1.0/design_rationale.md`)**: Consolidated 3-round, 7-role cross-review minutes (Architect, Ontology Expert, Data Expert, Standards Expert, LLM/Agent Expert, Cross-Domain End-User, Research PI).
- **Ready-to-Use Templates (`templates/`)**: Tier-1 minimal 5-field run template (`00_minimal_run.md`), 8 static entity templates, and 6 dynamic dual-layer templates (including object-storage-safe `evolution_event.json`).
- **Checklists & Automated Validator (`checklists/`, `tools/validate_spec.py`)**: 12 unified MD + Ontology consistency rules, 6-point `L2-P` de-identification checklist, and runnable Python validator.
- **End-to-End Reference Example (`examples/cryoem_apof/`)**: Fully de-identified Cryo-EM SPA walkthrough covering static assets, soft-deleted node, 3-run retry skipping latest `r3` for `r2`, parallel branching & ad-hoc merge, 3-way `AgentTrace`, `ops/*.json` event shards, and promoted static dataset snapshot & diagnostic knowledge.
