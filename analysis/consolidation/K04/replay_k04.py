#!/usr/bin/env python3
"""Rebuild both neutral plans and verify the source quotes for the K04 report."""

import argparse
import csv
import functools
import hashlib
import heapq
import json
import os
from collections import Counter, defaultdict
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote as urlquote


SOURCE = "0d2986aa7aeba37d9f40a87f31aae860998838cc"
BASE = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
PUBLIC_REPO = "https://github.com/Samsen879/a303656"
CONSOLIDATION = Path("analysis/consolidation")
SEED = CONSOLIDATION / "_seed"
TASK = CONSOLIDATION / "K04"
INPUTS = {
    "K03c/ledger.jsonl": "33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c",
    "K03c/exceptions-final.json": "aa3a255058fd905ebcb005b5b212356aaca9dd8688b812ce63e7bc5769c5e433",
    "W1/pair-decisions.jsonl": "9700e78224ae1356444ee65233007a2ac0e3e9289c67ba6f360afa290704fdd3",
}
GENERATED = (
    "spine.json", "spine.dot", "spine.mmd", "spine_table.md", "route_frontier.json",
    "integration_plan.json", "SPINE_REPORT.md", "quote_sources.jsonl", "validation.json",
)
WAVE3 = 3736


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(*args, input_data=None):
    return subprocess.check_output(("git", *args), input=input_data)


def pinned_inputs():
    result = {}
    for name, checksum in INPUTS.items():
        data = git("show", f"{SOURCE}:{CONSOLIDATION / name}")
        require(hashlib.sha256(data).hexdigest() == checksum, f"Input hash mismatch: {name}")
        result[name] = data
    manifest = json.loads(git("show", f"{SOURCE}:{SEED}/manifest.json"))
    require(manifest["base_commit"] == BASE == manifest["snapshot"]["main"], "Baseline mismatch")
    return result, manifest


def closure_of(spine, graph):
    reached = set(spine)
    pending = list(spine)
    while pending:
        for dependency in graph[pending.pop()]:
            if dependency not in reached:
                reached.add(dependency)
                pending.append(dependency)
    return reached


def topological_order(scope, graph):
    degree = dict.fromkeys(scope, 0)
    dependents = defaultdict(list)
    for parent in scope:
        for target in graph[parent]:
            if target in scope:
                degree[parent] += 1
                dependents[target].append(parent)
    ready = [pr for pr, count in degree.items() if count == 0]
    heapq.heapify(ready)
    ordered = []
    while ready:
        target = heapq.heappop(ready)
        ordered.append(target)
        for parent in dependents[target]:
            degree[parent] -= 1
            if degree[parent] == 0:
                heapq.heappush(ready, parent)
    require(len(ordered) == len(scope), f"Cycle blocks topological sort: {sorted(scope - set(ordered))}")
    return ordered


def exact_refs(rows, scope, fetch):
    refs = sorted({rows[pr][key] for pr in scope for key in ("head_sha", "merge_base")} | {BASE})
    require(all(re.fullmatch(r"[0-9a-f]{40}", ref) for ref in refs), "Invalid exact SHA in inputs")
    results = git("cat-file", "--batch-check=%(objectname) %(objecttype)",
                  input_data="".join(f"{ref}\n" for ref in refs).encode("ascii"))
    missing = []
    for ref, result in zip(refs, results.decode("ascii").splitlines(), strict=True):
        if result == f"{ref} missing":
            missing.append(ref)
        else:
            require(result == f"{ref} commit", f"Expected an exact commit: {result}")
    if fetch and missing:
        args = "".join(f"{ref}:refs/k04/source/{ref}\n" for ref in missing)
        git("fetch", "--no-tags", "--no-write-fetch-head", "--stdin", "origin", input_data=args.encode())
        exact_refs(rows, scope, fetch=False)
    else:
        require(not missing, f"{len(missing)} missing exact commits. Run with --fetch against origin.")
    return len(refs)


def is_ancestor(first, last):
    result = subprocess.run(("git", "merge-base", "--is-ancestor", first, last), check=False)
    require(result.returncode in (0, 1), f"Ancestry check failed: {first} -> {last}")
    return result.returncode == 0


def decode_git_path(path):
    return path.decode("utf-8", errors="surrogateescape")


def tree(ref):
    entries = {}
    for raw in git("ls-tree", "-rz", ref).split(b"\0")[:-1]:
        metadata, path = raw.split(b"\t", 1)
        mode, kind, oid = metadata.decode("ascii").split()
        entries[decode_git_path(path)] = {"mode": mode, "object_type": kind, "oid": oid}
    return entries


def pr_diff(row):
    base, head = row["merge_base"], row["head_sha"]
    require(is_ancestor(base, head), f"#{row['pr']}: ledger merge base is not an ancestor of head")
    fields = git("diff", "--name-status", "--no-renames", "-z", base, head).split(b"\0")[:-1]
    statuses = {decode_git_path(path): status.decode("ascii") for status, path in zip(fields[::2], fields[1::2], strict=True)}
    require(len(statuses) == row["n_files"], f"#{row['pr']}: source diff and frozen n_files differ")
    raw = git("diff", "--raw", "--no-abbrev", "--no-renames", "-z", base, head).split(b"\0")[:-1]
    additions, excluded = {}, []
    for header, path_bytes in zip(raw[::2], raw[1::2], strict=True):
        old_mode, mode, old_oid, oid, status = header[1:].decode("ascii").split()
        path = decode_git_path(path_bytes)
        require(statuses.pop(path) == status, f"#{row['pr']}: independent Git diff outputs differ at {path}")
        if status == "A":
            additions[path] = {"mode": mode, "object_type": "blob", "oid": oid}
        else:
            excluded.append({
                "path": path, "status": status, "base_mode": old_mode, "head_mode": mode,
                "base_oid": old_oid, "head_oid": oid,
            })
    require(not statuses, f"#{row['pr']}: missing paths in raw output")
    if row["pr"] == WAVE3:
        full_wave = {p for p in tree(head) if p.startswith("analysis/wave3/")}
        require(full_wave and full_wave <= additions.keys(), "#3736 cannot be taken as one added wave3 tree")
    return additions, excluded


def object_sizes(oids):
    refs = sorted(set(oids))
    raw = git("cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)",
              input_data="".join(f"{oid}\n" for oid in refs).encode("ascii"))
    sizes = {}
    for oid, line in zip(refs, raw.decode("ascii").splitlines(), strict=True):
        found, kind, size = line.split()
        require(found == oid and kind == "blob", f"Expected Git blob: {line}")
        sizes[oid] = int(size)
    return sizes


def blob_item(path, entry, sizes):
    item = {"path": path, **entry}
    if entry["object_type"] == "blob":
        item["blob_bytes"] = sizes[entry["oid"]]
    return item


def ancestors(path):
    parts = path.split("/")
    return ("/".join(parts[:i]) for i in range(1, len(parts)))


def collisions(proposed, main, sizes):
    by_path = defaultdict(list)
    main_dirs = defaultdict(list)
    for pr in proposed:
        for item in pr["added_paths"]:
            by_path[item["path"]].append({"pr": pr["pr"], **item})
    for path in main:
        for prefix in ancestors(path):
            main_dirs[prefix].append(path)

    internal = []
    against_main = []
    for path, members in sorted(by_path.items()):
        if len(members) > 1:
            internal.append({"kind": "same_path", "path": path, "proposed": members})
        for prefix in ancestors(path):
            if prefix in by_path:
                internal.append({
                    "kind": "path_prefix", "path": path, "blocking_path": prefix,
                    "proposed": members, "blocking": by_path[prefix],
                })
            if prefix in main:
                against_main.append({
                    "kind": "main_leaf_is_ancestor", "path": path, "proposed": members,
                    "main": [blob_item(prefix, main[prefix], sizes)],
                })
        if path in main:
            against_main.append({
                "kind": "same_path", "path": path, "proposed": members,
                "main": [blob_item(path, main[path], sizes)],
            })
        if path in main_dirs:
            against_main.append({
                "kind": "main_tree_at_path", "path": path, "proposed": members,
                "main": [blob_item(p, main[p], sizes) for p in main_dirs[path]],
            })
    return {"internal": internal, "against_main": against_main}


@functools.cache
def blob_lines(sha, path):
    require(not path.startswith("/") and "\n" not in path, f"Unexpected source path: {path!r}")
    ref = f"{sha}:{path}"
    oid = git("rev-parse", "--verify", ref).decode("ascii").strip()
    data = git("cat-file", "blob", oid)
    return oid, data.split(b"\n")


def verify_quote(sha, path, line, text):
    oid, lines = blob_lines(sha, path)
    require(1 <= line <= len(lines) and text and text.encode("utf-8") in lines[line - 1],
            f"Exact quote missing: {sha}:{path}:{line}: {text!r}")
    return {"ref": sha, "path": path, "blob": oid, "line": line, "quote": text}


def g1_edges(data, rows, graph, spine):
    g1 = json.loads(data)
    require(g1["ledger_sha256"] == INPUTS["K03c/ledger.jsonl"], "G1 ledger hash mismatch")
    expected = {(p, d) for p in spine for d in graph[p] if d not in spine}
    indexed = {}
    for edge in g1["edges"]:
        pair = edge["parent"], edge["target"]
        require(pair not in indexed and edge["verdict"] == "LOAD_BEARING", f"Unusable G1 pair: {pair}")
        for endpoint in ("parent", "target"):
            source = edge[f"{endpoint}_source"]
            require(rows[edge[endpoint]]["head_sha"] == source["ref"], f"G1 historical SHA mismatch: {pair}")
            actual = verify_quote(source["ref"], source["path"], source["line"], source["quote"])
            require(actual["blob"] == source["blob"], f"G1 source blob mismatch: {pair}")
        indexed[pair] = edge
    require(indexed.keys() == expected, "G1 exceptions differ from the direct spine boundary")
    return indexed


def w1_pairs(data):
    decisions = [json.loads(line) for line in data.splitlines() if line.strip()]
    indexed = {(item["newer"], item["older"]): item for item in decisions}
    require(len(indexed) == len(decisions), "Duplicate directed W1 decision")
    return indexed


def pr_info(row):
    return {key: row[key] for key in ("pr", "head_sha", "merge_base", "status", "verification", "verify_cmd")}


def proposal(order, rows, graph, diffs, on_main, main, sizes, g1, w1):
    scope = set(order)
    edges = []
    for parent in sorted(scope):
        for target in sorted(graph[parent]):
            pair = parent, target
            review = "G1_EXACT_EXCEPTION" if pair in g1 else "W1_SCOPED_REVIEW" if pair in w1 else "UNREVIEWED"
            edges.append({
                "parent": parent, "target": target, "target_head_sha": rows[target]["head_sha"],
                "target_in_proposal": target in scope, "review": review,
                "g1_exception": g1.get(pair), "w1_pair_decision": w1.get(pair),
            })
    outside = sorted({edge["target"] for edge in edges if not edge["target_in_proposal"]})
    proposed, already, nonadd, historical_nonadd = [], [], [], []
    unique_blob_sizes = {}
    for pr in order:
        adds, excluded = diffs[pr]
        paths = [blob_item(path, entry, sizes) for path, entry in sorted(adds.items())]
        entry = pr_info(rows[pr])
        count = len(paths)
        byte_count = sum(item["blob_bytes"] for item in paths)
        if pr in on_main:
            differing = []
            for path, source in sorted(adds.items()):
                if source != main.get(path):
                    differing.append({
                        "source": blob_item(path, source, sizes),
                        "main": blob_item(path, main[path], sizes) if path in main else None,
                    })
            already.append({
                **entry, "head_is_ancestor_of_baseline": True, "historical_added_path_count": count,
                "historical_added_blob_bytes": byte_count, "historical_additions_differing_from_main": differing,
            })
            historical_nonadd.extend({"pr": pr, **item} for item in excluded)
        else:
            proposed.append({**entry, "added_path_count": count, "added_blob_bytes": byte_count, "added_paths": paths})
            unique_blob_sizes.update((item["oid"], item["blob_bytes"]) for item in paths)
            nonadd.extend({"pr": pr, **item} for item in excluded)
    conflicts = collisions(proposed, main, sizes)
    classes = Counter(edge["review"] for edge in edges)
    text_dependencies = [
        {"pr": pr, "text": text}
        for pr in order for text in rows[pr]["depends_on_external"]
    ]
    return {
        "counts": {
            "prs_in_scope": len(order), "prs_already_on_main": len(already),
            "prs_proposing_paths": len(proposed), "external_dependency_prs": len(outside),
            "distinct_prs_in_scope_or_named_as_external_dependencies": len(order) + len(outside),
            "added_path_entries": sum(item["added_path_count"] for item in proposed),
            "distinct_added_paths": len({item["path"] for pr in proposed for item in pr["added_paths"]}),
            "added_blob_bytes": sum(item["added_blob_bytes"] for item in proposed),
            "distinct_added_blob_objects": len(unique_blob_sizes),
            "distinct_added_blob_bytes": sum(unique_blob_sizes.values()),
            "internal_path_collisions": len(conflicts["internal"]),
            "main_path_collisions": len(conflicts["against_main"]),
            "excluded_non_add_path_entries": len(nonadd),
            "historical_non_add_path_entries_already_on_main": len(historical_nonadd),
            "dependency_edges": len(edges), "dependency_edges_by_review": dict(sorted(classes.items())),
            "non_pr_dependency_entries": len(text_dependencies),
        },
        "topological_pr_order": order,
        "prs": proposed,
        "already_on_main": already,
        "external_dependency_prs": [
            {**pr_info(rows[pr]), "head_is_ancestor_of_baseline": pr in on_main} for pr in outside
        ],
        "dependency_edges": edges,
        "non_pr_dependencies_from_ledger": text_dependencies,
        "collisions": conflicts,
        "excluded_non_add_paths": nonadd,
        "historical_non_add_paths_already_on_main": historical_nonadd,
        "wave3_unit_in_scope": WAVE3 in scope,
    }


def source_link(item, label):
    path = urlquote(item["path"], safe="/")
    return f"[{label}]({PUBLIC_REPO}/blob/{item['ref']}/{path}#L{item['line']})"


def literal(text):
    width = max((len(t) for t in re.findall(r"`+", text)), default=0) + 1
    delimiter = "`" * width
    padding = " " if "`" in text else ""
    return f"{delimiter}{padding}{text}{padding}{delimiter}"


def report_quotes(order, rows, diffs):
    with (TASK / "report_claims.tsv").open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream, delimiter="\t"))
    claims = {int(item["pr"]): item for item in entries}
    require(claims.keys() == set(order) and len(claims) == len(entries), "Report coverage differs from spine")
    verified = {}
    for pr in order:
        item = claims[pr]
        sha = rows[pr]["head_sha"]
        selector = item["quote_selector"]
        if ":" in selector:
            path, location = selector.rsplit(":", 1)
            _, lines = blob_lines(sha, path)
            evidence = [
                {"path": path, "line": line, "quote": lines[line - 1].decode("utf-8").strip()}
                for line in map(int, location.split(","))
            ]
        else:
            evidence = [rows[pr]["evidence"][i] for i in map(int, selector.split(","))]
        own_paths = diffs[pr][0].keys() | {part["path"] for part in diffs[pr][1]}
        require(evidence and all(ev["path"] in own_paths for ev in evidence),
                f"#{pr} quote source was not changed by its historical PR")
        verified[pr] = [verify_quote(sha, ev["path"], ev["line"], ev["quote"]) for ev in evidence]
    return claims, verified


def report_text(order, rows, plan, graph, claims, verified, mermaid):
    hypotheses = defaultdict(list)
    all_quotes = sum(map(len, verified.values()))
    out = [
        "# Spine 报告",
        "",
        f"{len(order)} 个 `SPINE_CANDIDATE` 按依赖优先的拓扑顺序列出。"
        f"每段直接引自该 PR 在 ledger 所记 `head_sha` 中改动过的文件，共核对 {all_quotes} 段逐字引文。"
        "关键数值、验证级别及依赖沿用冻结 ledger。原始命令可在 [integration_plan.json](integration_plan.json) 查阅。",
        "",
        "## Spine 条目",
        "",
    ]
    for pr in order:
        row = rows[pr]
        conditions = row["conditions"]
        for condition in conditions:
            hypotheses[condition].append(pr)
        refs = "、".join(map(str, row["verification_refs"]))
        numbers = "。".join(
            f"{k['name']} = {literal(k['value'] + (' ' + k['unit'] if k.get('unit') else ''))}"
            for k in row["key_numbers"]
        )
        deps = "、".join(f"#{d}" for d in graph[pr])
        external = "、".join(map(literal, row["depends_on_external"]))
        clause = f"条件为 {'、'.join(map(literal, conditions))}。" if conditions else ""
        clause += f"关键数值为 {numbers}。" if numbers else ""
        clause += f"Ledger 验证级别为 `{row['verification']}`"
        clause += f"（{refs}）" if refs else ""
        clause += "。"
        clause += f"PR 依赖为 {deps}。" if deps else "Ledger 的 PR 依赖为空。"
        clause += f"非 PR 依赖为 {external}。" if external else ""
        quotes = "、".join(literal(item["quote"]) for item in verified[pr])
        links = dict.fromkeys(
            source_link(item, f"{Path(item['path']).name} L{item['line']}")
            for item in verified[pr]
        )
        out += [
            f"**#{pr} · {row['claim_type']} · {row['route']}**。{claims[pr]['summary_zh']}{clause}"
            f"原文为 {quotes}。{' · '.join(links)}",
            "",
        ]
    out += ["## CONDITIONAL 假设", "",
            "按 ledger 的原文逐项去重。条目中的定理适用域随各 PR 保留。", ""]
    out.extend(f"- {'、'.join(f'#{p}' for p in prs)} 使用 {literal(condition)}。" for condition, prs in sorted(hypotheses.items()))
    out += ["", "## 依赖图", "", "箭头从使用方指向依赖项。", "", "```mermaid",
            mermaid.rstrip("\n"), "```", "", "## Closure 例外与状态", ""]
    outside = [edge for edge in plan["dependency_edges"] if not edge["target_in_proposal"]]
    out += [
        f"方案 A 的 {len(outside)} 条跨 spine 边对应 {plan['counts']['external_dependency_prs']} 个外部 PR。"
        "每条边均有 G1 核准的 `LOAD_BEARING` 适用范围和两端原文凭据。"
        "以下理由沿用 G1 scope，链接指向逐字复核后的两端。方案 B 沿全部 ledger PR 边求闭包。"
        "状态建议为保留已冻结分类及 G1 例外，供 root 在 G2 同时比较两份方案。",
        "",
    ]
    for edge in outside:
        exc = edge["g1_exception"]
        out.append(
            f"- **#{edge['parent']} → #{edge['target']}**。{exc['scope']} "
            f"{source_link(exc['parent_source'], '使用点')} · {source_link(exc['target_source'], '来源')}"
        )
    out += [
        "", "两方案的完整 PR 边、精确外部 head、W1 方向一致的 scoped 决定、"
        "未获上述两类审查的 ledger 边，以及独立列出的非 PR 依赖，见 [integration_plan.json](integration_plan.json)。",
        "",
    ]
    return "\n".join(out)


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")


def seed_tool(name, *args):
    tool = SEED / "tools" / name
    for file in (tool, SEED / "tools/ledger_lib.py", SEED / "schema/route_taxonomy.json"):
        require(file.read_bytes() == git("show", f"{SOURCE}:{file}"), f"Frozen seed file differs: {file}")
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    subprocess.run((sys.executable, str(tool), *map(str, args)), check=True, env=env)


def generate(out, work, fetch):
    inputs, manifest = pinned_inputs()
    ledger_data = inputs["K03c/ledger.jsonl"]
    raw_rows = [json.loads(line) for line in ledger_data.splitlines() if line.strip()]
    rows = {row["pr"]: row for row in raw_rows}
    require(len(raw_rows) == len(rows) == manifest["snapshot"]["n_prs"], "Frozen ledger row count or uniqueness mismatch")
    graph = {pr: row["depends_on_prs"] for pr, row in rows.items()}
    require(all(len(deps) == len(set(deps)) and set(deps) <= rows.keys() for deps in graph.values()),
            "Unknown PR or duplicate dependency in the final ledger")
    ledger_order = topological_order(set(rows), graph)
    spine = {pr for pr, row in rows.items() if row["status"] == "SPINE_CANDIDATE"}
    reached = closure_of(spine, graph)
    order_a = topological_order(spine, graph)
    order_b = topological_order(reached, graph)
    ref_count = exact_refs(rows, reached, fetch)

    full_path = work / "ledger.jsonl"
    full_path.write_bytes(ledger_data)
    seed_path = work / "ledger_seed.jsonl.xz"
    digest_path = work / "digests.jsonl.xz"
    for path in (seed_path, digest_path):
        path.write_bytes(git("show", f"{SOURCE}:{SEED}/seed/{path.name}"))
    scoped_rows = work / "k04-scope.jsonl"
    scoped_rows.write_bytes(b"\n".join(
        line for line in ledger_data.splitlines() if line.strip() and json.loads(line)["pr"] in reached
    ) + b"\n")
    validator = work / "validator.json"
    seed_tool("validate_ledger.py", scoped_rows, "--strict", "--repo", ".", "--seed", seed_path,
              "--digests", digest_path, "--json", validator)
    seed_tool("build_spine_graph.py", full_path, "--out-dir", out)
    seed_graph = json.loads((out / "spine.json").read_text(encoding="utf-8"))
    require(seed_graph["spine"] == sorted(spine), "Seed graph spine does not match computed scope")
    seed_table = (out / "spine_table.md").read_text(encoding="utf-8")
    require([int(pr) for pr in re.findall(r"^\| \d+ \| #(\d+) \|", seed_table, re.MULTILINE)] == order_a,
            "Seed table order differs from independent cycle-checked order")

    main = tree(BASE)
    on_main = {pr for pr in reached if is_ancestor(rows[pr]["head_sha"], BASE)}
    require(on_main == {pr for pr in reached if rows[pr]["merged"]}, "Ledger merged flags disagree with baseline ancestry")
    diffs = {pr: pr_diff(rows[pr]) for pr in sorted(reached)}
    sizes = object_sizes(
        [item["oid"] for item in main.values() if item["object_type"] == "blob"] +
        [item["oid"] for adds, _ in diffs.values() for item in adds.values()]
    )
    g1 = g1_edges(inputs["K03c/exceptions-final.json"], rows, graph, spine)
    w1 = w1_pairs(inputs["W1/pair-decisions.jsonl"])
    a = proposal(order_a, rows, graph, diffs, on_main, main, sizes, g1, w1)
    b = proposal(order_b, rows, graph, diffs, on_main, main, sizes, g1, w1)
    require(not b["external_dependency_prs"], "Proposal B is not closed under ledger PR edges")
    require(seed_graph["outside_dependencies"] == [entry["pr"] for entry in a["external_dependency_prs"]],
            "Seed graph and Plan A external dependency lists differ")
    direct = {entry["pr"] for entry in a["external_dependency_prs"]}
    reference_only = reached - spine
    require(direct <= reference_only, "Direct external dependencies must sit in the full reference-only set")
    a["external_transitive_dependency_prs"] = [
        {"pr": pr, "head_sha": rows[pr]["head_sha"], "direct_from_spine": pr in direct}
        for pr in sorted(reference_only)
    ]
    a["counts"]["external_transitive_dependency_prs"] = len(reference_only)
    a["counts"]["external_indirect_only_dependency_prs"] = len(reference_only - direct)
    plan = {
        "schema": 1, "integration_source": SOURCE, "baseline_main": BASE,
        "input_sha256": {str(CONSOLIDATION / path): checksum for path, checksum in INPUTS.items()},
        "accounting": {
            "external_dependency_prs": "Unique direct out-of-scope endpoints of this proposal's ledger PR edges.",
            "external_transitive_dependency_prs": "Plan A reference-only list: all frozen ledger PRs reachable from the spine and not in it. Their own edge reviews are in Plan B; listing does not propose merging them.",
            "already_on_main": "Exact head is an ancestor of the pinned baseline, independently checked against the ledger merged flag.",
            "path_selection": "Only A entries in git diff --no-renames --name-status <ledger merge_base> <ledger head_sha> for heads outside baseline ancestry.",
            "byte_totals": "Git blob object size per proposed PR/path; distinct blob object totals are also recorded.",
            "collisions": "Byte-exact Git leaf names and file/directory prefix clashes among proposed additions and against baseline main.",
            "edge_review": "Exact directed G1 exception takes precedence; an exact directed W1 match is recorded with its scope even when G1 also matches. UNREVIEWED means neither supplied record matched.",
            "non_pr_dependencies": "Literal ledger text entries. These do not extend PR-edge reachability.",
            "wave3_unit": "If reached, #3736 includes the entire analysis/wave3/ tree as one PR unit.",
        },
        "proposals": {
            "A": {"scope": "Spine only, with exact references to all direct and indirect external dependency PRs", **a},
            "B": {"scope": "Full transitive closure of the spine under the final ledger PR edges", **b},
        },
    }
    write_json(out / "integration_plan.json", plan)
    claims, verified = report_quotes(order_a, rows, diffs)
    (out / "quote_sources.jsonl").write_text(
        "".join(json.dumps({"pr": pr, "sources": verified[pr]}, ensure_ascii=False) + "\n" for pr in order_a),
        encoding="utf-8",
    )
    report = report_text(order_a, rows, a, graph, claims, verified, (out / "spine.mmd").read_text(encoding="utf-8"))
    (out / "SPINE_REPORT.md").write_text(report, encoding="utf-8")
    write_json(out / "validation.json", {
        "frozen_seed_validator_scope": "Proposal B (includes all spine PRs)",
        "frozen_seed_validator": json.loads(validator.read_text(encoding="utf-8"))["summary"],
        "cycle_check": {
            label: {"nodes": len(order), "edges": sum(len(set(graph[p]) & set_scope) for p in order), "cycles": 0}
            for label, order, set_scope in (("final_ledger", ledger_order, set(rows)),
                                               ("spine_induced", order_a, spine), ("closure_B", order_b, reached))
        },
        "source_check": {
            "exact_commits_for_both_plans_including_main": ref_count,
            "spine_report_paragraphs_with_exact_git_blob_quotes": len(verified),
            "spine_report_exact_git_blob_quotes": sum(map(len, verified.values())),
            "g1_exact_exception_edges": len(g1),
            "g1_exact_git_blob_endpoint_quotes": 2 * len(g1),
            "w1_directed_pair_records": len(w1),
        },
    })
    for letter, part in plan["proposals"].items():
        print(letter, json.dumps(part["counts"], sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="Fetch missing exact commits from origin")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out-dir", type=Path, help="Write generated deliverables to this directory")
    mode.add_argument("--check", action="store_true", help="Rebuild generated deliverables and compare byte for byte")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="a303656-k04-") as tempdir:
        work = Path(tempdir)
        out = work / "generated" if args.check else args.out_dir
        out.mkdir(parents=True, exist_ok=True)
        generate(out, work, args.fetch)
        if args.check:
            for name in GENERATED:
                require((out / name).read_bytes() == (TASK / name).read_bytes(), f"Replay differs: {name}")
            print(f"Verified {len(GENERATED)} generated files byte for byte")


if __name__ == "__main__":
    main()
