from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

def valuations(m):
    factors={}
    for p in range(2,isqrt(m)+1):
        if p*p>m:
            break
        while m%p==0:
            factors[p]=factors.get(p,0)+1
            m//=p
    if m>1:
        factors[m]=factors.get(m,0)+1
    return factors

n=18641891
tags=[3**c+5**5 for c in (4,10)]
remainders=[(n-s)//9 for s in tags]
assert all((n-s)%9==0 for s in tags)
for m,expected in zip(remainders,({5:1,13:1,151:1,211:1},{13:1,379:1,419:1})):
    f=valuations(m)
    assert f==expected
    assert not any(p<=128 and p%4==3 and v%2 for p,v in f.items())
    assert sum(p%4==3 and v%2 for p,v in f.items())==2

# Count the inverse graph in actual (non-period-aligned) boxes.
# Restrict the same graph first by the nonunit cofactor and then by the sieve address.
q,a,h=151,5,504
U=range(139,587)
V=range(173,919)
q_only=sum((u*v+h)%q==0 for u,v in product(U,V))
cofactor=sum((u*v+h)%(q*a)==0 for u,v in product(U,V))
assert 0<cofactor<q_only
rows={}
for ell in (11,17,19,23):
    if h%ell==0:
        continue
    bad={(u,v) for u,v in product(range(ell),repeat=2) if u*v*(h+u*v)%ell==0}
    assert len(bad)==3*ell-2
    M=a*ell
    # Exact address subdivision, then count the completed modular inverse graph.
    total=0
    for i,j in product(range(M),repeat=2):
        if (i*j+h)%a or (i%ell,j%ell) not in bad:
            continue
        uc=Counter(u%q for u in U if u%M==i)
        vc=Counter(v%q for v in V if v%M==j)
        total+=sum(cnt*vc[-h*pow(x,-1,q)%q] for x,cnt in uc.items() if x)
    direct=sum((u*v+h)%(q*a)==0 and (u%ell,v%ell) in bad for u,v in product(U,V))
    assert total==direct
    rows[ell]=total
assert {(u,v) for u,v in product(range(a),repeat=2) if (u*v+h)%a==0}=={(u,pow(u,-1,a)) for u in range(1,a)}

# Independent complete-CRT and truncated counts for the root statistic.
A=11920928998128131
b=[(A-3**c-5**d)//9 for d,c in product((5,23),(4,10,16))]
ps=(19,47,59)
roots={p:{-v*pow(168,-1,p)%p for v in b} for p in ps}
def crt(ordered):
    n,Q=0,1
    for p,a in ordered:
        n+=Q*((a-n)*pow(Q,-1,p)%p)
        Q*=p
    return n,Q

def histogram(Q,a,lower,upper):
    return Counter(sum(j%p in roots[p] for p in ps)
                   for j in range(lower+(a-lower)%Q,upper,Q))

def moments(counts):
    n=sum(counts.values())
    return [sum(k**r*v for k,v in counts.items())/F(n) for r in (1,2,3)]

ref={}
for p in ps:
    hit=len(roots[p])
    if not ref:
        ref={0:F(p-hit,p),1:F(hit,p)}
    else:
        ref={k:ref.get(k,0)*F(p-hit,p)+ref.get(k-1,0)*F(hit,p)
             for k in range(len(ref)+1)}
for Q in (11,121):
    for a in (0,1,Q-1):
        assert moments(histogram(Q,a,0,Q*prod(ps)))==moments(ref)
        lower,upper=12001,27139
        sample=histogram(Q,a,lower,upper)
        M=sum(sample.values())
        for r in range(len(ps)+1):
            joint=0
            for subset in combinations(ps,r):
                for digits in product(*(roots[p] for p in subset)):
                    t,P=crt([(Q,a),*zip(subset,digits)])
                    joint+=(upper-1-t)//P-(lower-1-t)//P
            assert joint==sum(v*len(tuple(combinations(range(j),r))) for j,v in sample.items())
        for t in (F(3,4),F(5,8)):
            assert sum(t**k*v for k,v in sample.items())>0
# A noncoprime cut fixes I_19 and gives different means, even in an exact period.
r=next(iter(roots[19]))
a=next(i for i in range(19) if i not in roots[19])
assert moments(histogram(19,r,0,prod(ps)))[0]-moments(histogram(19,a,0,prod(ps)))[0]==1
cut=histogram(11,0,12001,27139)
assert cut!=histogram(11,10,12001,27139)
print("noncoprime inverse graph",q_only,cofactor,rows,"false pair valuation patterns exact")
print("coprime CRT model",tuple(sorted(ref.items())),"truncated",tuple(sorted(cut.items())),
      "noncoprime exact shift",1)
