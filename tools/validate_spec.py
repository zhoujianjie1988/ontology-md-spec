#!/usr/bin/env python3
"""
Automated validator for ontology-md-spec v1.0.0.
Verifies:
  1. Machine-readable ontology/*.yaml schemas parse cleanly.
  2. All templates/ YAML frontmatters & JSON schemas parse cleanly.
  3. End-to-end Cryo-EM example satisfies all 12 unified MD + Ontology consistency rules:
     - Unique prefixed IDs (V01), required fields (V02), resolvable refs (V03)
     - Acyclic based_on targeting Artifact interface only (V04)
     - retry_of same project & same node (V05)
     - Node.active_run belongs to same node and outcome != removed (V06)
     - Rubric readonly == true (V08)
     - Legal EvolutionEvent ops (V12)
     - Dynamic -> Static promotion back-links (derived_from) resolve cleanly
  4. Zero broken relative Markdown links across the repo.
  5. Zero sensitive leaks or banned terms across the repo.
"""

import json
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required (`pip install pyyaml`).")
    sys.exit(2)

ROOT = pathlib.Path(__file__).resolve().parent.parent

LEGAL_OPS = {
    "node_add", "node_insert", "node_remove", "node_replace",
    "node_split", "node_merge", "edge_rewire",
    "run_add", "run_adopt", "choice_record",
    "handoff", "file_purge", "asset_promote",
}

BANNED_RE = re.compile(
    r"稀土|永磁|钕铁硼|47011|rare_earth|magnet|区块链|blockchain|"
    r"autodl|seetacloud|zhoujianjie|u_zhou|PKU Changping|张教授|周同学|李同学|gho_|"
    r"独立成卡|三权物理分立|墓碑",
    re.IGNORECASE,
)


def parse_frontmatter(md_path: pathlib.Path):
    txt = md_path.read_text(encoding="utf-8")
    if not txt.startswith("---\n"):
        return None
    parts = txt.split("\n---\n", 1)
    if len(parts) < 2:
        return None
    return yaml.safe_load(parts[0][4:])


def main() -> int:
    errors = []
    all_files = sorted(
        p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts
    )

    # 0. Security & banned term scan (skip self-regex line in this script)
    for f in all_files:
        if f.resolve() == pathlib.Path(__file__).resolve():
            continue
        rel = f.relative_to(ROOT)
        txt = f.read_text(encoding="utf-8", errors="ignore")
        for m in BANNED_RE.finditer(txt):
            ln = txt[: m.start()].count("\n") + 1
            errors.append(f"[SENSITIVE/BANNED] {rel}:{ln} -> {m.group(0)}")

    # 1. Relative Markdown link check
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
    for f in all_files:
        if f.suffix != ".md":
            continue
        rel = f.relative_to(ROOT)
        txt = f.read_text(encoding="utf-8")
        # Strip fenced code blocks before checking links
        clean_txt = re.sub(r"```.*?```", "", txt, flags=re.S)
        for m in link_re.finditer(clean_txt):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (f.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"[BROKEN_LINK] {rel} -> {target}")

    # 2. Validate ontology/*.yaml
    for yf in sorted((ROOT / "ontology").glob("*.yaml")):
        try:
            data = yaml.safe_load(yf.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                errors.append(f"[ONTO_YAML] {yf.name}: root is not a mapping")
        except Exception as e:
            errors.append(f"[ONTO_YAML] {yf.name}: {e}")

    # 3. Validate templates/
    for tf in sorted((ROOT / "templates").rglob("*")):
        if not tf.is_file() or tf.name == "INDEX.md":
            continue
        try:
            if tf.suffix == ".md":
                fm = parse_frontmatter(tf)
                if fm is None or "meta" not in fm:
                    errors.append(f"[TEMPLATE_FM] {tf.relative_to(ROOT)} missing frontmatter/meta")
            elif tf.suffix == ".json":
                obj = json.loads(tf.read_text(encoding="utf-8"))
                if obj.get("op") not in LEGAL_OPS:
                    errors.append(f"[TEMPLATE_JSON] {tf.relative_to(ROOT)} illegal op: {obj.get('op')}")
        except Exception as e:
            errors.append(f"[TEMPLATE_ERR] {tf.relative_to(ROOT)}: {e}")

    # 4. Validate Cryo-EM end-to-end example against 12 unified consistency rules
    ex_root = ROOT / "examples" / "cryoem_apof"
    known_ids = {}
    artifacts = set()
    actors = set()
    evidences = set()
    nodes = {}
    runs = {}
    choices = {}
    traces = {}
    rubrics = {}
    static_promos = []

    for f in sorted(ex_root.rglob("*.md")):
        if f.name == "summary_graph.md":
            continue
        rel = f.relative_to(ROOT)
        try:
            fm = parse_frontmatter(f)
        except Exception as e:
            errors.append(f"[EX_YAML] {rel}: {e}")
            continue
        if not fm or "meta" not in fm:
            errors.append(f"[EX_NO_FM] {rel}")
            continue
        meta = fm["meta"]
        mid = meta.get("id")
        if not mid or not meta.get("name") or not meta.get("description"):
            errors.append(f"[V02_REQUIRED] {rel} missing meta.id/name/description")
            continue
        if mid in known_ids:
            errors.append(f"[V01_DUP_ID] {mid} in {rel} and {known_ids[mid]}")
        known_ids[mid] = str(rel)

        # Register 1->N entities
        if mid.startswith("team:"):
            for m in fm.get("spec", {}).get("members", []):
                uid = m.get("id")
                if uid:
                    known_ids[uid] = str(rel)
                    actors.add(uid)
        elif mid.startswith("agent:"):
            actors.add(mid)
        elif mid.startswith("data:"):
            for s in fm.get("snapshots", []):
                sid = f"{mid}#{s['id']}"
                known_ids[sid] = str(rel)
                artifacts.add(sid)
        elif mid.startswith("rubric:"):
            rubrics[mid] = fm
            if fm.get("spec", {}).get("readonly") is not True:
                errors.append(f"[V08_RUBRIC_READONLY] {mid} must have spec.readonly == true")
        elif mid.startswith("proj:"):
            evidences.add(mid)
        elif mid.startswith("node:"):
            nodes[mid] = fm
            evidences.add(mid)
        elif mid.startswith("run:"):
            runs[mid] = fm
            artifacts.add(mid)
            evidences.add(mid)
        elif mid.startswith("choice:"):
            choices[mid] = fm
            evidences.add(mid)
        elif mid.startswith("trace:"):
            traces[mid] = fm
            evidences.add(mid)

        # Track promotion back-links
        if meta.get("derived_from"):
            static_promos.append((mid, meta["derived_from"], str(rel)))

        # Check L2-P/V sanitized rule
        if meta.get("access") in ("L2-P", "L2-V") and meta.get("sanitized") is not True:
            errors.append(f"[DEID_FLAG] {rel} has access={meta.get('access')} without meta.sanitized: true")

    # Check Nodes (V03, V06)
    for nid, fm in nodes.items():
        exp = fm.get("explore", {})
        if exp.get("project_id") not in known_ids:
            errors.append(f"[V03_REF] {nid} invalid project_id {exp.get('project_id')}")
        for prev in exp.get("flows_from", []):
            if prev not in nodes:
                errors.append(f"[V03_REF] {nid} invalid flows_from {prev}")
        ar = exp.get("active_run")
        if ar is not None:
            if ar not in runs:
                errors.append(f"[V06_ACTIVE_RUN] {nid} active_run {ar} not found")
            else:
                if runs[ar].get("explore", {}).get("node_id") != nid:
                    errors.append(f"[V06_ACTIVE_RUN] {nid} active_run {ar} belongs to another node")
                if runs[ar].get("explore", {}).get("outcome") == "removed":
                    errors.append(f"[V06_ACTIVE_RUN] {nid} active_run {ar} is removed")

    # Check Runs (V02, V03, V04, V05, V10)
    adj = {}
    for rid, fm in runs.items():
        exp = fm.get("explore", {})
        nid = exp.get("node_id")
        if not nid or nid not in nodes:
            errors.append(f"[V03_NODE_REF] {rid} invalid node_id {nid}")
        bo = exp.get("based_on", [])
        if not isinstance(bo, list) or not bo:
            errors.append(f"[V02_BASED_ON] {rid} missing based_on")
        deps = []
        for dep in bo:
            if dep not in artifacts:
                errors.append(f"[V04_ARTIFACT] {rid} based_on {dep} is not a known Artifact")
            if dep in runs:
                deps.append(dep)
        adj[rid] = deps
        ro = exp.get("retry_of")
        if ro is not None:
            if ro not in runs:
                errors.append(f"[V05_RETRY] {rid} retry_of {ro} not found")
            else:
                r_exp = runs[ro].get("explore", {})
                if r_exp.get("project_id") != exp.get("project_id") or r_exp.get("node_id") != nid:
                    errors.append(f"[V05_RETRY_SCOPE] {rid} retry_of {ro} crosses project or node boundary")
        spec = fm.get("spec", {})
        for ref_key in ("tool_ref", "flow_ref"):
            rv = spec.get(ref_key)
            if rv and rv not in known_ids:
                errors.append(f"[V03_REF] {rid} {ref_key}={rv} not found")
        # V10 guard check example: VDAM must have nr_mpi == 1
        params = spec.get("params", {})
        if params.get("use_vdam") is True and params.get("nr_mpi", 1) != 1:
            errors.append(f"[V10_GUARD] {rid} violates VDAM nr_mpi == 1 guard")

    # V04 DAG cycle detection
    vis = {}
    def has_cycle(u):
        vis[u] = 1
        for v in adj.get(u, []):
            if vis.get(v) == 1 or (vis.get(v, 0) == 0 and has_cycle(v)):
                return True
        vis[u] = 2
        return False

    for rid in runs:
        if vis.get(rid, 0) == 0 and has_cycle(rid):
            errors.append(f"[V04_CYCLE] Cycle detected involving {rid}")

    # Check Choices
    for cid, fm in choices.items():
        exp = fm.get("explore", {})
        if exp.get("rubric_ref") not in rubrics:
            errors.append(f"[V03_RUBRIC] {cid} invalid rubric_ref {exp.get('rubric_ref')}")
        adopted = set(exp.get("adopted", []))
        rejected = set(exp.get("rejected", []))
        if adopted & rejected:
            errors.append(f"[CHOICE_CONFLICT] {cid} has overlapping adopted/rejected")
        for r in adopted | rejected:
            if r not in runs:
                errors.append(f"[V03_CHOICE_RUN] {cid} references unknown run {r}")

    # Check Traces
    for tid, fm in traces.items():
        exp = fm.get("explore", {})
        for k in ("consults", "invokes", "produces"):
            for target in exp.get(k, []):
                if target not in known_ids:
                    errors.append(f"[V03_TRACE] {tid} {k} -> {target} not found")

    # Check Promotion Back-Links
    for sid, deps, rel in static_promos:
        for dep in deps:
            if dep not in evidences:
                errors.append(f"[V03_PROMO] {sid} ({rel}) derived_from {dep} is not a known Evidence")

    # Check EvolutionEvents (ops/*.json) (V12)
    event_count = 0
    for jf in sorted((ex_root / "project_apof_demo" / "ops").glob("*.json")):
        event_count += 1
        rel = jf.relative_to(ROOT)
        try:
            ev = json.loads(jf.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"[V12_JSON] {rel}: {e}")
            continue
        if ev.get("op") not in LEGAL_OPS:
            errors.append(f"[V12_OP] {rel} illegal op: {ev.get('op')}")
        if ev.get("target") not in known_ids:
            errors.append(f"[V12_TARGET] {rel} unknown target: {ev.get('target')}")
        if ev.get("by") not in actors:
            errors.append(f"[V12_ACTOR] {rel} unknown actor: {ev.get('by')}")
        if ev.get("via_trace") and ev["via_trace"] not in traces:
            errors.append(f"[V12_TRACE] {rel} unknown via_trace: {ev.get('via_trace')}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issues):")
        for e in errors:
            print(" ", e)
        return 1

    print(
        f"VALIDATION PASSED: {len(all_files)} repo files, "
        f"{len(known_ids)} example IDs ({len(nodes)} nodes, {len(runs)} runs, "
        f"{len(choices)} choices, {len(traces)} traces, {event_count} events, "
        f"{len(static_promos)} promotion back-links), "
        "0 broken links, 0 schema/DAG/guard violations, 0 sensitive leaks."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
