#!/usr/bin/env python3
"""Optional singleton refinement using two public denominator-unit square gates."""
from argparse import ArgumentParser
from json import loads
from math import gcd
from pathlib import Path

from replay import canonical, crt, digest, need

ROUTE_PIN="761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"
SCOPE_PIN="0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"


def pinned(path,sha):
    raw=path.read_bytes()
    need(digest(raw)==sha,"wrong input pin")
    return loads(raw)


def replay(scope,route):
    target=scope["controls"]["paired_and_singleton"]
    s,sign=target["key"]
    F,remainder=divmod(target["denominator"],s)
    need((s,sign,F,remainder)==(633313,17,44207255603145529268429377537,0)
         and route["route"]["key"]==[1,17] and route["route"]["phase"]==10,
         "not the archived base denominator")
    a,d,n=(target["singleton_progression"][k] for k in ("first","stride","addresses"))
    gates=dict(route["gate_data"])
    index={}
    for p in (11,41):
        need(gcd(F*s*d,p)==1 and len(set(gates[p]))==len(gates[p]) and all(0<v<p for v in gates[p]),
             "denominator unit or route gate differs")
        index[p]=sorted((value-s*a)*pow(s*d,-1,p)%p for value in gates[p])
    combined=sorted(crt(x,11,y,41) for x in index[11] for y in index[41])
    need(len(combined)==len(set(combined))==80,"CRT residues collide")

    def count(r,m):
        return max(0,(n-1-r)//m+1)

    after11=sum(count(x,11) for x in index[11])
    both=sum(count(x,451) for x in combined)
    need((n,after11,both)==(387009786,140730832,68649185),"singleton control differs")
    return dict(key=[s,sign],branch="block31_singleton",base_progression=target["singleton_progression"],
                index_classes=index,joint_modulus=451,joint_index_classes=combined,
                projected_addresses_before=n,after11=after11,after11_and41=both,
                paired_count_inherited=target["paired_smaller_addresses"])


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--scope",type=Path,required=True)
    p.add_argument("--route",type=Path,required=True)
    args=p.parse_args()
    print(canonical(replay(pinned(args.scope,SCOPE_PIN),pinned(args.route,ROUTE_PIN))).decode(),end="")
