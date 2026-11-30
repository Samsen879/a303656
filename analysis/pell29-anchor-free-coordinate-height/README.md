# Sharp separate Gaussian coordinate-height scale without a Pell seed anchor

Follow-up to [#786](https://github.com/Samsen879/a303656/pull/786) and [#795](https://github.com/Samsen879/a303656/pull/795). The lower and conditional upper scales hold for the stated Gaussian chart. The common-denominator argument gives an upper bound, not its sharpness. The +13 literal example is outside the protected progression and fails +36.

**An anchor-free coordinate method gives a sharp height barrier, but did not yield a new protected \(+13\) witness.** The method uses the two Gaussian factors directly and has no fixed seed norm \(K_0\) or slope denominator. It gives a finite list of coefficient types to test on the actual Pell orbit, with an exact coordinate recovery condition.

### Anchor-free reduction

On \(Y^2-29W^2=1\), the two coprime factors are
\[
t+13=(Y^2+61W^2)(13Y^2+73W^2),\qquad t=40500W^4+1620W^2.
\]
Indeed the factors are \(1+90W^2\) and \(13+450W^2\), whose difference after multiplying the first by five is \(8\). Thus a \(+13\) witness is equivalent to a Gaussian representation of each factor.

For either pair \((c,e)=(1,61),(13,73)\), try the exact coordinate equation
\[
z=\frac{AY+BW}{d},\qquad A,B,d\in\mathbb Z[i],\quad d\ne0,
\qquad N(z)=cY^2+eW^2.
\]
The coefficients may vary with the index. Put \(L=N(d)\). Since \(\gcd(Y,W)=1\), reducing the norm equation modulo \(W\) and \(Y\) gives integral defects \(\ell,j\) with
\[
N(A)=cL+\ell W,\qquad N(B)=eL+jY,\qquad
2\operatorname{Re}(\bar A B)=-\ell Y-jW.
\]
They cannot both vanish. If they did, the two Gaussian vectors would be orthogonal, forcing \(ceL^2\) to be a square, whereas \(ce\) is \(61\) or \(949\).

Consequently, with \(\mathcal H=\max(N(A),N(B),N(d))\), **every chart at every positive Pell index** satisfies
\[
\mathcal H\ \ge\ \min(W/c,\ Y/e).
\]
This excludes coefficients and denominators of size \(o(\sqrt W)\), even when selected separately at each index. It is a pointwise divisibility obstruction and uses no fixed-slope sieve.

### The scale is sharp, with an exact recovery test

Given any actual integer Gaussian representation \(z\) of one factor, take \(n=\lceil\sqrt W\rceil\). For the \((n+1)^2\) Gaussian denominators with real and imaginary parts in \([0,n]\), place the two residues of \(dzY^{-1}\bmod W\) into \(n^2\) boxes. A collision gives a nonzero difference \(d\) and a Gaussian residue difference \(A\), each with components bounded by \(n\). Then \(B=(dz-AY)/W\) is integral and has size \(O(\sqrt W)\), since \(|z|,Y=O(W)\). Thus \(\sqrt W\) is the optimal order for separate Gaussian denominators whenever the factor is representable. For two factors with a **common** denominator, the same proof in four residue coordinates gives the upper bound \(O(W^{2/3})\).

At the separate-denominator scale, \(L=O(W)\) and the two defects range over a fixed finite set. For each defect pair, put
\[
U=cL+\ell W,\quad T=eL+jY,\quad S=-\ell Y-jW.
\]
The remaining scalar test is \(J^2=4UT-S^2\). Given \(A,d\) with norms \(U,L\) and \(U>0\), recover \(B=A(S+iJ)/(2U)\), and check the Gaussian divisions for \(B\) and \(z=(AY+BW)/d\). This is an exact test for the integral chart. One can interchange the columns if \(U=0\). The scalar square condition by itself leaves the required norm and divisibility checks open.

The control at \(m=1\) recovers the actual coordinates \(251872962,617191837\) for \(t+13\). The same point also represents \(t+36\), so it fails the protected pattern. The protected exponent progression was never changed, so its original 47 negative gates still apply. The replay checks the exact \(e=73\) residue. No GitHub writes were made.

```python
from itertools import product
from math import isqrt

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def mul(a,b,d):
    x,y = a
    u,v = b
    return x*u+d*y*v,x*v+y*u

def norm(a):
    return sum(x*x for x in a)

def pell(n,q):
    a,g = (1,0),(9801,1820)
    while n:
        if n&1:
            a = tuple(c%q for c in mul(a,g,29))
        g = tuple(c%q for c in mul(g,g,29))
        n //= 2
    return a

def encode(Y,W,coords,s,n):
    width = (W+s-1)//s
    assert (n+1)**2 > s**(2*len(coords))
    inv = pow(Y,-1,W)
    seen = {}
    for d in product(range(n+1),repeat=2):
        rr = tuple(c*inv%W for z in coords for c in mul(d,z,-1))
        box = tuple(c//width for c in rr)
        if box not in seen:
            seen[box] = d,rr
            continue
        old,ss = seen[box]
        den = tuple(x-y for x,y in zip(d,old))
        out = []
        for i,z in enumerate(coords):
            a = tuple(rr[j]-ss[j] for j in (2*i,2*i+1))
            tail = [x-Y*y for x,y in zip(mul(den,z,-1),a)]
            assert all(x%W==0 for x in tail)
            out.append((a,tuple(x//W for x in tail)))
        assert den != (0,0) and max(map(abs,den))<=n
        return den,out
    raise AssertionError("pigeonhole failure")

Y,W = 9801,1820
f,g = (17199,1520),(17678,34323)
forms = ((1,61),(13,73))
t = 40500*W**4+1620*W**2
assert Y*Y-29*W*W == 1
assert [norm(f),norm(g)] == [c*Y*Y+e*W*W for c,e in forms]
assert mul(f,g,-1) == (251872962,617191837)
assert norm(mul(f,g,-1)) == t+13
assert t+36 == 430672944**2+508808970**2

n = 1+isqrt(W-1)
for z,(c,e) in zip((f,g),forms):
    d,[(a,b)] = encode(Y,W,(z,),n,n)
    h = max(map(norm,(a,b,d)))
    assert c*h>=W or e*h>=Y
    print("separate", d,a,b,h)

s = 1
while s**3<W:
    s += 1
d,pairs = encode(Y,W,(f,g),s,s*s)
for (a,b),(c,e),z in zip(pairs,forms,(f,g)):
    assert tuple(Y*x+W*y for x,y in zip(a,b)) == mul(d,z,-1)
    lo,A = divmod(norm(a)-c*norm(d),W)
    hi,B = divmod(norm(b)-e*norm(d),Y)
    assert A==B==0 and (lo or hi)
    S = -lo*Y-hi*W
    J = 2*(a[0]*b[1]-a[1]*b[0])
    assert S == 2*sum(x*y for x,y in zip(a,b))
    assert J*J == 4*norm(a)*norm(b)-S*S
print("shared",d,pairs)

q = 4259**2
assert pell(M,q)==(1,0)
w = pell(R,q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
```

The remaining arithmetic problem is to satisfy the scalar and Gaussian divisibility tests **for both factors at one protected index**. The height barrier does not exclude such a solution.
