#!/usr/bin/env python3
"""Independently verify the sealed (17,17) candidate handoff without stock tests."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
RECEIPT="650e3a20f72f3efc5b431aee3eefe7a2541d9a9fda8a78c6ba0517ffdc620ad6"
INDICES="8d5dc8a4281c5d7b8ef6f0c36db8e504af02c17bcb9d86e25d466202ba45697d"


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw=path.read_bytes()
    need(digest(raw)==pin,f"wrong input digest: {path}")
    return raw


def encode(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def ihash(n):
    return digest(format(n,"x").encode())


def verified(inputs,count_path=HERE/"count_17_17.json",index_path=HERE/"indices_17_17.json"):
    result=loads(read(count_path,RECEIPT))
    row,=result["windows"]
    E=row["E"]
    recorded=loads(read(index_path,INDICES))
    byband=dict(recorded)
    need(len(recorded)==len(byband)==len(row["live_bands"])==23 and not row["inherited_bands"] and
         result["indices_sha256"]==INDICES and result["stock_tests_performed"]==0 and
         "stock_tests" not in result and row["key"]==[17,17] and row["e_phase"]==[17,772140047] and
         row["depth17"]==1 and result["gate_budget"]["prime"] is None and row["counts"][-1]==6327,
         "wrong count-only signed scope")
    stock={i:int(v,16) for i,v in loads(read(inputs/"stocks.json",
          "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))}
    source=inputs/"singleton-replay.py"
    read(source,"4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386")
    N=run_path(str(source))["original_N"]()
    H,hr=divmod((3**69768+1)//2,N)
    q,r=divmod(N,E)
    need(r==hr==0 and E%17==0 and E%289 and q%17==0 and q%289 and
         gcd(E,97)==1 and ihash(N)==result["original_N_sha256"],
         "wrong original quotient for depth one")
    p=17
    square={r*r%p for r in range(p)}
    g=pow(3,22610,p)
    def normalized(u):
        T=(g*(q//p)*pow(u,-1,p)-13*H*(E//p)*u)%p
        return (1-T*T)%p
    t17={u for u in range(1,p) if normalized(u) in square}
    need(t17==set(row["allowed17"]) and normalized(3)==14 and 14 not in square,
         "independent depth-one gate differs")
    old=dict(loads(read(inputs/"signed-route.json",
         "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"))["gate_data"])
    old={p:set(keep) for p,keep in old.items() if p!=17}
    added={int(p):set(keep) for p,keep in row["unit_gates"].items()}
    owners=set()
    D=result["stride"]
    lo,hi=result["original_height"]
    count=volume=0
    entries={}
    for b in row["live_bands"]:
        first,last,n=(b["live"][k] for k in ("first","last","count"))
        active=[]
        for orientation in b["orientations"]:
            owners.update(orientation["edge"])
            owners.update(orientation["prior_cover"])
            if orientation["prior_cover"]:
                need(set(orientation["edge"]).intersection(orientation["prior_cover"]),
                     "wrong inherited orientation label")
            else:
                active.append(orientation)
        need(b["cover"]["blocks"]==[31] and active and all(31 in o["edge"] for o in active) and
             min(o["span"]["first"] for o in active)==first and
             b["prior_covered_prefix"] is None and b["live"]==b["original"] and
             last-first==D*(n-1) and lo<=E*first<=E*last<=hi,
             "wrong exact live band or stock coverage")
        ix=byband.pop(b["r"])
        need(ix==sorted(set(ix)) and digest(encode(ix))==b["index_sha256"] and
             len(ix)==b["counts"][-1],"wrong ordered candidate digest")
        pairs=[]
        for i in ix:
            u=first+D*i
            e=E*u
            need(0<=i<n and u<=last and lo<=e<=hi and (e%32,e%3**19)==tuple(row["e_phase"]) and
                 u%17 in t17 and all(17*u%p in keep for p,keep in old.items()) and
                 all(u%p in keep for p,keep in added.items()),"unverifiable terminal candidate")
            pairs.append((i,u))
        entries[b["r"]]=pairs
        count+=len(ix)
        volume+=n
    owned=prod(stock[i] for i in owners)
    proof,=result["stock_provenance"]["windows"]
    need(not byband and count==6327 and volume==331603620714430 and
         q%owned==0 and gcd(E,owned)==1 and ihash(owned)==proof["union_sha256"],
         "wrong original volume or stock ownership")
    return result,entries,stock


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    a=p.parse_args()
    verified(a.inputs)
    print("verified 6327 sealed candidates, actual depth one and block-31 ownership, zero stock tests")


if __name__=="__main__":
    main()
