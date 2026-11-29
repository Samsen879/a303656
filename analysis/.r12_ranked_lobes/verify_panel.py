from math import gcd, prod
from rank86 import GM, arith, check, vp
from rect85 import compress
from window77 import panel

R = panel()
targets = (
    (55511151231259980715145386295426937012,
     (211,67,199), {211:1,67:2,199:2}, (5,19,245), (10,10)),
    (55511151231259980715146085842354531912,
     (71,5591,6299,23,53), {71:1,5591:1,6299:1,23:3,53:3},
     (5,18,204), (6,8)),
)
assert len(R)==8059
assert all(R[p][0]==m for p,m in GM.items())
for n,P,expected,control,shape in targets:
    F,rs,(A,B,*Q),K,covered = arith(n,P)
    rem = set(R)-GM.keys()
    V = prod(rs)
    g = gcd(V,prod(rem))
    assert {p:vp(V,p) for p in rem if g%p==0} == expected
    assert all(R[p][0]==p**(1+(p%4==1)) for p in P)
    hit = {i for i,r in enumerate(rs) if any(r%m==0 for m,_,_ in R.values())}
    w = tuple(range(1,len(F)+1))
    assert hit==covered
    assert (len(hit),len(F)-len(hit),sum(w[i] for i in range(len(F)) if i not in hit))==control
    old = compress(A,B,Q,w)
    new = check(A,B,Q,w)
    assert old[0]==new[0] and old[2][:2]==shape
    print('panel PASS exposure',expected,'R85 stats',old[2],'R86 work',new[2])
assert 523 not in R
