"""Independent audit of next-batch rectangle/cube factors; never changes s=76.

Literal order and joint-freshness checks, collision-pattern enumeration,
closed coupon coefficients, and integer polynomial convolution.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from math import prod,isqrt
import gzip,json,hashlib

src=Path(__file__).resolve().parents[1]/'agent_endpoint'
blob=(src/'sf35803_extension_certificate.json.gz').read_bytes()
assert hashlib.sha256(blob).hexdigest()=='3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540'
ledger=json.loads(gzip.decompress(blob))
seq=[(m,sorted(p for p in m['rows'] if p%4==3)) for m in reversed(ledger['moves'])]
seq=[(m,ps) for m,ps in seq if ps]
i=next(i for i,(_,ps) in enumerate(seq) if ps==[379,4159])
assert [ps for _,ps in seq[i:i+3]]==[[379,4159],[1783],[163,811]]
def factors(n):
    out=[];p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:out.append(n)
    return out
def order(a,p):
    assert all(p%d for d in range(2,isqrt(p)+1))
    n=p-1
    for ell in factors(n):
        while n%ell==0 and pow(a,n//ell,p)==1:n//=ell
    assert pow(a,n,p)==1 and all(pow(a,n//ell,p)!=1 for ell in factors(n))
    return n
def v3(n):
    e=0
    while n%3==0:n//=3;e+=1
    return e
ps=[p for _,rows in seq[:i+3] for p in rows]
orders={p:(order(9,p),order(pow(5,18,p),p)) for p in ps}
assert {p:orders[p] for p in (379,4159,1783,163,811)}=={
    379:(189,7),4159:(2079,3),1783:(297,9),163:(81,3),811:(405,45)}
assert all(v3(orders[p][0])<=2 and v3(orders[p][1])<=1 for _,rows in seq[:i] for p in rows)
assert all(v3(orders[p][1])<=1 for _,rows in seq[:i+1] for p in rows)
assert all(v3(orders[p][0])<=3 for _,rows in seq[:i+2] for p in rows)
print('PASS: all prior-row literal orders prove joint freshness of all three digits.')

q=811;z=next(x for x in range(2,q) if pow(x,3,q)==1)
roots=[pow(z,j,q) for j in range(3)]
exceptional={s*a%q for a in roots for s in (1,-1)}
assert len(exceptional)==6
for V in combinations(roots,2):
    for a in range(1,q):
        grid=[[(a*u+v)%q for v in V] for u in roots]
        before=sorted(Counter(sum(grid,[])).values())
        after=[sorted(Counter(sum([grid[j] for j in range(3) if j!=cut],[])).values()) for cut in range(3)]
        if a in exceptional:
            assert before==[1,1,1,1,2]
            assert sorted(after)==sorted([[1,1,1,1],[1,1,1,1],[1,1,2]])
        else:assert before==[1]*6 and after==[[1]*4]*3
print('PASS: all 3 column pairs and 810 coefficient ratios have the stated pattern.')

def coupon2(p,q,r):
    coeff=((p-3)*(q-3),3*(p+q-5),6)
    assert sum(coeff)==p*q
    return (F(p-1,p)*F(q-1,q))**r*sum(F(a,p*q)*F(3,3-j)**r for j,a in enumerate(coeff))
for r in (10,11):
    U=F(163,162)*F(811,810)
    rect=U**(-r)*F(6**r,163*811)*(160*(F(806,6**r)+F(4,5**r)+F(1,4**r))+F(2422,4**r)+F(10,3**r)+F(1,2**r))
    single=F(1782,1783)**r*(F(1780,1783)+F(3,1783)*F(3,2)**r)
    ff={1:single*rect}
    U3=prod(F(p,p-1) for p in (1783,163,811))
    for k in (2,3):
        poly={0:1}
        for p,cap,weight in ((1783,3*k,3),(163,3,3*k),(811,3,3*k)):
            out=Counter()
            for d,n in poly.items():out[d]+=n*(p-weight);out[d+cap]+=n*weight
            poly=out
        den=1783*163*811;N=9*k
        assert sum(poly.values())==den and max(poly)<N
        ff[k]=U3**(-r)*sum(F(n,den)*F(N,N-d)**r for d,n in poly.items())
    p,q=379,4159
    aa=((p-3)*(q-3),3*(p+q-5),6)
    new=(F(p-1,p)*F(q-1,q))**r*sum(F(n,p*q)*F(3,3-j)**r*ff[3-j] for j,n in enumerate(aa))
    old=coupon2(379,4159,r)*single*coupon2(163,811,r)
    if r==10:
        assert rect<F(247,100) and new<F(12,5) and old>F(829,100)
        assert F(24,5)*F(240,829)<F(7,5)
    else:
        assert new<F(651,125) and old>F(3343,125)
        assert F(77,2)*F(651,3343)<F(15,2)
    print('PASS r=',r,'new=',float(new),'old=',float(old),'(displays only)')
print('These are conditional-moment audits, not a new integer stopping gate.')
