#!/usr/bin/env python3
"""Recompute the #345 prefix, join frozen certified late phases, and run the original tail."""
import argparse
import json
from pathlib import Path
import sys
import time

import q8_resume as q8
import q8_tenth_resume as p10
import q4_eleventh_resume as q4

HERE = Path(__file__).resolve().parent


def index(name, stage, digest):
    path = HERE/name/"coverage.json"
    m = json.loads(path.read_bytes())
    q8.need(m["stage"] == stage and m["digest" if name == "q4-inputs" else "p10_digest"] == digest,
            f"wrong {name} canonical pin")
    q8.need([item["alpha"] for item in m["files"]] == list(range(11)), f"wrong {name} phase set")
    return m["files"]


def load_phase(name, row, key):
    path = HERE/name/f"alpha-{row['alpha']:02}.json"
    q8.need(q8.digest(path.read_bytes()) == row[key], f"wrong {name} phase hash")
    return q8.load_checked(path)


def main():
    q8.need(__debug__, "assertions must be enabled")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input-root",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    root=args.input_root.resolve()
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=True)
    paths,parents=q8.pins(root)
    anchor=(root/"a303656-codex-audit/evidence/693/input-345").read_bytes()
    q4parents=q4.from_anchor(anchor)
    nine=json.loads((HERE/"p9-inputs/coverage.json").read_bytes())
    q8.need(nine["canonical_digest"]==p10.P9_DIGEST and nine["committed"]==11,"wrong p9 provenance")
    ten=index("p10-inputs","q8_tenth",p10.P10_DIGEST)
    eleven=index("q4-inputs","signed_q4_eleventh",q4.SIGNED_DIGEST)
    stages={}
    ledgers=[[],[],[]]
    frozen=[]
    for a in range(11):
        x,h=p10.snapshot(a,parents)
        y=load_phase("p10-inputs",ten[a],"p10_sha256")
        z=load_phase("q4-inputs",eleven[a],"sha256")
        p10.validate(y,a,parents)
        q4.validate(z,a,q4parents)
        q8.need(y["p9_sha256"]==h==nine["files"][a]["sha256"],"p9 binding")
        for ledger, data in zip(ledgers,(x,y,z)):
            ledger.append((a,data["parent"],data["record"]))
        frozen.append((x,y,z))
    for ledger,h in zip(ledgers,(p10.P9_DIGEST,p10.P10_DIGEST,q4.SIGNED_DIGEST)):
        q8.need(q8.digest(q8.packed(ledger))==h,"late canonical ledger mismatch")
    print("validated 33 frozen phases and three canonical digests",flush=True)

    def timed(name,start):
        stages[name]=round(time.monotonic()-start,6)
        print(f"PASS {name} {stages[name]:.3f}s",flush=True)

    original=paths["plane_certificate.py"].read_text()
    split=original.index('\nreplay("q8_ninth.py"')
    prefix=original[:split]
    tail=original[original.index("\ndef same(X,tags,n):"):]
    base=paths["replay.py"].parent
    data=paths["final_cpp_canonical.json"].parent
    sys.path[:0]=[str(base),str(data),str(paths["eighth_one_parent.py"].parent)]
    sys.argv=[str(paths["plane_certificate.py"]),str(data),str(paths["q8_ninth.py"].parent)]
    env={"__name__":"__main__"}
    start=time.monotonic()
    exec(compile(prefix,str(paths["plane_certificate.py"]),"exec"),env)
    timed("original prefix through q4_tenth",start)

    def tup(x):
        return tuple(map(tup,x)) if isinstance(x,list) else x

    observe,chart,red=map(env.get,("observe","chart","red"))
    for a,(x,y,z) in enumerate(frozen):
        observe(8,a,tuple(x["parent"]),"nine",x["n9"])
        observe(8,a,tuple(y["parent"]),"close",y["n10"])
        for tag,payload in (("8-nine",x),("8-ten",y)):
            for plane in payload["planes"]:
                chart(tag,tuple(payload["parent"]),tup(plane))
        observe(4,a,tuple(z["parent"]),"close",z["n11"])
        for record in z["record"]:
            chart("4-eleven",tuple(z["parent"]),red(record[1]))

    from contextlib import redirect_stdout
    start=time.monotonic()
    with (out/"tail.stdout").open("w",buffering=1) as f, redirect_stdout(f):
        exec(compile(tail,str(paths["plane_certificate.py"]),"exec"),env)
    timed("original cross-chart assertions, 121 rows and index1",start)
    ledger=env["ledger"]
    stdout=(out/"tail.stdout").read_bytes()
    regenerated=b"".join(s for s in stdout.splitlines(keepends=True) if s.startswith(b"parent "))
    q8.need(regenerated==anchor and env["r"].digest(ledger)==q8.CANONICAL,"final ledger differs")
    catalogue=[]
    for a,x in sorted(q4parents.items()):
        tags=["4-eight","4-nine","4-ten","4-eleven"]
        catalogue.append(dict(alpha=a,parent=x,stages={k:sorted(env["charts"][k,x]) for k in tags},
                              first_failure=11,last_nonzero=12*11**35,n11=0))
    (out/"parent_ledger.txt").write_bytes(regenerated)
    (out/"q4-join.json").write_text(json.dumps(catalogue,indent=2)+"\n")
    report=dict(rows=len(ledger),final_ledger_sha256=q8.digest(regenerated),canonical_digest=q8.CANONICAL,
                q4_qualified_addresses=121,first_failure_distribution=dict(sorted(env["Counter"](v[4] for v in ledger).items())),
                reused=["Wave 22 q8 p9","Wave 23 q8 p10","Wave 24 signed q4 p11"],
                stages_seconds=stages,index1_original_assertions_passed=True)
    (out/"coverage.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":
    main()
