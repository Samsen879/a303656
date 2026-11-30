# Exact height-and-quotient pinning for the two smallest marked deep cofactors

Follows the cofactor/direction restrictions in [#796](https://github.com/Samsen879/a303656/pull/796) and [#798](https://github.com/Samsen879/a303656/pull/798). Per signed direction only, not a bound on the feasibility of scanning the native directions. The finite examples are different small labels and are not ordinary-height hits for the native constants.

I did not eliminate or realize either native cofactor \(r=2\) or \(12\) at ordinary height. I obtained an **exact height-and-quotient gate** for both. For each surviving signed direction \(s\), the two-coordinate height condition pins \(k\) to at most **four candidates using only \(\lceil23\nu/50\rceil+4\) low \(5\)-adic digits**. A single quotient remainder then decides integrality, the unit condition, and all six physical reads for each pinned pair. This removes any need to search over \(k\) or \(q\) after fixing \(s\).

### Exact gate

Keep the original \(H,h_1,h_2,G,\delta,T\), with \(g=5^\nu\), \(b=\sqrt\delta\), \(\lambda=T/b\), and \(p=rg\). Take \(p>0\) by the simultaneous sign reflection. For these two cofactors the previous height argument gives \(7\lambda/20<|s|<51\lambda/100\) and \(k<-b/(6\lambda)\).

For a fixed even \(s\), put
\[
A=1+s^2,\quad C_s=(T-A)/2,\quad
B_s=T-A-2ps,\quad J_s=B_s^2-4A(\delta+p^2),\quad
E_+=\left\lfloor\frac{2H-h_1}{G}\right\rfloor.
\]
The exact quotient \(q=D(k,s)/p\) gives \(Y=(p+q)/2-ks\) and \(X=C_s-sY\). Two successive square intervals encode the entire height condition:
\[
\begin{aligned}
A(\delta+1)-C_s^2
&\le (AY-sC_s)^2 \le AE_+-C_s^2,\\
(2Ak+B_s)^2&=J_s+8ApY.
\end{aligned}
\]
The first line follows from \(A(X^2+Y^2)=(AY-sC_s)^2+C_s^2\). The second follows by substituting \(pq=D(k,s)\) and completing the square in \(k\).

First take the integer \(Y\)-intervals specified by the first line. For each \([Y_-,Y_+]\), take the integer \(k\)-intervals specified by
\[
J_s+8ApY_-\le(2Ak+B_s)^2\le J_s+8ApY_+.
\]
Intersect with the sign bound and the lifted residues for \(k\). Once the quotient gate below ensures integral \(Y\), this interval test is necessary and sufficient for **both coordinates** to satisfy the original height window. The lower endpoint \(\delta+1\) implements the strict inequality \(H<n\).

### Why partial precision pins \(k\)

The upper height bound alone puts real \(Y\) in one interval of width at most \(2\sqrt{E_+/A}\). Its inverse under the second square relation has at most two real \(k\)-intervals. Each has width at most
\[
\sqrt{\frac{2p}{A}\,2\sqrt{\frac{E_+}{A}}}
<\frac{5b}{\lambda^{3/2}}.
\]
Here \(p\le12g<12b/69,\ \sqrt{E_+}<1.42b\), and \(|s|>7\lambda/20\). The inequality also holds when the square interval reaches the turning point.

Using the native bounds \(b<69.5g\) and \(\lambda>g^{9/25}\), the width is below \(350g^{23/50}\). Thus with \(j=\lceil23\nu/50\rceil+4\), each upper-height component contains at most one integer from a prescribed class modulo \(5^j\). For fixed \(s\), the original polynomial \(D(k,s)\) has at most two roots modulo \(5\), each with unit \(D_k\), so there are at most two lifted classes. The exact lower height constraint can only remove candidates. This is a precision reduction per direction. It does not reduce the number of directions to a feasible search at the native parameter.

### One actual quotient remainder

Let \(L=64\cdot27\cdot103\cdot127\cdot131\cdot151\) and \(M=10L\). Compute the least residue
\[
R=D(k,s)\bmod pM.
\]
If \(p\nmid R\), the actual quotient is not integral. Otherwise \(\bar q=R/p\) is the actual \(q\bmod M\). Check \(\bar q\equiv p\bmod2\) and \(5\nmid\bar q\), then reconstruct \(V,Y,X\) modulo \(L\) by using \(\bar q\) and \(T\bmod2L\). The remaining test is
\[
(X+k)^2+V^2\equiv(16,2,0,73,0,0)
\pmod{(64,27,103,127,131,151)}.
\]
The \(pM\) modulus preserves quotient precision through division, including the additional factor of \(3\) when \(r=12\). For a pair passing this gate and the exact intervals, the true quotient \(D/p\) and all three integer norm pairs follow from the original identities.

### Standalone replay

The replay checks the native simple-root assertion and the width constant. The finite height controls use actual powers of \(3,5\) at smaller labels. They exercise both directions of failure: a height survivor whose quotient is nonintegral and an admissible quotient outside the height window. Neither control is a hit for the original labels.

```python
from fractions import Fraction as Q
from math import isqrt, prod

def square_intervals(lo, hi):
    if hi < max(0, lo):
        return []
    l = isqrt(max(0, lo))
    l += l*l < lo
    h = isqrt(hi)
    if l > h:
        return []
    return [(-h, h)] if not l else [(-h, -l), (l, h)]

def preimage(intervals, a, c):  # a*x+c in an integer interval
    for l, h in intervals:
        l, h = -((c-l)//a), (h-c)//a
        if l <= h:
            yield l, h

def clips(d, t, E, p, s):
    A = 1+s*s
    assert (t-A)%2 == 0
    C = (t-A)//2
    Y = preimage(square_intervals(A*(d+1)-C*C, A*E-C*C), A, -s*C)
    B = t-A-2*p*s
    J = B*B-4*A*(d+p*p)
    for l, h in Y:
        yield from preimage(square_intervals(J+8*A*p*l, J+8*A*p*h), 2*A, B)

def gate(d, t, p, s, k, rows):
    L = prod(m for m,_ in rows)
    A = 1+s*s
    q,r = divmod((d+k*t+k*(k-1)*A)%(10*p*L), p)
    if r or (q-p)%2 or q%5==0:
        return False
    V = (q-p)//2
    Y = p+V-k*s
    X = (t-A)//2-s*Y
    return all(((X+k)**2+V*V)%m == N for m,N in rows)

fixtures = (
    (((6,4),(5,0),(0,0)), 10, 2, -15, -14, -25, -6, 2364),
    (((4,7),(8,5),(1,4)), 60, 12, -10, -11, -30, 82, 102648),
)
for labels,p,s,good,bad,high,q0,n0 in fixtures:
    H,h1,h2 = [3**i+5**j for i,j in labels]
    d,t,E = (H-h1)//2,(h1-h2)//2,(2*H-h1)//2
    kk = {k for l,h in clips(d,t,E,p,s) for k in range(l,h+1)}
    assert good in kk and bad in kk and high not in kk
    assert not gate(d,t,p,s,bad,())
    assert gate(d,t,p,s,high,())
    assert [k for k in sorted(kk) if gate(d,t,p,s,k,())] == [good]
    k = good
    q = (d+k*t+k*(k-1)*(1+s*s))//p
    V = (q-p)//2
    Y = p+V-k*s
    X = (t-1-s*s)//2-s*Y
    n = h1+2*(X*X+Y*Y)
    assert (q,n) == (q0,n0) and H<n<=2*H
    assert n-H == 2*((X+k)**2+V*V)
    assert n-h2 == 2*((X+1)**2+(Y+s)**2)
    print(p,s,k,q,n)

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)
M = 5*G
H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
           for a,b in ((C,C),(K+U,U),(K,U+W))]
d,t = (H-h1)%M,(h1-h2)%M
assert d%G==t%G==0
d,t = d//G,t//G
assert (d,t)==(0,4)
for s in range(5):
    A = 1+s*s
    roots = [k for k in range(5) if (d+k*t+k*(k-1)*A)%5==0]
    assert len(roots)<=2 and all((t+(2*k-1)*A)%5 for k in roots)
assert Q(24,69)*2*Q(142,100)/Q(7,20)**3 < 25
assert 5**4 > 350
print("PASS")
```

Verified output:
```text
10 2 -15 -6 2364
60 12 -10 82 102648
PASS
```

The remaining native question is now whether any direction in the signed strip has a pinned \(k\) that passes the single full quotient remainder and the exact height clip. The reduction leaves this question open for both cofactors.
