#!/usr/bin/env python3
"""Exact pre-tail work reduction on original (1,1), without terminal scan."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path
from subprocess import run

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
GROUPS={"7-13-29":(7,13,29),"29-223":(29,223)}


def check(path,expected):
    raw=path.read_bytes()
    if sha256(raw).hexdigest()!=expected:
        raise ValueError(f"wrong original pin {path}")
    return raw


def read_module(path,pin):
    check(path,pin)
    return run_path(str(path))


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--group",choices=tuple(GROUPS),default="7-13-29")
    p.add_argument("--old-census",type=Path,default=ROOT/"D13_j9_post4_frontier"/"census")
    args=p.parse_args()
    r=args.inputs
    primes=GROUPS[args.group]
    K=prod(primes)
    proof=loads(check(HERE/"scope_1_1.json","574db729dfa956e329e356048e122371c35da6167dbba066203e2a6e28557d50"))
    scope=read_module(r/"scope-replay.py","811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    short=read_module(r/"shortlist-replay.py","67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19")
    ar=read_module(r/"singleton-replay.py","4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386")
    receiver=read_module(ROOT/"D13_j9_951473_two_gates"/"replay.py",
                         "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    native=receiver["receiver"](r,scope)[:-1]
    gates=dict(loads(check(r/"signed-route.json",
               "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"))["gate_data"])
    E=proof["E"]
    D=proof["stride"]
    allowed=[set(gates[p]) if p in (7,13) else
             receiver["allowed"](receiver["unit_gate"](E,p,native),p) for p in primes]
    plan=short["wheel_plan"](ar,gates,1,E)

    def count(first,n,expected,compare=False):
        m,X,q,Y=short["shift_wheels"](plan,first)
        choices=[[(u-first)*pow(D,-1,p)%p for u in values]
                 for p,values in zip(primes,allowed)]
        bases=[K//p*pow(K//p,-1,p) for p in primes]
        targets=sorted(sum(a*b for a,b in zip(address,bases))%K for address in product(*choices))
        left=" ".join(map(str,X))
        right=" ".join(map(str,Y))
        header=(m,q,n,pow(m,-1,q),pow(q,-1,m),K,pow(m,-1,K),pow(q,-1,K),len(targets),len(X),len(Y))
        data=" ".join(map(str,header))+"\n"+" ".join(map(str,targets))+f"\n{left}\n{right}\n"
        raw,passing=map(int,run([str(HERE/"prefix_join")],input=data,capture_output=True,
                                 text=True,check=True).stdout.split())
        if raw!=expected:
            raise ValueError("grouped prefix count missed original CRT addresses")
        if compare:
            # The reference protocol expects at least three masks.
            # The all-residue mask in this sample is an identity filter.
            controls=list(zip(primes,allowed))
            if len(controls)<3:
                controls.append((7,set(range(7))))
            header=(m,q,n,pow(m,-1,q),pow(q,-1,m),len(X),len(Y),len(controls))
            old=" ".join(map(str,header))+"\n"
            for p,values in controls:
                mask="".join("1" if u in values else "0" for u in range(p))
                old+=f"{p} {first%p} {D%p} {mask}\n"
            old+=f"{left}\n{right}\n"
            counts=loads(run([str(args.old_census.resolve())],input=old,
                             capture_output=True,text=True,check=True).stdout)[0]
            if [counts[0],counts[-1]]!=[raw,passing]:
                raise ValueError("independent sample differs")
        return passing

    sample=proof["bands"][0]["first_chunk"]["first"]
    m,X,q,Y=short["shift_wheels"](plan,sample)
    control_n=50_000_000
    base=short["count_join"](m,X,q,Y,control_n)
    cp=count(sample,control_n,base,True)
    result=[]
    for band in proof["bands"]:
        counts={k:count(band[k]["first"],band[k]["length"],band[k]["base_visits"])
                for k in ("first_chunk","tail")}
        result.append(dict(r=band["r"],**counts))
    print(dumps(dict(key=proof["key"],moduli=primes,
                     allowed_counts=[len(x) for x in allowed],
                     base_visits=proof["exact_base_visits"],
                     prefix_visits=sum(b["first_chunk"]+b["tail"] for b in result),
                     control=dict(first=sample,length=control_n,base=base,passes=cp),
                     bands=result,terminal_candidates=None,stock_tests_performed=0),
                sort_keys=True,separators=(",",":")))


if __name__=="__main__":
    main()
