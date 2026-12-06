from math import gcd, prod
from rect85 import GM, labels, native, vp
from jointcap79 import legal_labels
from window77 import panel

n,F,rs = native()
R = panel()
assert len(R)==8059
assert all(R[p][0]==m for p,m in GM.items())
value = prod(rs)
remaining = set(R)-GM.keys()
g = gcd(value,prod(remaining))
assert {p:vp(value,p) for p in remaining if g%p==0} == {
    23:3,53:1,311:1,379:1,23719:1}
for p,m,counts in ((23719,23719,(0,1,0)),(311,311,(0,1,0)),
                   (379,379,(0,0,1)),(23,23,(2,1,0)),(53,2809,(0,0,0))):
    assert m==R[p][0]
    K,A = legal_labels(n,F,p,m)
    assert tuple(K.values())==counts
    assert A=={a:sum(1<<i for i in I) for a,I in labels(F,m,K).items()}
    assert A.get(n%m,0)==sum(1<<i for i,r in enumerate(rs) if r%m==0)
assert sum(all(r%m for m,_,_ in R.values()) for r in rs)==19
assert 359 not in R
print('PASS inherited 8059-row panel')
