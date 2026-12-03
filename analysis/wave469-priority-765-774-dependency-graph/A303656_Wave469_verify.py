#!/usr/bin/env python3
"""Verify the Wave 469 priority graph and optional pinned inputs. Never execute them."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha1, sha256
from json import loads, dumps
from pathlib import Path, PurePosixPath
import re

HERE = Path(__file__).resolve().parent
PREMISES = {
    "frozen_input", "algebraic_premise", "analytic_premise",
    "finite_count_premise", "runtime_input",
}
MUST_BE_COMPARISON = {
    ("pr765","pr739"), ("pr768","pr765"), ("pr774","pr765"),
    ("pr766","pr213"), ("pr773","pr769"),
}
MUST_BE_RUNTIME = {
    ("pr771","pr756"), ("pr771","pr749"), ("pr756","pr749"),
    ("pr749","kit771"),
}


def require(test,message):
    if not test:
        raise ValueError(message)


def sha(text,length):
    return isinstance(text,str) and re.fullmatch("[a-f0-9]{"+str(length)+"}",text)


def relative(path):
    split = PurePosixPath(path)
    require(not split.is_absolute() and ".." not in split.parts and "." not in split.parts
            and str(split)==path and path not in ("","."),
            f"Unsafe or noncanonical path {path!r}")
    return split


def validate_graph(graph):
    by_id={node["id"]:node for node in graph["nodes"]}
    require(len(by_id)==len(graph["nodes"]),"Duplicate node ID")
    primary={n["pr"]:n for n in by_id.values() if n["kind"]=="priority"}
    require(set(primary)==set(range(765,775)),"Missing or extra priority rows")
    require(len({n["lane"] for n in primary.values()})==4,"Expected distinct chart families")
    require(graph["next_obligation"]["node"]=="pr765","Missing remaining #765 obligation")
    for n,row in primary.items():
        require(row["id"]==f"pr{n}" and sha(row["commit"],40),f"Wrong priority identity {n}")
        require(all(row.get(f) for f in ("conclusion","audit_scope","open_scope","activity_this_wave")),
                f"Missing scoped status for #{n}")
    available=set(graph["edge_types"])
    require(PREMISES <= available,"Missing premise classes")
    paths=defaultdict(set)
    types=defaultdict(set)
    seen=set()
    for edge in graph["edges"]:
        a,b,kind=edge["from"],edge["to"],edge["type"]
        key=(a,b,kind)
        require(a in by_id and b in by_id and a!=b,f"Invalid edge {key}")
        require(key not in seen and kind in available and edge["detail"],f"Invalid edge type/identity {key}")
        seen.add(key)
        types[a,b].add(kind)
        if kind=="audit_evidence":
            require(by_id[b]["kind"]=="audit_receipt","Audit evidence must target a receipt")
        else:
            require(by_id[b]["kind"]!="audit_receipt","Receipt cannot serve as a proof or runtime premise")
        if kind in PREMISES:
            paths[a].add(b)
    for a,b in MUST_BE_COMPARISON:
        require(types[a,b]=={"comparison"},f"Comparison treated as dependency: {a} -> {b}")
    for a,b in MUST_BE_RUNTIME:
        require("runtime_input" in types[a,b],f"Missing runtime input: {a} -> {b}")
    require(types["pr774","pr768"]=={"method"},"#768 actual pair promoted to #774 witness")
    for n in primary.values():
        r=n["id"]
        require(paths[r],f"No mathematical or runtime source pinned for {r}")
        require(any(a==r and k=="audit_evidence" and b!="wave455" for a,b,k in seen),
                f"No specific earlier audit for {r}")

    checked,active=set(),set()
    def visit(key):
        require(key not in active,f"Cycle in premise edges at {key}")
        if key not in checked:
            active.add(key)
            for child in paths[key]:
                visit(child)
            active.remove(key)
            checked.add(key)
    for key in by_id:
        visit(key)

    file_ids=set()
    proof_nodes=set()
    for p in graph["source_byte_pins"]:
        require(p["node"] in by_id,f"Source pin has unknown node {p['node']}")
        n=by_id[p["node"]]
        ident=(p["commit"],p["path"])
        relative(p["path"])
        require(ident not in file_ids and n["commit"]==p["commit"],f"Wrong file identity {ident}")
        require(sha(p["git_blob"],40) and sha(p["sha256"],64) and p["bytes"]>0,
                f"Bad file fingerprints {ident}")
        if p["role"]=="proof":
            proof_nodes.add(p["node"])
        file_ids.add(ident)
    require({x["id"] for x in primary.values()}<=proof_nodes,"Priority proof file is unpinned")

    kit_names=set()
    graph_kit = graph["runtime_771"]
    for p in graph_kit["files"]:
        value=str(relative(p["path"]))
        require(value not in kit_names and sha(p["sha256"],64) and p["bytes"]>0,
                f"Bad archived runtime input {value}")
        if "git_blob" in p:
            require(sha(p["git_blob"],40),f"Bad source blob for {value}")
        kit_names.add(value)
    require(len(kit_names)==17 and set(graph_kit["ordered_kernel_args"]) - {"base205"} <= kit_names,
            "Runtime archive loses a file or an ordered kernel")
    require({"fourteenth.py","verify_raw.py","thirteenth.py","twelfth.py"} <= kit_names
            and "p14.py" not in kit_names,"Stale runnable alias")
    relative(graph_kit["path"])
    return by_id,paths


def check_bytes(root,relative_path,pin):
    path=root.joinpath(relative(relative_path))
    data=path.read_bytes()
    if "bytes" in pin:
        require(len(data)==pin["bytes"],f"Length mismatch at {path}")
    require(sha256(data).hexdigest()==pin["sha256"],f"SHA-256 mismatch at {path}")
    if "git_blob" in pin:
        prefix=b"blob "+str(len(data)).encode("ascii")+b"\0"
        require(sha1(prefix+data).hexdigest()==pin["git_blob"],f"Git blob mismatch at {path}")


def to_dot(graph):
    colors={
        "marked_triples":"#b3d2ec","pell":"#cbe1ba",
        "boolean":"#f3d9a6","native_lift":"#dfc7e8",
    }
    print("digraph priorities {")
    print('  rankdir=LR; node [shape=box, fontname="Helvetica"];')
    for n in graph["nodes"]:
        name=("#"+str(n["pr"])+" " if "pr" in n else "")+n["title"]
        color=colors.get(n.get("lane"),"#eeeeee")
        print(f'  {dumps(n["id"])} [label={dumps(name)}, style=filled, fillcolor="{color}"];')
    for e in graph["edges"]:
        style="solid" if e["type"] in PREMISES else "dashed"
        print(f'  {dumps(e["from"])} -> {dumps(e["to"])} [label={dumps(e["type"])}, style={style}];')
    print("}")


def main():
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("--prior-root",type=Path,help="Folder containing the previous Wave text files")
    cli.add_argument("--kit",type=Path,help="Archived Wave 53 inputs/771 directory")
    cli.add_argument("--source-root",type=Path,help="Optional downloaded source layout <commit>/<path>")
    cli.add_argument("--dot",action="store_true",help="Emit the graph in Graphviz DOT format")
    a=cli.parse_args()
    g=loads((HERE/"A303656_Wave469_graph.json").read_text(encoding="utf-8"))
    rows,_=validate_graph(g)
    if a.dot:
        to_dot(g)
        return
    print(f"Graph: 10 priority rows, {len(rows)} total nodes, {len(g['edges'])} typed edges")
    if a.prior_root:
        notes=[r for r in rows.values() if r["kind"]=="audit_receipt"]
        for note in notes:
            check_bytes(a.prior_root,note["path"],note)
        print(f"Prior receipts: {len(notes)} hash matches")
    if a.kit:
        kit=g["runtime_771"]["files"]
        for p in kit:
            check_bytes(a.kit,p["path"],p)
        print(f"#771 runtime archive: {len(kit)} hash matches")
    if a.source_root:
        pins=g["source_byte_pins"]
        for p in pins:
            check_bytes(a.source_root/p["commit"],p["path"],p)
        print(f"Source readbacks: {len(pins)} hash matches")
    print("No producer, historical replay, or native scan executed.")


if __name__=="__main__":
    main()
