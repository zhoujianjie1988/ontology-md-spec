# Dual-Layer Ontology + Markdown Asset & Exploration Specification (`ontology-md-spec`)

[![Version](https://img.shields.io/badge/spec-v1.0.0-blue.svg)](spec/v1.0/specification.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)
[![Chinese](https://img.shields.io/badge/docs-简体中文-red.svg)](README.md)

> **A domain-agnostic, dual-view specification uniting object-storage-backed Markdown protocols with an Operational Ontology Graph for human + AI Agent collaborative research and exploratory workflows.**

`ontology-md-spec` treats **Markdown** and the **Ontology Graph** as isomorphic dual views of the same domain model:
- **Markdown Protocol Layer (Object Storage)**: Unified 4-part YAML frontmatter + human/LLM-readable prose serving humans, AI Agents, and existing Data / Tool / Knowledge management modules.
- **Operational Ontology Graph Layer**: 15 standardized `ObjectTypes` (9 static + 6 dynamic), 3 cross-domain `Interfaces` (`Artifact`, `Actor`, `Evidence`), and 4 groups of 18 typed `LinkTypes` uniting static assets, dual-layer exploration, and 3-way `AgentTrace` precipitation.

## Key Innovations
1. **Dual-Layer Exploration Ontology**: Cleanly separates **macro topological evolution** (`ExplorationNode`: add, soft-remove, insert, replace, split, rewire + `active_run`) from **micro immutable execution lineage** (`ExecutionRun`: multi-run retries via `retry_of`, non-latest selection, parallel branching, and ad-hoc multi-parent merging via acyclic `based_on`).
2. **Zero Extra Authoring Burden**: Daily exploration starts with just **5 required fields** in a single `run_*.md` (`meta.id`, `meta.name`, `meta.description`, `explore.node_id`, `explore.based_on`); missing `ExplorationNode` instances are implicitly materialized by the ontology mapping rule.
3. **4-Disconnect Elimination & Closed-Loop Feedback**: Unifies static snapshots and dynamic runs via `Interface: Artifact`, humans and agents via `Interface: Actor`, and all positive/negative exploration records via `Interface: Evidence`—enabling new snapshots, tools, flow rules, and diagnostic knowledge to promote back into static registries with full provenance.
4. **3-Way `AgentTrace` Precipitation**: Stores raw logs externally (`traces-raw/*.jsonl` with line anchors) while precipitating structured `AgentTrace` nodes linked simultaneously to `Actor`, consulted static `Knowledge`/`Tool`/`Rubric`, and produced `Node`/`Run`/`Decision`.

## Repository Layout
- **[spec/v1.0/specification.md](spec/v1.0/specification.md)** — Complete self-contained v1.0 Specification (Chinese, 8 Chapters + Appendix, with progressive Cryo-EM scenarios in Chapters 3, 4, and 5)
- **[spec/v1.0/design_rationale.md](spec/v1.0/design_rationale.md)** — 7-Role, 3-Round Expert Cross-Review Minutes
- **[ontology/](ontology/INDEX.md)** — Machine- & human-readable Ontology Schema (`interfaces.yaml`, `object_types.yaml`, `link_types.yaml`, `md_mapping.yaml`)
- **[templates/](templates/INDEX.md)** — Ready-to-copy Markdown & JSON templates (`00_minimal_run.md`, 8 static, 6 dynamic)
- **[examples/cryoem_apof/](examples/cryoem_apof/project_apof_demo/summary_graph.md)** — End-to-end Cryo-EM SPA dual-layer walkthrough
- **[checklists/](checklists/)** — 12 Unified Consistency Rules & 6-Point `L2-P` De-identification Checklist
- **[tools/validate_spec.py](tools/validate_spec.py)** — Runnable Python consistency & de-identification validator

## Quick Validation
```bash
python3 tools/validate_spec.py
```

## License
Released under the [Apache License 2.0](LICENSE).
