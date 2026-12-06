# Exact denominator-class exclusion for all 32 genuine Pell-29 seed anchors

Extends [#795](https://github.com/Samsen879/a303656/pull/795) on the newer protected progression. The paired symmetry reduces computation to the complete 16-anchor representative set. The scope is all anchored charts in the stated slope/denominator range, not all Gaussian representations of +13.

**All 32 genuine \(m=1\) seed directions are excluded in the stated denominator class on the newer protected Pell-29 progression.** For every such seed norm \(A\), every \(k\ge0\), and every integer \(0<N<1800\cdot1820^2\), the chart
\[
K=A+\frac{N}{1820^2}(W^2-1820^2)
\]
fails the integer \(+13\) certificate equation. The original 47 negative gates and the exact \(e=73\) residue were reverified on the unchanged progression.

### Two reductions make the sieve transferable

**Pair the anchors before sieving.** At \(W_0=1820\), the factorizations of \(F=450W_0^2+5\) and \(G=F+8\) are products of two distinct split primes each. Their Gaussian prime coordinates below generate all 16 representations of each. The norms \(A=|f-g|^2\) give 32 distinct anchors. Replacing \(g\) by \(-g\) sends \(A\) to \(H+36-A\), where \(H=1800W_0^2\). If \(u=W/W_0\), the simultaneous replacement
\[
(A,N)\longmapsto(H+36-A,\ H-N)
\]
sends \(K=A+N(u^2-1)\) to \(Hu^2+36-K\). It preserves \(D=K(Hu^2+36-K)-64\) identically. Thus 16 representatives cover the full 32-anchor class.

**Translate the same local table across anchors.** For a fixed local quotient \(u\bmod q\), let \(b=u^2-1\). If \(b\) is a unit, the local allowed numerators for anchor \(A\) are a translate by \(-b^{-1}A\) of the allowed numerators for anchor zero. The replay uses one periodic bit mask for each of the **17** gates with a fixed quotient and unit \(b\). At the remaining gates it keeps the exact union over local quotient phases, with the anchor fixed throughout. The checked index periods are powers of their respective primes, so CRT gives a common index for each tuple of local witnesses. This avoids joining witnesses from different anchors or estimating counts by local densities.

The first panel retained **36,981** pairs \((A,N)\) among the 16 representatives. The original assigned-prime gates eliminated all of them. The full 32-anchor class therefore has no surviving chart in this range. This result leaves other denominators, other anchors, and unrestricted integer \(+13\) witnesses open.

### Standalone replay

Run with `python -I -S`. The final two lines are `shared translations 17` and `totals 36981 []`. No GitHub writes were made.

```python
from itertools import product
from math import gcd, isqrt
import re

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
W0, Q = 1820, 512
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

def orbit(q,t):
    mod = W0*q
    assert q%t == 0 and pell(t*M,mod)==(1,0)
    a,g = pell(R,mod),pell(M,mod)
    seen = set()
    for _ in range(t):
        assert a[1]%W0==0
        seen.add(a[1]//W0)
        a = mul(a,g,mod)
    return sorted(seen)

def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def norm(z):
    return z[0]**2+z[1]**2

def gm(a,b):
    x,y = a
    u,v = b
    return x*u-y*v,x*v+y*u

def reps(a,b):
    return {gm(gm((a[0],i*a[1]),(b[0],j*b[1])),z)
            for i,j in product((-1,1),repeat=2)
            for z in ((1,0),(0,1),(-1,0),(0,-1))}

for p,z in ((5,(2,1)),(13,(3,2)),(298116001,(17199,1520)),
            (114660001,(9360,5201))):
    assert prime(p) and p%4==1 and norm(z)==p
F,G = reps((2,1),(17199,1520)),reps((3,2),(9360,5201))
assert len(F)==len(G)==16
assert {norm(z) for z in F}=={450*W0*W0+5}
assert {norm(z) for z in G}=={450*W0*W0+13}
anchors = {norm((x-u,y-v)) for (x,y),(u,v) in product(F,G)}
assert len(anchors)==32 and anchors=={H+36-a for a in anchors}
A = sorted(a for a in anchors if 2*a<H+36)
assert len(A)==16

panel = (
    (3,3,1),(5,3,25),(7,3,49),(11,2,1),(19,2,1),(23,2,1),
    (29,2,29),(31,2,1),(37,2,1),(43,2,1),(47,2,1),
    (59,1,1),(67,1,1),(103,2,1),(107,2,1),(179,2,1),
    (223,2,1),(227,2,1),(347,2,1),(4259,1,1),
)
assigned = (
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419),
)
covered = {p for p,e,_ in panel if e>=2}
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
explicit = {(c,e) for c,e,_ in assigned}
assert len(forms)==47 and len(explicit)==27 and explicit<=forms
assert pell(R,W0)==pell(M,W0)==(1,0)
assert 40500%81==1620%81==0
assert 40500*W0**4%64==1620*W0**2%64==0
for p in (7,11):
    assert pell(R,p*p)==pell(M,p*p)==(1,0)
for c,e in forms-explicit:
    v2=(abs(e)&-abs(e)).bit_length()-1
    assert (v2<=4 and e//2**v2%4==3 or
            (e%3==0 and e%9!=0) or (e%27==0 and e%81!=0) or
            any(e%p==0 and e%(p*p)!=0 for p in (7,11)))

tail = []
for c,e,p in assigned:
    assert prime(p) and p%4==3
    u, = orbit(p*p,1)
    w = W0*u
    val=(c*(40500*w**4+1620*w*w)+e)%(p*p)
    assert val and val%p==0
    if e==73: assert val==4259*4017
    if p not in covered: tail.append((p,u))

def rows(q,t):
    sq={i*i%q for i in range(q)}
    return [(u*u-1,tuple((k*(H*u*u+36-k)-64)%q in sq
                          for k in range(q))) for u in orbit(q,t)]

def allow(q,rs,a):
    return tuple(any(g[(a+b*n)%q] for b,g in rs) for n in range(q))

def mask(q,g):
    return bytes(sum(1<<j for j in range(8) if g[Q*(8*x+j)%q])
                 for x in range(q))

base2 = rows(Q,64)
shared = []
for p,e,t in panel:
    q = p**e
    rs = rows(q,t)
    inv = pow(8*Q,-1,q)
    if len(rs)==1 and gcd(rs[0][0],q)==1:
        b,g = rs[0]
        z = mask(q,tuple(g[b*n%q] for n in range(q)))
        shared.append((q,inv,z,pow(b,-1,q),None))
    else:
        shared.append((q,inv,None,None,rs))

def candidates(a):
    descriptions = [(q,inv,z if z is not None else mask(q,allow(q,rs,a)),
                     0 if b is None else a*b%q)
                    for q,inv,z,b,rs in shared]
    for r,okay in enumerate(allow(Q,base2,a)):
        if not okay: continue
        count = (H-1-r)//Q+1
        bits = (1<<count)-1-(r==0)
        size = (count+7)//8
        for q,inv,z,shift in descriptions:
            j = (r+shift)*inv%q
            pattern = z[j:]+z[:j]
            copies,extra = divmod(size,q)
            bits &= int.from_bytes(pattern*copies+pattern[:extra],'little')
            if not bits: break
        if not bits: continue
        for hit in re.finditer(rb'[\x01-\xff]',bits.to_bytes(size,'little')):
            x,byte = hit.start(),hit.group()[0]
            while byte:
                bit = byte&-byte
                yield r+Q*(8*x+bit.bit_length()-1)
                byte ^= bit

counts = []
open_charts = []
for a in A:
    kept = list(candidates(a))
    first = len(kept)
    for p,u in tail:
        def okay(n):
            k = a+n*(u*u-1)
            v = (k*(H*u*u+36-k)-64)%(p*p)
            return v==0 or (v%p!=0 and pow(v,(p-1)//2,p)==1)
        kept = [n for n in kept if okay(n)]
    counts.append((a,first,len(kept)))
    open_charts.extend((a,n) for n in sorted(kept))
    print(counts[-1],flush=True)

translated = sum(z is not None for _,_,z,_,_ in shared)
total = sum(v for _,v,_ in counts)
assert translated == 17 and total == 36981 and not open_charts
print("shared translations",translated)
print("totals",total,open_charts)
```
