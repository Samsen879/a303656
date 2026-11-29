from math import gcd, prod
from cut87 import GM, arith, vp
from window77 import panel

R = panel()
assert len(R)==8059 and all(R[p][0]==m for p,m in GM.items())
for n,P,E,hit_count in (
    (55511151231259980715146697567373467712,
     (23,43,199,179,53),{23:2,43:2,199:1,179:1,53:1},4),
    (55511151231259980715153155506001589462,
     (463,5531,23,67,571),{463:1,5531:1,23:2,67:2,571:1},6),
):
    F,rs,_,_,hit = arith(n,P)
    V = prod(rs)
    remaining = set(R)-GM.keys()
    g = gcd(V,prod(remaining))
    assert {p:vp(V,p) for p in remaining if g%p==0}==E
    assert all(R[p][0]==p**(1+(p%4==1)) for p in P)
    assert hit=={i for i,r in enumerate(rs) if any(r%m==0 for m,_,_ in R.values())}
    assert len(hit)==hit_count
    print('panel PASS',n,E,'survivors',len(F)-len(hit))
assert 59 not in R and 3 not in R
