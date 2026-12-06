# Exclude every slope in the anchored Pell-29 denominator class

Scope: one genuine seed anchor (1820, 429399056), all 5,962,319,999 numerators in its stated denominator class, and every index of the newer protected progression. Does not rule out other anchors/denominators or unrestricted +13. Follows [#786](https://github.com/Samsen879/a303656/pull/786), [#789](https://github.com/Samsen879/a303656/pull/789) and [#791](https://github.com/Samsen879/a303656/pull/791).

**The entire anchored denominator class is excluded on the newer protected Pell-29 progression.** For every \(k\ge0\) and every slope \(a=N/1820^2\) with \(0<N<1800\cdot1820^2\), the chart
\[
K=429399056+a(W^2-1820^2)
\]
fails the integer \(+13\) certificate equation. The sieve covers all **5,962,319,999** numerators in that interval, including slopes whose reduced denominator is a proper divisor of \(1820^2\). It uses the existing prime panel and the original negative-gate primes.

The first panel leaves exactly **2,367** numerators compatible with some common index for its finite square tests. The remaining assigned gates reduce that count to **3**, then to **0**. The last three cuts are:

| \(N\) | Certificate discriminant modulo \(1123^2\), at every index |
|---:|---:|
| 1449589270 | 620773 |
| 3738284830 | 734196 |
| 4431027510 | 868922 |

The replay verifies that each residue fails the square test. It also rechecks all 47 original negatives and the exact \(e=73\) residue.

### Why the sieve covers every index

Put \(u=W/1820\), which is integral throughout the progression. Then \(K=429399056+N(u^2-1)\). Computing \(W\) modulo \(1820q\) determines \(u\bmod q\), even for primes dividing \(1820\). This lets the sieve use the denominator primes directly.

For each prime power \(q\) in the first panel, the replay verifies a period \(s\mid q\) in the index and retains \(N\bmod q\) precisely when the discriminant is a square modulo \(q\) for at least one index class modulo \(s\). Periods for distinct primes are coprime, so CRT realizes those local choices at one common index. The numerator count then intersects the resulting periodic sets on the **actual finite interval** using bit masks. It does not estimate the count by multiplying densities. The assigned gates used in the second stage are constant in the index at the checked precision.

The exclusion is specific to the chart anchored at \((1820,429399056)\) and the stated denominator and slope range. Other anchors, other denominators, and an unrestricted protected \(+13\) witness remain open.

### Standalone replay

I ran this with `python -I -S`. No GitHub writes were made.

```python
import re
from math import isqrt

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
W0, K0 = 1820, 429399056
H = 1800*W0**2

def mul(a,b,q):
    y,w = a
    u,z = b
    return (y*u+29*w*z)%q, (y*z+w*u)%q

def pell(n,q):
    a,g = (1,0),(9801,1820)
    while n:
        if n&1: a = mul(a,g,q)
        g = mul(g,g,q)
        n //= 2
    return a

def quotients(q,t):
    mod = W0*q
    assert pell(M*t,mod) == (1,0)
    a,g = pell(R,mod),pell(M,mod)
    out = []
    for _ in range(t):
        assert a[1]%W0 == 0
        out.append(a[1]//W0)
        a = mul(a,g,mod)
    return out

def D(u,n):
    k = K0+n*(u*u-1)
    return (1800*(W0*u)**2+36-k)*k-64

def gate(q,t):
    assert q%t == 0
    us = set(quotients(q,t))
    sq = {i*i%q for i in range(q)}
    return tuple(any(D(u,n)%q in sq for u in us) for n in range(q))

panel = (
    (3,3,1),(5,3,25),(7,3,49),(11,2,1),(19,2,1),(23,2,1),
    (29,2,29),(31,2,1),(37,2,1),(43,2,1),(47,2,1),
    (59,1,1),(67,1,1),(103,2,1),(107,2,1),(179,2,1),
    (223,2,1),(227,2,1),(347,2,1),(4259,1,1),
)
Q = 512
even = gate(Q,64)
assert sum(even) == 88
tables = [(p**e,gate(p**e,t)) for p,e,t in panel]

patterns = [
    (q, pow(8*Q,-1,q),
     bytes(sum(1<<j for j in range(8) if allowed[Q*(8*x+j)%q])
           for x in range(q)))
    for q,allowed in tables
]
totals = [0]*(1+len(tables))
survivors = []
for r in range(Q):
    if not even[r]:
        continue
    count = (H-1-r)//Q+1
    totals[0] += count-(r==0)
    bits = (1 << count)-1-(r==0)
    size = (count+7)//8
    for i,(q,inv,base) in enumerate(patterns,1):
        shift = r*inv%q
        period = base[shift:]+base[:shift]
        copies,extra = divmod(size,q)
        bits &= int.from_bytes(period*copies+period[:extra],'little')
        totals[i] += bits.bit_count()
        if not bits: break
    data = bits.to_bytes(size,'little')
    for hit in re.finditer(rb"[\x01-\xff]",data):
        x,byte = hit.start(),hit.group()[0]
        while byte:
            bit = byte&-byte
            n = r+Q*(8*x+bit.bit_length()-1)
            if n: survivors.append(n)
            byte ^= bit
assert 0 not in survivors
assert (totals[0], totals[7], totals[-1], len(survivors)) == (
    1024773749,17316521,2367,2367)
print("interval survivors:",totals[0],totals[7],totals[-1])

assigned = (
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419),
)
calibrated = {p for p,e,_ in panel if e>=2}
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
assert len(forms) == 47
assert len({(c,e) for c,e,_ in assigned}) == 27
assert {(c,e) for c,e,_ in assigned} <= forms
assert pell(R,W0) == pell(M,W0) == (1,0)
assert 40500%81 == 1620%81 == 0
assert 40500*W0**4%64 == 1620*W0**2%64 == 0
for p in (7,11):
    assert pell(R,p*p) == pell(M,p*p) == (1,0)
for c,e in forms-{(c,e) for c,e,_ in assigned}:
    j = (abs(e)&-abs(e)).bit_length()-1
    assert (j<=4 and e//2**j%4==3
            or (e%3==0 and e%9!=0) or (e%27==0 and e%81!=0)
            or any(e%p==0 and e%(p*p)!=0 for p in (7,11)))

counts = []
for c,e,p in assigned:
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    q = p*p
    u, = quotients(q,1)
    w = W0*u
    v = (c*(40500*w**4+1620*w*w)+e)%q
    assert v and v%p==0
    if e == 73: assert v == 4259*4017
    if p in calibrated: continue

    def possible(n):
        v = D(u,n)%q
        return v == 0 or (v%p != 0 and pow(v,(p-1)//2,p)==1)

    if p == 1123:
        print("last cuts at 1123:",sorted((n,D(u,n)%q) for n in survivors))
    survivors = [n for n in survivors if possible(n)]
    counts.append(len(survivors))

assert counts == [2363,1177,631,332,160,81,38,15,6,5,3,0,0,0,0,0,0,0]
assert not survivors
print("47 original negative rows verified and no slope survives")
```
