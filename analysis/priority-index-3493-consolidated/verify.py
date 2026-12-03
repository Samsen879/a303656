#!/usr/bin/env python3
"""Scope and optional byte-provenance checks. Does not run theorem engines."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from re import fullmatch

OWNERS = {356,367,693,*range(765,775)}
RECENT = {3466,3470,3473,3476,3478,3481,3482,3486,3490,3493}
PREMISES = {"finite_premise","analytic_premise","algebraic_premise","screened_domain","runtime_premise"}
CONTEXT = {"audit_of","comparison","related","negative_control_context","excluded_dependency","method"}
SHA_MAIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
BASE = {
    "historical_index": ("92cbc829fb5eb88adaf74e267c6c582bba410749","8afdc91cc6e74a9c65171342aae58a3ddbd59642"),
    "prior_priority_graph": ("8665f226d01d26ab98e57d6265552c8081f9e70c","354a51769980b72acbc16884e442a893636cb416"),
}


def demand(ok, label):
    if not ok:
        raise ValueError(label)


def verify_scope(data):
    demand(data["repository"]=="Samsen879/a303656" and data["frozen_main"]==SHA_MAIN,"parent main")
    demand(data["attach_to"]==[787,3328],"attachment")
    for k, expected in BASE.items():
        row = data["baselines"][k]
        demand((row["commit"],row["git_blob"])==expected,"canonical "+k)
    demand(set(map(int,data["owners"]))==OWNERS,"priority family")
    demand(set(map(int,data["recent"]))==RECENT,"recent family")
    demand(data["fresh_status"]=="provenance_and_scope_only"
           and data["theorem_engines_executed_in_delta"]==0
           and data["no_global_promotion"] is True,"replay promotion")
    known = {}
    for name in ("owners","recent","linked","source_heads"):
        for n, row in data[name].items():
            demand(int(n) not in known,"duplicate node")
            known[int(n)] = row if isinstance(row,str) else row["head"]
            demand(bool(fullmatch(r"[0-9a-f]{40}",known[int(n)])),"head")
    for key, row in data["recent"].items():
        demand(row["current"]=="exact_public_bytes_and_manifest_only"
               and row["history"]=="earlier_independent_exact_bounded_replay","historic status")
        pins = row["bundle"]
        demand(len(pins)==5 and all(p["commit"]==row["head"] for p in pins.values()),"bundle parent")
        for pin in pins.values():
            demand(bool(fullmatch(r"[0-9a-f]{40}",pin["git_blob"])),"bundle blob")
        for p in row["source_pins_inherited"]:
            if p.get("pr") in known:
                demand(known[p["pr"]]==p["commit"],"canonical premise mismatches")
    edges = [(e["from"],e["to"],e["kind"]) for e in data["edges"]]
    demand(len(set(edges))==len(edges),"duplicate edge")
    theorem = {n:set() for n in known}
    for a,b,kind in edges:
        demand(a in known and b in known and a!=b and kind in PREMISES|CONTEXT,"edge")
        if kind in PREMISES:
            theorem[a].add(b)

    def prerequisites(start):
        closure, pending = set(), list(theorem[start])
        while pending:
            node = pending.pop()
            if node not in closure:
                closure.add(node)
                pending.extend(theorem[node])
        return closure

    demand(all(n not in prerequisites(n) for n in known),"cycle in theorem dependencies")
    guards = data["guards"]
    demand(guards["cross_lane_dependencies_denied"]==[[772,771],[774,773]],"cross-lane guard")
    for a,b in guards["cross_lane_dependencies_denied"]:
        demand((a,b,"excluded_dependency") in edges and b not in prerequisites(a),"false transfer")
    demand({766,770}<=prerequisites(772),"Pell interface")
    demand(3473 in prerequisites(3476) and not {3384,3387} & prerequisites(3473),"+13 screen context")
    demand(not {3486,3490}&prerequisites(3493) and (3493,3490,"related") in edges,"false aggregate inheritance")
    demand(data["owners"]["367"]["kind"]=="actual_window_limsup" and
           guards["limsup_pr367"]=={"every_real_finite_onset":False,"natural_density_limit":False},"finite limsup promotion")
    demand(data["owners"]["356"]["historical_tier"]=="historical_partial"
           and data["owners"]["693"]["historical_tier"]=="historical_partial","census replay promotion")
    demand(guards["pr771"]=={"historical_depth14_full":True,"pr779_full_depth15_independent":False,
                             "pr3466_checked_root_classes":1},"depth15 replay promotion")
    demand(guards["pr3482"]=={"direct_chart_replays":2,"transported_charts":121,
                              "full_parent_census_replayed":False},"q4 replay promotion")
    demand(guards["pr3478"]=={"computed_native_mod103_digits":0},"native floor promotion")
    demand(guards["pr3490"]=={"aggregate_active_primes":[7],"ordered_label_limit":True}
           and guards["pr3493"]=={"aggregate_active_primes":[],"tested_active_primes":[7,11],
                                  "ordered_label_limit":False},"two-prime scope promotion")
    demand(data["runtime_order_771"]["argv"]==[
        "thirteenth.py","twelfth.py","rankzero_sixth.py","rankzero_seventh.py","eighth.py",
        "ninth.py","tenth.py","eleventh.py","base205"],"771 argv")
    print(f"PASS scope: {len(OWNERS)} priorities, {len(RECENT)} recent, "
          f"{len(edges)} typed edges, no current solver replay")


def verify_bytes(data,directory):
    pins = {item["stage_as"]: item for item in data["baselines"].values()}
    def add(item):
        key = item["stage_as"]
        demand(Path(key).parts[0].isdigit() and len(Path(key).parts)==2,"stage path")
        demand(key not in pins,"duplicate stage path")
        pins[key] = item
    for row in data["owners"].values():
        add(row["source"])
    for row in data["linked"].values():
        add(row["source"])
        if "producer_receipt" in row:
            add(row["producer_receipt"])
    for row in data["recent"].values():
        for p in row["bundle"].values():
            add(p)
    for row in data["runtime_pins"]:
        add(row)
    content = {}
    for name,p in pins.items():
        raw = (directory/name).read_bytes()
        demand(sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==p["git_blob"],"blob "+name)
        content[name] = raw
    legacy = loads(content[data["baselines"]["historical_index"]["stage_as"]])
    demand(set(legacy["priority_prs"])==OWNERS,"canonical priority set")
    for n,r in data["owners"].items():
        demand(legacy["prs"][n]["head_sha"]==r["head"],"owner head "+n)
    for n, row in data["recent"].items():
        manifest = content[f"{n}/SHA256SUMS.txt"]
        demand(sha256(manifest).hexdigest()==row["public_manifest_sha256"],"manifest "+n)
        seen = set()
        for line in manifest.decode().splitlines():
            expect,name = line.split(None,1)
            demand(name in row["bundle"] and name not in seen,"receipt path")
            seen.add(name)
            demand(sha256(content[f"{n}/{name}"]).hexdigest()==expect,"file "+n+"/"+name)
        demand(seen==set(row["bundle"])-{"SHA256SUMS.txt"},"manifest coverage")
    print(f"PASS byte provenance: {len(content)} blobs, {len(RECENT)} complete manifests")


def tests(data):
    mutations = [
        lambda d: d["guards"]["limsup_pr367"].update(every_real_finite_onset=True),
        lambda d: d["edges"].append({"from":772,"to":771,"kind":"algebraic_premise"}),
        lambda d: d["edges"].append({"from":774,"to":773,"kind":"finite_premise"}),
        lambda d: d["guards"]["pr3493"].update(ordered_label_limit=True,aggregate_active_primes=[7,11]),
        lambda d: d["guards"]["pr3482"].update(full_parent_census_replayed=True),
        lambda d: d["guards"]["pr3478"].update(computed_native_mod103_digits=1),
        lambda d: d["guards"]["pr771"].update(pr779_full_depth15_independent=True),
    ]
    for edit in mutations:
        mutated = deepcopy(data)
        edit(mutated)
        try:
            verify_scope(mutated)
        except ValueError:
            continue
        raise ValueError("accepted scope mutation")
    print(f"PASS rejected {len(mutations)} scope mutations")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-dir",type=Path)
    args = parser.parse_args()
    graph = loads(Path(__file__).with_name("DELTA.json").read_bytes())
    verify_scope(graph)
    tests(graph)
    if args.evidence_dir:
        verify_bytes(graph,args.evidence_dir)
