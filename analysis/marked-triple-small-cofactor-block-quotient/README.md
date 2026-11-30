# Turn marked-cofactor direction blocks into exact line congruences

Follows [#798](https://github.com/Samsen879/a303656/pull/798) and [#804](https://github.com/Samsen879/a303656/pull/804). The bound is per block in the stated cofactor branches, not global exhaustion or a native height witness. The exceptional residue bands still need separate analysis.

I obtained an exact block sieve for \(r=2,12\) that works **before a direction \(s\) is selected**. On each block \(s\bmod 5^j\), the real height bounds force the low-digit candidates onto one affine lattice line. The actual one-deep quotient condition then becomes a quadratic congruence on that line. In six of the eight native phases, the full congruence leaves **at most two integer pairs per block**, even if the low-digit line contains many points. The same bound holds in the two remaining phases outside one explicit \(5\)-adic residue class per phase.

This gives an exact way to process a block, including all six reads and the two-coordinate height. I did not exhaust the native blocks, eliminate either cofactor, or find a new ordinary-height hit.

### From a direction block to one line

Keep the original labels and write \(g=5^\nu,\ b=\sqrt\delta,\ \lambda=T/b,\ p=rg\). The exact height reduction gives
\[
7\lambda/20<|s|<51\lambda/100,\qquad |k|<12b/\lambda.
\]
Put \(j=\lceil(\nu+1)/3\rceil+3\), \(Q=5^j\). Fix a class \(s=s_0+Qt\) and one simple root phase of \(D(k,s)\bmod5\), where
\[
D(k,s)=\delta+kT+k(k-1)(1+s^2).
\]
Let \(f(s)\) be that integral \(5\)-adic root. Write \(k_0=f(s_0)\bmod5^{\nu+1}\), and write \(a,c\) for its linear and quadratic coefficients about \(s_0\). Every candidate in the block has \(k=k_0+Qz\). Since \(3j\ge\nu+1\), the exact one-deep condition is
\[
\boxed{\quad
5^{\nu-j}\mid z-at-Qct^2,\qquad
5^{\nu-j+1}\nmid z-at-Qct^2 .
\quad}
\]
Indeed \(D(k,s)/(k-f(s))\) is a \(5\)-adic unit on this phase. Thus the test concerns the valuation of the **actual product** \(pq\). With \(p=rg\), it makes the quotient a \(5\)-adic unit. The first condition implies \(z\equiv at\bmod Q\).

For either signed strip, bound \((t,z)\) by its real rectangle. Even using both strips' outer endpoints, its widths satisfy
\[
\Delta t\le1.02\lambda/Q,\qquad
\Delta z\le24b/(\lambda Q)<Q.
\]
Any determinant of two difference vectors in the lattice \(z\equiv at\bmod Q\) is divisible by \(Q\). Inside this rectangle its absolute value is at most \(2\Delta t\Delta z<50b/Q^2<Q\), using \(b<77g\). Therefore all lattice points in the rectangle are collinear. The bound \(\Delta z<Q\) gives at most one \(z\) for each \(t\).

There is no need to scan the rectangle to recover the line. Its point count is the difference of two Euclidean floor sums, using
\[
\sum_t\left(\left\lfloor\frac{Z_1-at}{Q}\right\rfloor-
                 \left\lfloor\frac{Z_0-1-at}{Q}\right\rfloor\right).
\]
If the count is at least two, prefix counts locate the first two points. Their primitive direction \((u,v)\) is multiplied by \(Q/\gcd(Q,v-au)\) to recover the full lattice step. Hence the block is parameterized by \((t,z)=(t_0,z_0)+i(u_*,v_*)\) on a known integer interval. Substitution in the boxed test leaves one quadratic congruence with its next-digit zero class deleted.

### Where there are at most two exact checks

For a block with \(v_5(c)\le\nu/20\), the quadratic coefficient on the line is \(-Qc u_*^2\). Since \(0<u_*\le\Delta t<5^{\nu/20}\), its valuation is at most \(j+3\nu/20\). Removing the common valuation of the three coefficients from the first congruence leaves precision greater than \(\nu/6\).

A quadratic congruence with at least one unit coefficient has at most two root classes at modulus at least the square root of the remaining modulus. This follows by completing the square for a unit quadratic coefficient, or by simple-root lifting for a unit linear coefficient. Those classes have modulus greater than \(5^{\nu/12}\), while the line-parameter interval has width below \(5^{\nu/20}\). Each class therefore supplies at most one integer point. The next-digit condition can only remove points.

In the three native phases with \(k\not\equiv0\bmod5\), \(c\) is a unit. In three of the five normalized phases \(k=625z\), the quadratic coefficient of the normalized root is a unit, giving \(v_5(c)=4\). In the other two phases (\(s\equiv2,3\bmod5\)), the normalized cubic coefficients are \(2,3\). The derivative of the normalized quadratic coefficient is therefore a unit. The possible exception \(v_5(c)>\nu/20\) is confined to one class modulo \(5^{\lfloor\nu/20\rfloor-4}\) per phase. In those classes the quadratic congruence still has an exact compressed description by residue classes. The at-most-two bound need not apply there.

### Preserving all reads and true height on the line

At each remaining physical prime, evaluate \(D\) on the affine \(s(i),k(i)\) at the depth needed **before** division by the corresponding factor of \(p\). For \(r=2,12\), the dyadic input moduli are respectively \(256,512\), the ternary input moduli are \(27,81\), and the other input moduli are \(103,127,131,151\). These independent finite computations give allowed residue sets for the **same** \(i\). They enforce quotient parity and the six original reads on \((X+k)^2+V^2\). The quadratic condition handles the \(5\)-part, including exact valuation. Thus the finite reads preserve the actual quotient \(q=D/p\).

For the real test put
\[
Y_2=D+p^2-2pks,\qquad X_2=p(T-1-s^2)-sY_2.
\]
These are \(2pY,2pX\). On the line the exact height condition is
\[
4p^2\delta<X_2^2+Y_2^2\le
4p^2\left\lfloor\frac{2H-h_1}{G}\right\rfloor .
\]
It is a univariate polynomial clip of degree at most ten. Even for an exceptional block, the real set can therefore be specified by root isolation and intersected with the quadratic and physical residue classes. There is no per-direction or per-quotient search inside this description. Evaluating the native-size endpoints and coordinating all the parent blocks remain separate costs.

### Standalone finite replay

The controls use modular powers of the **original labels**. One nonhorizontal block has six low-digit lattice points and only one passes the full control congruence. A horizontal block has 101 low-digit points, of which five pass full control precision and sixteen have exactly one fewer digit. These controls check the block and valuation mechanism at finite precision. They supply no ordinary-height hit.

```python
from math import gcd, prod

def floors(n, m, a, b):
    out = 0
    while True:
        c,a = divmod(a,m)
        d,b = divmod(b,m)
        out += c*n*(n-1)//2+d*n
        y = a*n+b
        if y < m:
            return out
        n,b = divmod(y,m)
        a,m = m,a

def count(l,r,z0,z1,a,Q):
    n = r-l+1
    return floors(n,Q,-a,z1-a*l)-floors(n,Q,-a,z0-1-a*l)

def point(rank,l,r,z0,z1,a,Q):
    start = l
    assert 0 < rank <= count(l,r,z0,z1,a,Q)
    while l < r:
        h = (l+r)//2
        if count(start,h,z0,z1,a,Q) >= rank:
            r = h
        else:
            l = h+1
    z = z0+(a*l-z0)%Q
    assert z <= z1 and z1-z0 < Q
    return l,z

def step(A,B,a,Q):
    u,v = B[0]-A[0],B[1]-A[1]
    d = gcd(u,v)
    u,v = u//d,v//d
    e = Q//gcd(Q,v-a*u)
    return e*u,e*v

def newton(f,df,x,e):
    i = 1
    assert f(x)%5 == 0
    while i < e:
        i = min(2*i,e)
        m = 5**i
        x = (x-f(x)*pow(df(x),-1,m))%m
    return x

def val(x,e):
    l,h = 0,e
    while l < h:
        j = (l+h+1)//2
        if x%5**j:
            h = j-1
        else:
            l = j
    return l

def classes(A,B,C,e):
    d = min(val(A,e),val(B,e),val(C,e))
    if d == e:
        return [(0,1)]
    A,B,C = (x//5**d for x in (A,B,C))
    e -= d
    if A%5 == 0:
        if B%5 == 0:
            return []
        x = newton(lambda x:A*x*x+B*x+C,lambda x:2*A*x+B,
                   -C*pow(B,-1,5)%5,e)
        return [(x,5**e)]
    D = B*B-4*A*C
    d = val(D,e)
    if d == e:
        m = 5**((e+1)//2)
        return [(-B*pow(2*A,-1,m)%m,m)]
    if d%2:
        return []
    D //= 5**d
    m = 5**(e-d//2)
    out = []
    for r in range(1,5):
        if (r*r-D)%5 == 0:
            w = newton(lambda x:x*x-D,lambda x:2*x,r,e-d)
            out.append(((5**(d//2)*w-B)*pow(2*A,-1,m)%m,m))
    return out

P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

# Coefficients of the five normalized roots modulo 5.
tab = []
for s in range(5):
    inv = pow(3-s*s,-1,5)
    f = [-3*inv%5]
    for i in range(1,4):
        f.append(inv*(2*s*f[i-1]+(f[i-2] if i>1 else 0))%5)
    tab.append(tuple(f[2:]))
assert tab == [(3,0),(4,2),(0,2),(0,3),(4,3)]

j,e = 3,9
Q,m = 5**j,5**e
d,T = dif(m)

def D(s,k):
    return d+k*T+k*(k-1)*(1+s*s)

def coeff(s,k,m):
    A = 1+s*s
    inv = pow(T+(2*k-1)*A,-1,m)
    a = -2*s*k*(k-1)*inv%m
    c = -(k*(k-1)+2*s*(2*k-1)*a+A*a*a)*inv%m
    return a,c

assert all(coeff(s,k,5)[1]==4 for s,k in ((0,2),(1,4),(4,4)))
for s,k5,hi,zhi,expect,depth8 in (
    (51,4,5,12,[0],0), (0,2,100,0,[0,25,50,75,100],16)
):
    k0 = newton(lambda k:D(s,k),lambda k:T+(2*k-1)*(1+s*s),k5,e)
    a,c = coeff(s,k0,m)
    assert 2*hi*zhi < Q
    n = count(0,hi,0,zhi,a,Q)
    A = point(1,0,hi,0,zhi,a,Q)
    B = point(2,0,hi,0,zhi,a,Q)
    t0,z0 = A
    u,v = step(A,B,a,Q)
    f = (-Q*c*u*u,v-a*u-2*Q*c*t0*u,z0-a*t0-Q*c*t0*t0)
    high = classes(*f,e-j)
    low = classes(*f,e-j-1)

    # Exhaustive oracle only for these small finite controls.
    pts = [(t,z) for t in range(hi+1) for z in range(zhi+1)
           if (z-a*t)%Q==0]
    assert pts == [(t0+u*i,z0+v*i) for i in range(n)]
    passed, exact = [],0
    for i,(t,z) in enumerate(pts):
        x = D(s+Q*t,k0+Q*z)
        h = any(i%M==r for r,M in high)
        l = any(i%M==r for r,M in low)
        assert h == (x%5**e==0)
        assert l == (x%5**(e-1)==0)
        if h:
            passed.append(t)
        exact += l and not h
    assert passed==expect and exact==depth8
    print(s,n,(u,v),passed,exact)
```

Verified output:
```text
51 6 (1, 2) [0] 0
0 101 (1, 0) [0, 25, 50, 75, 100] 16
```
