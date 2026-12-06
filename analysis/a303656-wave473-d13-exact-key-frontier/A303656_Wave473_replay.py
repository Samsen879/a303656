#!/usr/bin/env python3
"""Replay the scoped j=1 status ledger. No native stock or Lean code is executed."""

import argparse
import ast
from collections import Counter
from copy import deepcopy
from hashlib import sha1, sha256
import json
from pathlib import Path
import re

WHOLE = {3296:(279089,17), 3300:(148417,1), 3318:(148417,17), 3323:(111361,17)}
NARROW = {3338:(633313,17), 3342:(1649,17), 3345:(74593,17)}
TOOLS = {3340,3347}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(snapshot):
    scope = snapshot["scope"]
    require((scope["receiver"],scope["j"],scope["anchors"]) == (1694572635,1,[1694572635,337744603]),
            "wrong original full key scope")
    baseline = snapshot["baseline_3158"]["keys"]
    by_status = Counter(state for key,state in baseline)
    native = {tuple(key) for key,state in baseline}
    require(len(native) == len(baseline) == 74 and by_status == {"open":55,"excluded":14,"empty":5},
            "incorrect baseline")
    require(all(len(key) == 2 and key[0] > 0 and key[1] in (1,17) for key in native),
            "invalid signed key")
    remaining = {tuple(key) for key,state in baseline if state=="open"}
    inherited_six = {tuple(key) for key in snapshot["inherited_six"]}
    require(len(inherited_six) == 6 and inherited_six <= remaining, "bad inherited step")
    remaining -= inherited_six
    require(remaining == set(native) - ({tuple(key) for key,state in baseline if state!="open"} | inherited_six)
            and len(remaining) == 49, "incorrect 49-key start")
    atlas = set(map(tuple,snapshot["atlas_3303_live"]))
    require(len(atlas)==len(snapshot["atlas_3303_live"])==47, "incorrect atlas count")

    projections = {p["pr"]:p for p in snapshot["projections"]}
    require(set(projections) == set(NARROW), "wrong projection set")
    observed = [len(remaining)]
    expected_prs = [3296,3300,3314,3318,3323,3338,3342,3345,3340,3347]
    require([s["pr"] for s in snapshot["timeline"]] == expected_prs, "timeline scope or order changed")
    for step in snapshot["timeline"]:
        pr = step["pr"]
        if pr in WHOLE:
            key = tuple(step["key"])
            require(key == WHOLE[pr] and key in remaining and
                    step["role"] == "whole_key_exclusion" and step["claims_whole_key"] is True,
                    "invalid signed whole-key transition")
            remaining.remove(key)
            if pr == 3300:
                require(remaining == atlas, "exact atlas set differs")
        elif pr == 3314:
            c = snapshot["class_3314"]
            touched = {tuple(k) for k,num,other in c["components"]}
            target = [(num,other) for k,num,other in c["components"] if k == [55969,17]]
            require(step["role"] == "class_only" and step["claims_whole_key"] is False and
                    step["key"] == [55969,17] and c["whole_key_excluded"] is False and
                    c["cleared_residue"] == 62017 and target == [(11,0)] and
                    len(touched) == len(c["components"]) == c["touched"] == 24 and touched <= remaining and
                    all(num > 0 or other > 0 for k,num,other in c["components"]),
                    "class-only update cannot delete a whole key")
        elif pr in NARROW:
            p = projections[pr]
            require(step["role"] == "projection_only" and step["claims_whole_key"] is False and
                    p["whole_key_excluded"] is False,
                    f"#{pr} has projection evidence only")
            require(tuple(step["key"]) == tuple(p["key"]) == NARROW[pr] and NARROW[pr] in remaining and
                    p["signed_keys_open"] == len(remaining), "projection key is not live")
            require(int(p["before"]) == int(p["passing"])+int(p["removed"]) and int(p["passing"]) > 0,
                    "projection count identity failed")
        else:
            require(pr in TOOLS and step["role"] == "conditional_tool" and
                    step["claims_whole_key"] is False and "key" not in step,
                    "conditional tool supplies no original signed-key exclusion")
        require(step["open_after"] == len(remaining), "claimed timeline count differs")
        observed.append(len(remaining))
    final = snapshot["final"]
    require(len(remaining)==len(final["keys"])==final["open"]==45 and remaining==set(map(tuple,final["keys"])),
            "final key set differs")
    require(final["empty"] == 5 and final["nonempty_excluded"] == len(native)-len(remaining)-5 == 24,
            "final partition differs")
    return observed


def verify_readbacks(snapshot, read_bytes):
    sources = snapshot["source_ids"]
    seen = set()
    data = {}
    for p in sources:
        raw = read_bytes(p)
        header = f"blob {len(raw)}".encode()+bytes([0])
        require(len(raw)==p["bytes"] and sha256(raw).hexdigest()==p["sha256"] and
                sha1(header+raw).hexdigest()==p["git_blob"], "wrong exact source bytes")
        path = Path(p["path"])
        require((p["commit"],path) not in seen, "duplicate source pin")
        seen.add((p["commit"],path))
        data[p["pr"],path.name] = raw

    def unique(pr, ending):
        body, = (raw for (key,name),raw in data.items() if key==pr and name.endswith(ending))
        return json.loads(body)

    src = unique(3158,"receipt.json")
    phase, = (x for x in src["phases"] if x["j"]==1)
    stated_baseline = [
        [w["key"],"open" if w["open_orientation_count"] else "empty" if w["projected"]==0 else "excluded"]
        for w in phase["windows"]
    ]
    require(stated_baseline==snapshot["baseline_3158"]["keys"] and
            src["scope"].startswith("fixed-U 1694572635;"), "source baseline differs")
    ancestor = unique(3303,"receipt.json")
    require((ancestor["receiver"],ancestor["j"],ancestor["anchors"])==(1694572635,1,[1694572635,337744603]),
            "wrong scoped atlas")
    native_atlas = [k for k,_ in ancestor["by_key"]]+ancestor["non31_only"]
    require(sorted(native_atlas)==snapshot["atlas_3303_live"], "original atlas set differs")
    script = data[3303,"d13-j1-owner31-projection-atlas.py"]
    expr, = (a.value for a in ast.parse(script).body
             if isinstance(a,ast.Assign) and any(isinstance(k,ast.Name) and k.id=="RETIRED" for k in a.targets))
    require(ast.literal_eval(expr)==set(map(tuple,snapshot["inherited_six"])) | {WHOLE[3296],WHOLE[3300]},
            "original atlas retirements differ")

    for pr,key in WHOLE.items():
        r = unique(pr,"receipt.json")
        require(tuple(r["key"])==key and (r["receiver"],r["j"],r["anchors"],r["excluded"]) ==
                (1694572635,1,[1694572635,337744603],True), "wrong original whole-key receipt")
    n = unique(3314,"receipt.json")
    require(not n["closed_keys"] and n["residue"]==62017 and n["target"]==[55969,17]
            and [[a["key"],len(a["classes_left"]),a["native_non31_arms"]] for a in n["applied"]] ==
            snapshot["class_3314"]["components"], "original class-only update differs")

    for row in snapshot["projections"]:
        pr = row["pr"]
        r = unique(pr,"receipt.json")
        require(r["key"]==row["key"] and r["whole_key_excluded"] is False and r["signed_keys_open"]==45 and
                (r["receiver"],r["j"],r["anchors"]) == (1694572635,1,[1694572635,337744603]), "projection scope mismatch")
        if pr==3338:
            before,after,removed = (r[k] for k in ("native_u_before","native_u_passing_17_cubed","native_u_removed"))
        elif pr==3342:
            bands = r["native_bands"]
            before = sum(b["coarse_pass"] for b in bands)
            after = sum(b["exact_local_pass"] for b in bands)
            removed = sum(b["singular_removed"] for b in bands)
            require((removed,after)==(r["total_singular_removed"],r["total_exact_local_pass"]),
                    "band subtotals differ")
        else:
            before,after,removed = (r["p41"][k] for k in ("coarse_addresses","exact_local_addresses","newly_removed_addresses"))
        require((before,after,removed)==tuple(int(row[k]) for k in ("before","passing","removed")),
                "original exact count differs")

    lean = data[3336,"J1Published.lean"].decode()
    literal = re.search(r"def after3323 : List Key := \[(.*?)\]",lean,re.S).group(1)
    require([[int(i),int(j)] for i,j in re.findall(r"key (\d+) (\d+)",literal)]==snapshot["final"]["keys"],
            "published formal final list differs")
    for name in ("ClippedCRT.lean","SignedStockWindow.lean"):
        require(data[3340,name]==data[3347,name],"imported Lean core differs")


def negative_control(snapshot):
    forged = deepcopy(snapshot)
    key = [1649,17]
    steps = forged["timeline"]
    start = next(i for i,s in enumerate(steps) if s["pr"]==3342)
    steps[start]["role"] = "whole_key_exclusion"
    steps[start]["claims_whole_key"] = True
    for s in steps[start:]:
        s["open_after"] = 44
    proj = next(p for p in forged["projections"] if p["pr"]==3342)
    proj.update(whole_key_excluded=True,signed_keys_open=44)
    forged["final"]["open"] = 44
    forged["final"]["nonempty_excluded"] = 25
    forged["final"]["keys"].remove(key)
    require(len(forged["final"]["keys"])==44 and sum(forged["final"][k] for k in ("open","empty","nonempty_excluded"))==74,
            "bad mutation, final partition should still balance")
    try:
        validate(forged)
    except ValueError as error:
        require(str(error)=="#3342 has projection evidence only","mutation failed for wrong reason")
        print("Rejected coherent 44-key mutation: #3342 has projection evidence only.")
    else:
        raise ValueError("forged closure accepted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root",type=Path,help="also validate downloaded bytes at ROOT/<commit>/<path>")
    args = parser.parse_args()
    source = Path(__file__).with_name("A303656_Wave473_status.json")
    data = json.loads(source.read_text())
    if args.source_root is not None:
        verify_readbacks(data,lambda p:(args.source_root/p["commit"]/p["path"]).read_bytes())
    observed = validate(data)
    print("j=1 exact open timeline:", " -> ".join(map(str,observed)))
    print("Final: 45 open, 24 nonempty exclusions, 5 initially empty; all 3 projected keys remain live.")
    negative_control(data)


if __name__ == "__main__":
    main()
