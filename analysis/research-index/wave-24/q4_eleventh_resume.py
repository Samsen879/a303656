#!/usr/bin/env python3
"""One signed q4-eleventh phase from the pinned #345 generation stack."""
import argparse
import ast
from pathlib import Path
import sys
from types import ModuleType

import q8_resume as q8

P = 11
LINES = (1,0,6,8,6,0,1,9,2,2,9)
SIGNED_DIGEST = "cdbde5dec1bdf825a2668282d05f9e08faf522e1e02ee10b009808c5b298de59"
SCHEMA = "345-signed-q4-eleventh-phase-v1"


def stamp():
    return q8.digest(q8.packed([q8.stamp(), q8.blob(Path(__file__).read_bytes()), SIGNED_DIGEST]))


def from_anchor(raw):
    rows = [ast.literal_eval(line[7:]) for line in raw.decode().splitlines()]
    q8.need(q8.blob(raw) == q8.LEDGER_PIN and len(rows) == 121
            and q8.digest(q8.packed(rows)) == q8.CANONICAL, "wrong #345 parent anchor")
    return {a:x for q,a,_,x,depth,n10 in rows if q == 4 and depth == 11 and n10 == 12*P**35}


def validate(data, alpha, parents):
    q8.need(data["schema"] == SCHEMA and data["inputs"] == stamp()
            and data["alpha"] == alpha and tuple(data["parent"]) == parents[alpha],
            "q4 phase identity")
    rec = data["record"]
    q8.need(data["selected_second_index"] == LINES[alpha] and len(rec) == P and
            [r[0] for r in rec] == list(range(P)), "q4 selected chart coverage")
    for _, address, pivots, roots, residues in rec:
        q8.need(len(address) == 7 and len(pivots) == 2 and len(set(pivots)) == 2
                and len(roots) == len(residues) == 12 and len(set(map(tuple,roots))) == 12
                and all(0 < c < P for c in residues), "q4 signed gate coverage")
    q8.need(len({tuple(x[1]) for x in rec}) == P
            and data["n10"] == 12*P**35 and data["n11"] == 0, "q4 phase count")


def hooks(paths):
    tree=ast.parse(paths["plane_certificate.py"].read_bytes())
    original=[n for n in tree.body if isinstance(n,ast.FunctionDef)
              and n.name in {"independent_pivot","signed_packet"}]
    q8.need(len(original)==2,"wrong signed-hook source")
    return ast.Module(body=original,type_ignores=[])


def run_phase(paths, parents, alpha, dest):
    if dest.exists():
        validate(q8.load_checked(dest),alpha,parents)
        print(f"reused signed q4 alpha={alpha}")
        return
    base=paths["replay.py"].parent
    frozen=paths["final_cpp_canonical.json"].parent
    sys.path[:0]=[str(base),str(frozen),str(paths["eighth_one_parent.py"].parent)]
    sys.argv=[str(paths["q4_eleventh.py"]),str(frozen)]
    tenth=ModuleType("q4_tenth")
    sys.modules[tenth.__name__]=tenth
    definitions=paths["q4_tenth.py"].read_text().split("\nlines=",1)[0]
    exec(compile(definitions,str(paths["q4_tenth.py"]),"exec"),tenth.__dict__)
    defs,tail=paths["q4_eleventh.py"].read_text().split("\nlines=",1)
    env={"__name__":"signed_q4_eleventh","_alpha":alpha}
    exec(compile(defs,str(paths["q4_eleventh.py"]),"exec"),env)
    env["newton"]=env["packet5"]
    exec(compile(hooks(paths),str(paths["plane_certificate.py"]),"exec"),env)
    env.update(packet5=env["signed_packet"],pivot=env["independent_pivot"])
    tail=q8.replace_once("lines="+tail,"for alpha in range(p):","for alpha in [_alpha]:")
    exec(compile(tail,str(paths["q4_eleventh.py"]),"exec"),env)
    (i,parent,record),=env["ledger"]
    data=dict(schema=SCHEMA,inputs=stamp(),alpha=i,parent=parent,record=record,
              selected_second_index=env["lines"][i],n10=env["n10"],n11=0)
    validate(data,alpha,parents)
    q8.save_once(dest,data)
    validate(q8.load_checked(dest),alpha,parents)
    print(f"committed signed q4 alpha={alpha} charts=11 sha256={q8.digest(dest.read_bytes())}")


def main():
    q8.need(__debug__,"assertions must be enabled")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input-root",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--alpha",type=int,choices=range(P))
    args=p.parse_args()
    root=args.input_root.resolve()
    paths,_=q8.pins(root)
    parents=from_anchor((root/"a303656-codex-audit/evidence/693/input-345").read_bytes())
    q8.need(set(parents)==set(range(P)),"incomplete q4 parents")
    if args.alpha is not None:
        run_phase(paths,parents,args.alpha,args.output/f"alpha-{args.alpha:02}.json")
    else:
        done=[]
        for a in range(P):
            f=args.output/f"alpha-{a:02}.json"
            if f.exists():
                validate(q8.load_checked(f),a,parents)
                done.append(a)
        print(f"verified signed q4 alphas={done}; pending={sorted(set(range(P))-set(done))}")


if __name__=="__main__":
    main()
