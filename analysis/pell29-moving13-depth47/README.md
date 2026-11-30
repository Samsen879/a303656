# Describe the exact depth-47 obstruction for Pell-29 moving slopes

Scope: this continues [#786](https://github.com/Samsen879/a303656/pull/786) on the newer protected progression. The fixed-slope natural density is only for the 47-adic square test; it is not an integer representation rate or a bound for arbitrarily index-dependent slopes. The replay checks the slope lifts, controls and preserved boundary.

**A new pointwise barrier at \(47\) excludes an entire class of non-split moving slopes on the newer protected Pell-29 progression.** The exceptional slope lifts have an exact description at every depth. On one concrete exceptional chart, only \(1/96\) of the actual progression indices pass the \(47\)-adic square test. No new protected integer \(+13\) witness was obtained.

### The slope and index obstruction

Write \(W(k)\) for the Pell coordinate at exponent \(R+Mk\) on the newer protected progression. Keep the genuine \(m=1\) seed \(W_0=1820,\ K_0=429399056\), and put
\[
K_a(W)=K_0+a(W^2-W_0^2),\qquad
D(k,a)=1800K_a(W)W^2-K_a(W)^2+36K_a(W)-64 .
\]
A certificate requires \(D(k,a)=V^2\) over the integers. The following statements hold for \(a\in\mathbb Z_{47}\) with \(a\equiv18\pmod{47}\).

- Unless \(a\equiv1945\pmod{47^2}\), **every** newer-progression index has \(v_{47}(D)=1\). This applies even when \(a\) varies with \(k\). The concrete slope \(a=18\), with leading coefficient \(11\cdot54^2\), is excluded on the newer progression while passing the \(47\)-adic test on the older one.
- If \(a\equiv1945\pmod{47^2}\) but \(a\not\equiv90305\pmod{47^3}\), \(D/47^2\) has the same nonzero residue modulo \(47\) for every \(k\). Its square character decides the entire progression at this prime.
- For **each fixed** \(a\equiv90305\pmod{47^3}\), the \(47\)-adic square survivors have natural density exactly \(1/96\) among \(k\ge0\). The genuine non-split slope \(a=50861/50\) gives three exact controls on the newer progression. At \(k=0\) the valuation is three. At \(k=21\) it is four with nonsquare unit \(5\). At \(k=68\) it is four with square unit \(36\). The last case certifies a local square only.

Both concrete slopes give integer \(K_a\) on the protected progressions, and both pass through the true \(m=1\) certificate. The replay verifies that neither leading coefficient is a rational square or \(29\) times one.

**Why the depth is three.** Put \(p=47\), and write the progression step as \(\eta=(9801+1820\sqrt{29})^M=U+Z\sqrt{29}\). The replay gives \(v_p(Z)=2\) and \(v_p(Y(k))=1\) for every newer-progression index. For a nonzero integer difference \(h\), binomial lifting gives
\(v_p(Z(\eta^h))=2+v_p(h)\). The norm-one identity gives \(v_p(U(\eta^h)-1)=4+2v_p(h)\). In the addition formula for \(W(k+h)-W(k)\), the term \(Y(k)Z(\eta^h)\) therefore has strictly smaller valuation, giving
\[
v_p(W(k+h)-W(k))=3+v_p(h).
\]
The derivative of \(D\) with respect to \(W\), with \(a\) fixed, is \(1\bmod p\) on this slope disk. Hence \(D(k,a)/p^3\) on the deepest slope disk preserves the valuation of every index difference. It permutes the residue classes at each depth and has one \(p\)-adic root. A nonzero \(D\) is a square exactly when the valuation of \(D/p^3\) is odd and its leading unit is square. Summing the corresponding residue proportions gives \(1/[2(p+1)]=1/96\). Finite-depth counts yield natural density because the unresolved tail has proportion at most \(p^{-j}\) at depth \(j\).

The derivative in the **slope** direction is \(12\bmod p\), giving a complementary rule for varying \(a\). There is a unique slope root \(a_*(k)\) in the disk \(18\bmod p\), with
\[
v_p(a_*(k)-a_*(\ell))=3+v_p(k-\ell).
\]
For \(a\ne a_*(k)\) in that disk, the square test is exactly the test for \(12(a-a_*(k))\) in \(\mathbb Q_p\). Thus the fixed-slope density does not constrain a slope selected after observing \(k\). The exponent progression itself was never changed, so the original 47 negative gates remain applicable, including \(e=73\), which the replay checks explicitly.

```python
from math import isqrt

P = (
    (64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040,
     183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440),
    (65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340,
     773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240),
)

def pell(n, q):
    def mul(a, b):
        y, w = a
        u, z = b
        return (y*u+29*w*z)%q, (y*z+w*u)%q
    ans, base = (1, 0), (9801, 1820)
    while n:
        if n & 1:
            ans = mul(ans, base)
        base = mul(base, base)
        n //= 2
    return ans

def delta(w, k):
    return 1800*k*w*w-k*k+36*k-64

def value(i, k, a, b, q):
    r, m = P[i]
    w = pell(r+m*k, q)[1]
    return delta(w, K+a*pow(b, -1, q)*(w*w-w0*w0)) % q

p, w0, K = 47, 1820, 429399056
assert delta(w0, K) == 1541373104**2
assert 40500*w0**4+1620*w0*w0+13 == 251872962**2+617191837**2
for r, m in P:
    assert pell(r, 100)[1] % 10 == 0 and pell(m, 100) == (1, 0)
    q = 4259**2
    assert pell(m, q) == (1, 0)
    w = pell(r, q)[1]
    assert (2*(40500*w**4+1620*w*w)+73) % q == 4259*4017

r, m = P[1]
assert pell(r, p**3) == (8789, 54764)
assert pell(m, p**3) == (1, 35344)
assert 8789 % p == 0 and 8789 % (p*p)
assert 35344 == 16*p*p
assert pell(P[0][1], p*p) == (1, 0)
assert value(0, 0, 18, 1, p*p) == 1904
assert pow(1904, 23, p) == 1
assert value(1, 0, 18, 1, p*p) == 25*p
assert [a for a in range(18, p*p, p)
        if value(1, 0, a, 1, p*p) == 0] == [1945]
assert [a for a in range(1945, p**3, p*p)
        if value(1, 0, a, 1, p**3) == 0] == [90305]

a, b = 50861, 50
assert (a-90305*b) % p**3 == 0
a_mod = a*pow(b, -1, p) % p
k_mod = (K+a_mod*(81-w0*w0)) % p
assert (1800*81+36-2*k_mod)*(81-w0*w0) % p == 12
beta = ((1800-2*a_mod)*(K-a_mod*w0*w0)+36*a_mod) % p
alpha = a_mod*(1800-a_mod) % p
assert (4*alpha*9**3+2*beta*9) % p == 1
for num, den in ((18, 1), (a, b)):
    A = num*(1800*den-num)
    assert 0 < num < 1800*den
    assert all(isqrt(t*A)**2 != t*A for t in (1, 29))
assert value(1, 0, a, b, p**4) == 7*p**3
assert value(1, 21, a, b, p**5) == 5*p**4
assert value(1, 68, a, b, p**5) == 36*p**4
assert pow(5, 23, p) == p-1
print("18 -> 1945 -> 90305; deep chart: odd / even nonsquare / local square")
```

The computation only checked the two \(47\)-element lift lists and the named controls. No GitHub writes were made.
