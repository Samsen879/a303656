# Joint 47/223 Pell-29 slope disks and an all-index obstruction at 59

Follows [#789](https://github.com/Samsen879/a303656/pull/789). The density is for a fixed slope satisfying both indicated disks and uses coprime finite-depth index periods. For the two slopes in the named numerator/denominator class, the prime 59 makes an integer certificate impossible at all indices. This does not rule out other slope disks or produce a new protected positive.

**The joint \(47/223\) test leaves exactly two slopes in the specified denominator class, and \(59\) excludes both at every index.** Each slope nevertheless has a concrete index on the newer protected Pell-29 progression that passes both \(47\) and \(223\). This gives a strict countercontrol to treating the two-prime test as an integer \(+13\) certificate.

Keep \(W_0=1820,\ K_0=429399056\), and set
\[
 B=W_0^2=3312400,\qquad K_a(W)=K_0+a(W^2-B),\qquad
 D=1800K_a(W)W^2-K_a(W)^2+36K_a(W)-64.
\]
All indices below refer to the unchanged newer progression \(m=R+Mk\). Its \(W\) is divisible by \(W_0\), so \(K_a(W)\) is an integer whenever \(a=N/B\). The original 47 negative gates still apply at every index, including \(e=73\).

### Joint survival and the exact obstruction

At \(47\), impose the previously derived deepest disk \(a\equiv90305\pmod{47^3}\). At \(223\), the two slope roots modulo \(223\) are \(50,182\), and their respective lifts to depth two are
\[
a\equiv11869,\ 31848\pmod{223^2}.
\]
For a **fixed** slope in either joint disk, the natural density of indices passing both square tests is
\[
\frac1{96}\cdot\frac{223}{448}=\frac{223}{43008}.
\]

Here the product follows from exact index periods. At \(223\), the imaginary coefficient of the norm-one progression step has valuation two, and \(Y(k)\) is a unit. Pell addition gives \(v_{223}(W(k+h)-W(k))=2+v_{223}(h)\). The derivative of \(D\) with respect to \(W\) is a unit on both slope disks, with residues \(151,149\). Thus \(D/223^2\) permutes index classes at every finite \(223\)-power depth. At \(47\), the corresponding statement holds for \(D/47^3\), using \(v_{47}(Y(k))=1\) and a step whose imaginary coefficient has valuation two. Accordingly the \(223\) test requires an even valuation of the normalized value and a square unit, while the \(47\) test requires an odd valuation and a square unit. At finite depths the tests depend on \(k\) modulo coprime prime powers. CRT gives the exact product of the finite proportions. The unresolved root classes have total proportion at most \(47^{-j}+223^{-j}\) at depth \(j\), proving the natural-density formula.

Now impose \(a=N/B\) and \(0<N<1800B\). The two joint disks give one numerator each in this range by CRT modulo \(47^3\,223^2=5163013967\). Both slopes are non-split.

| Numerator \(N\) | Actual index \(k\) | \(D/47^4\bmod47\) | \(D/223^2\bmod223\) | \(D\bmod59\) for every index |
|---:|---:|---:|---:|---:|
| 3728355639 | 79612 | 6 | 30 | 37 |
| 915167631 | 50844 | 2 | 138 | 23 |

The middle two columns are nonzero square units at the displayed index. In the last column, both residues are nonsquares. The \(59\)-test is constant across the progression because both the starting point and the step are the identity modulo \(59\). This rules out an integer \(V\) for **every** index in both charts. Other slope disks and denominators remain outside this obstruction. No new integer \(+13\) witness was obtained.

### Standalone replay

I ran this with `python -I -S`. Its two output rows match the table.

```python
from fractions import Fraction
from math import isqrt

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
W0, K0 = 1820, 429399056
B = W0**2

def pell(n, q):
    def mul(a, b):
        y, w = a
        u, z = b
        return (y*u+29*w*z)%q, (y*z+w*u)%q
    ans, g = (1, 0), (9801, 1820)
    while n:
        if n & 1:
            ans = mul(ans, g)
        g = mul(g, g)
        n //= 2
    return ans

def delta(w, k):
    return 1800*k*w*w-k*k+36*k-64

def value(k, num, den, q):
    w = pell(R+M*k, q)[1]
    return delta(w, K0+num*pow(den, -1, q)*(w*w-B)) % q

def crt(a, d, b, e):
    return a+d*((b-a)*pow(d, -1, e)%e)

def legendre(a, p):
    return pow(a%p, (p-1)//2, p)

def derivative_w(w, a, p):
    k = K0+a*(w*w-B)
    return (3600*k*w+2*a*w*(1800*w*w+36-2*k)) % p

assert pell(R, W0) == pell(M, W0) == (1, 0)
assert delta(W0, K0) == 1541373104**2

assert pell(R, 47**3) == (8789, 54764)
assert pell(M, 47**3) == (1, 16*47**2)
assert 8789%47 == 0 and 8789%47**2 != 0
assert value(0, 90305, 1, 47**3) == 0
assert derivative_w(9, 18, 47) == 1

assert pell(R, 223**3) == (1676715, 53106)
assert pell(M, 223**3) == (1, 7558808)
assert 1676715%223 and 7558808%223**2 == 0 and 7558808%223**3
assert [a for a in range(223) if value(0, a, 1, 223) == 0] == [50, 182]
assert [derivative_w(32, a, 223) for a in (50, 182)] == [151, 149]

L = 47**3*223**2
assert L == 5163013967
assert pell(R, 59) == pell(M, 59) == (1, 0)
for r223, a223, N, k, u47, u223, u59 in (
    (50, 11869, 3728355639, 79612, 6, 30, 37),
    (182, 31848, 915167631, 50844, 2, 138, 23),
):
    assert [a for a in range(r223, 223**2, 223)
            if value(0, a, 1, 223**2) == 0] == [a223]
    assert N == crt(90305*B%47**3, 47**3, a223*B%223**2, 223**2)
    assert 0 < N < 1800*B <= N+L
    A = N*(1800*B-N)
    assert all(isqrt(d*A)**2 != d*A for d in (1, 29))
    assert value(k, N, B, 47**5) == u47*47**4 and legendre(u47, 47) == 1
    assert value(k, N, B, 223**3) == u223*223**2 and legendre(u223, 223) == 1
    assert value(0, N, B, 59) == u59 and legendre(u59, 59) == 58
    print(N, k, u47, u223, u59)

q = 4259**2
assert pell(M, q) == (1, 0)
w = pell(R, q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q == 4259*4017
assert Fraction(1, 96)*Fraction(223, 448) == Fraction(223, 43008)
```

No GitHub writes were made.
