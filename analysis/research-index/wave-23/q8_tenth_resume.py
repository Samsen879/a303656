#!/usr/bin/env python3
"""Run one exact #328 q8_tenth parent and bind its plane coverage to sealed p9."""
import argparse
from collections import Counter
from pathlib import Path
import sys
from types import ModuleType

import q8_resume as q8

HERE = Path(__file__).resolve().parent
P = 11
P9 = HERE/"p9-inputs"
P9_DIGEST = "575411b5a7a340ffcd7b87e1d1554c3a2a4e0d8c9211a82c6ae4716ff80ad807"
P10_DIGEST = "903e20e3417e6e4f8c5689e238cc9b740c69746a39e6d92384a4a23d697736e5"
SCHEMA = "345-q8-tenth-phase-v1"


def stamp():
    return q8.digest(q8.packed([q8.stamp(), q8.blob(Path(__file__).read_bytes()), P9_DIGEST]))


def snapshot(alpha, parents):
    index = q8.json.loads((P9/"coverage.json").read_bytes())
    q8.need(index["canonical_digest"] == P9_DIGEST and index["committed"] == 11
            and [x["alpha"] for x in index["files"]] == list(range(P)), "bad Wave 22 index")
    path = P9/f"alpha-{alpha:02}.json"
    h = q8.digest(path.read_bytes())
    q8.need(h == index["files"][alpha]["sha256"], "bad Wave 22 shard digest")
    payload = q8.load_checked(path)
    q8.validate_phase(payload, alpha, parents[alpha])
    return payload, h


def validate(data, alpha, parents):
    p9, h = snapshot(alpha, parents)
    q8.need(data["schema"] == SCHEMA and data["inputs"] == stamp()
            and data["p9_sha256"] == h and data["alpha"] == alpha
            and tuple(data["parent"]) == parents[alpha], "p10 checkpoint source mismatch")
    families, gaps = Counter(), Counter()
    for row in data["record"]:
        ij = tuple(row[0])
        q8.need(len(ij) == 2 and all(0 <= k < P for k in ij), "bad chart address")
        if len(row) == 4:
            q8.need(0 < row[3] < P, "zero earlier veto")
            families[ij,"p9"] += 1
        else:
            q8.need(len(row) == 8 and row[6] in (4,5), "incorrect p10 gap")
            families[ij,row[6]] += 1
            gaps[row[6]] += 1
    charts = {ij for ij,_ in families}
    # Cross-check the singular chart IDs against the independently frozen p9.
    q8.need(charts == {tuple(ij) for ij,rho,info in p9["record"] if rho == 0}
            and len(charts) == P, "p9/p10 singular chart addresses disagree")
    q8.need(all(families[ij,"p9"] == 8 and families[ij,4] == families[ij,5] == 1 for ij in charts)
            and gaps == {4:P,5:P} and data["n9"] == p9["n9"] == 2*P**32
            and data["n10"] == 0, "p10 count mismatch")
    q8.need(q8.packed(data["planes"]) == q8.packed(p9["planes"]), "p9/p10 physical planes differ")


def run_phase(paths, parents, alpha, dest):
    p9, h = snapshot(alpha, parents)
    if dest.exists():
        validate(q8.load_checked(dest), alpha, parents)
        print(f"reused p10 alpha={alpha}")
        return

    base = paths["replay.py"].parent
    frozen = paths["final_cpp_canonical.json"].parent
    sys.path[:0] = [str(base), str(frozen), str(paths["eighth_one_parent.py"].parent)]
    sys.argv = [str(paths["q8_tenth.py"]), str(frozen)]
    ninth = ModuleType("q8_ninth")
    sys.modules[ninth.__name__] = ninth
    exec(compile(paths["q8_ninth.py"].read_bytes(),str(paths["q8_ninth.py"]),"exec"),ninth.__dict__)
    q8.expected_parent(ninth.__dict__,alpha,parents)

    src = paths["q8_tenth.py"].read_text()
    src = q8.replace_once(src, "\nrun()\n","\n")
    src = q8.replace_once(src, "    for alpha in range(p):","    for alpha in [_alpha]:")
    src = q8.replace_once(src, "    sample_pending=True","    sample_pending=(_alpha==0)")
    src = q8.replace_once(src,"    q4_control()","    if _alpha==0:\n        q4_control()")
    src = q8.replace_once(src, "                record.append((ij,b,D,cols,L,off,gap,sorted(Q.items())))",
                          "                record.append((ij,b,D,cols,L,off,gap,sorted(Q.items())))\n"
                          "                _planes.append(physical(restore,b,D))")
    src = q8.replace_once(src,"        ledger.append((alpha,X,record))",
                         "        ledger.append((alpha,X,record))\n        _result.append((alpha,X,record,n9))")
    planes, result = [], []
    env = {"__name__":"pinned_q8_tenth","_alpha":alpha,"_planes":planes,"_result":result}
    exec(compile(src,str(paths["q8_tenth.py"]),"exec"),env)
    exec(compile(q8.source_parts(paths),str(paths["plane_certificate.py"]),"exec"),env)
    env["run"]()
    (i,parent,record,n9), = result
    data = {"schema":SCHEMA,"inputs":stamp(),"p9_sha256":h,"alpha":i,"parent":parent,
            "record":record,"n9":n9,"n10":0,"planes":sorted(planes)}
    validate(data,alpha,parents)
    q8.save_once(dest,data)
    validate(q8.load_checked(dest),alpha,parents)
    print(f"committed p10 alpha={alpha} planes=22 sha256={q8.digest(dest.read_bytes())}")


def main():
    q8.need(__debug__,"assertions must be enabled")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input-root",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--alpha",type=int,choices=range(P))
    args=p.parse_args()
    paths, parents=q8.pins(args.input_root.resolve())
    if args.alpha is not None:
        run_phase(paths,parents,args.alpha,args.output/f"alpha-{args.alpha:02}.json")
    else:
        done=[]
        for a in range(P):
            f=args.output/f"alpha-{a:02}.json"
            if f.is_file():
                validate(q8.load_checked(f),a,parents)
                done.append(a)
        print(f"verified p10 alphas={done}; pending={sorted(set(range(P))-set(done))}")


if __name__ == "__main__":
    main()
