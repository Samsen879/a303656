# All eight 5-adic phases at true height in the short direction strip

Follow-up to [#788](https://github.com/Samsen879/a303656/pull/788), separate from the two-deep factor branch in [#783](https://github.com/Samsen879/a303656/pull/783). The clipped determinant argument bounds candidates in the same chart, |s|≤T/√δ, g|p, |p|≤2√δ. It is not an ordinary-height hit, a global exclusion, or practical enumeration. Two independently implemented modular replays agreed on the eight phases and the two cubic determinant units.

The proposed all-phase extension checks out. The \(O(g^{17/48})\) bound holds on the native strip \(|s|\le\lambda\). A shorter real interval in the same determinant argument improves it to **\(O(g^{1/3})\) across all eight phases**, with **\(O(g^{33/100})\)** for the two cubic phases together. Here \(g=5^\nu\), \(b=\sqrt\delta\), and \(\lambda=T/b\). These are counts of candidate integer pairs \((s,k)\) at true height. They give no new integer hit.

### Phase and precision audit

Use the original chart
\[
D(k,s)=\delta+kT+k(k-1)(1+s^2)=pq,\quad
V=(q-p)/2,\quad Y=p+V-ks,\quad
X=(T-1-s^2)/2-sY.
\]
The count holds for \(g\mid p,\ 0<|p|\le2b\), so it includes the one-deep case \(v_5(p)=\nu,\ 5\nmid q\). It holds before all six physical reads are imposed, so taking their joint intersection preserves the count.

The native calculation gives \(T\equiv4\bmod5\) and \(\delta\equiv3\cdot625\bmod3125\). If \(k\equiv0\bmod5\), the factor multiplying \(k\) in \(D-\delta\) is a unit. Thus \(v_5(k)=4\) at any actual solution with \(5^\nu\mid D\). For \(z=k/625\), the normalized equation is
\[
D/625=\delta/625+(T-A)z+625Az^2,\qquad A=1+s^2.
\]
Its unique root modulo \(5\) is \(-3/(3-s^2)\), and the available congruence precision is **\(\nu-4\)**. In the other phases use \(z=k\), with precision \(\nu\).

The coefficients below are those of the integral Hensel root about the listed \(s\bmod5\). They are constant modulo \(5\) throughout that phase.

| \(s\bmod5\) | \(k\bmod5\) | Root mod \(5\) in \(z\) | Quadratic | Cubic |
|---:|---:|---:|---:|---:|
| 0 | 0 | 4 | 3 | 0 |
| 0 | 2 | 2 | 4 | 0 |
| 1 | 0 | 1 | 4 | 2 |
| 1 | 4 | 4 | 4 | 0 |
| 2 | 0 | 3 | 0 | 2 |
| 3 | 0 | 3 | 0 | 3 |
| 4 | 0 | 1 | 4 | 3 |
| 4 | 4 | 4 | 4 | 0 |

The native size bounds used below are \(b<77g\) and \(g^{9/25}<\lambda<g^{37/100}\). The short powers in the replay certify these from \(0.99\,5^C/G<\delta<1.01\,5^C/G\) and \(3^K/G<T<3^C/G\). In particular \(\lambda>10^4\), \(2\lambda<g^{3/8}\), and \(\lambda<b/10\). True height \(H<n\le2H\) gives \(|X|,|Y|,|V|<2b\). In \(|s|\le\lambda\), the equality \(T=2X+2sY+1+s^2\) forces \(|s|>\lambda/5\). The actual quotient relation \(ks=p+V-Y\) then gives \(|k|<30b/\lambda\). The resulting \(k\)-interval is narrower than \(g\), so for a given \(s\) in a given phase there is at most one \(k\), including after normalization.

### Determinant comparison

In the **six quadratic phases**, take \(j_2=\lceil\nu/3\rceil+3\). Three distinct points in one class \(s\bmod5^{j_2}\) give a determinant on \((1,s,z)\) whose exact valuation is the sum of the three difference valuations. The unit quadratic coefficient gives this via the second divided difference. Replacing the root by actual \(z\) affects the determinant only at precision at least \(\nu-4+j_2\). That exceeds the bound \(3\log_5(2\lambda)<9\nu/8\) on the sum. The determinant would thus be nonzero and divisible by \(5^{3j_2}\), although its real absolute value is \(<240b<5^{3j_2}\). This gives \(O(g^{1/3})\) pairs.

In the **two cubic phases**, write \(j\) for the parent depth and \(L=\lfloor(\nu-4+3j)/6\rfloor\). Four distinct child classes modulo \(5^L\) inside one \(s\bmod5^j\) class give a determinant on \((1,s,s^2,z)\). Its valuation is the sum of the six difference valuations because the third divided difference is a unit. The correction from using actual \(z\) has valuation at least \(\nu-4+3j\). Each three-point cofactor supplies the extra \(3j\). Hence the determinant is nonzero with valuation in \([6j,6(L-1)]\).

- **Original bound verified.** On the entire strip, expansion along the \(z\) column gives \(|J|<960b\lambda^2/625\), which is stronger than the proposed constant \(2880\). For \(j=\lceil7\nu/24\rceil+5\) this is \(<5^{6j}\). At most three child classes per parent can occur. Each child has \(O(1+\lambda/5^L)\) possible \(s\)'s in the strip. The exponent is \(7/24+3/8-5/16=17/48\).
- **Stronger bound by clipping first.** Take \(j=\lceil19\nu/75\rceil+5\), with \(L\) as above, and partition the signed strip into half-open real intervals of width \(5^L\). Four different \(s\)'s in such an interval are automatically different modulo \(5^L\). The real determinant bound becomes
  \[
  |J|<\frac{120b}{625\lambda}\,5^{3L}
       <15g^{16/25}5^{(\nu-4+3j)/2}<5^{6j}.
  \]
  The last inequality follows from \(9j/2\ge57\nu/50+45/2\). Thus each interval and parent residue contains at most three pairs. The count is
  \[
  O\bigl((1+\lambda/5^L)5^j\bigr)
     =O\bigl(g^{19/75+37/100-22/75}\bigr)=O(g^{33/100}).
  \]

### Standalone replay

This computes the phase coefficients from the original powers and checks both cubic controls. Quadratic extrapolation of the first three roots passes precision \(5^6\) but fails at \(5^7\) in the normalized equation. These are modular controls, with no claim of integer height or exact quotient equality.

```python
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2), C//2-16

def dif(m):
    M = G*m
    h,a,b = [(pow(3,i,M)+pow(5,j,M))%M for i,j in
             ((C,C),(K+U,U),(K,U+W))]
    d,t = (h-a)%M,(a-b)%M
    assert d%G == t%G == 0
    return d//G,t//G

assert dif(5) == (0,4)
assert dif(5**5)[0] == 3*625

def F(z,s,m,normalized):
    d,t = dif(625*m if normalized else m)
    if normalized:
        assert d%625 == 0
        d //= 625
    A = 1+s*s
    return (d+(t-A)*z+(625 if normalized else 1)*A*z*z)%m

def coeff(s,z,normalized):
    _,t = dif(5)
    c = 625 if normalized else 1
    A = [1+s*s,2*s,1]
    inv = pow(t+A[0]*(2*c*z-1),-1,5)
    f = [z,0,0,0]
    for i in range(1,4):
        r = [c*sum(f[j]*f[e-j] for j in range(e+1))-f[e]
             for e in range(i+1)]
        f[i] = -inv*sum(A[e]*r[i-e] for e in range(min(2,i)+1))%5
    return f[0],f[2],f[3]

rows = []
for s in range(5):
    z = -3*pow(3-s*s,-1,5)%5
    assert [a for a in range(5) if F(a,s,5,True)==0] == [z]
    for k in range(5):
        if F(k,s,5,False)==0:
            rows.append((s,k,*coeff(s,z if k==0 else k,k==0)))
assert rows == [(0,0,4,3,0),(0,2,2,4,0),(1,0,1,4,2),(1,4,4,4,0),
                (2,0,3,0,2),(3,0,3,0,3),(4,0,1,4,3),(4,4,4,4,0)]

def root(s):
    z,m = -3*pow(3-s*s,-1,5)%5,5
    for _ in range(15):
        z, = (z+i*m for i in range(5) if F(z+i*m,s,5*m,True)==0)
        m *= 5
    return z

for s0,unit in ((2,4),(3,1)):
    s = [s0+25*i for i in range(4)]
    z = [root(x) for x in s]
    extrapolated = z[0]-3*z[1]+3*z[2]
    J = 2*25**3*(z[3]-extrapolated)
    assert J%5**12==0 and J//5**12%5==unit
    assert F(extrapolated,s[3],5**6,True)==0
    assert F(extrapolated,s[3],5**7,True)!=0
    print(s0,z,unit)

assert C>100000 and 1000*K>=999*C and 2*(U+W)<K
assert (3**999)**100 > 10*G*(5**680)**100
assert 5**(137*4000-1184) > 3**(200*4000)
assert 36*101*5**32 < 10000*46**2*G < 49*99*5**32
print("PASS: eight phases, two cubic controls")
```

Verified output:
```text
2 [131495796023, 21957908723, 89071624548, 101348224748] 4
3 [131421739983, 4526247283, 141020960833, 116169052508] 1
PASS: eight phases, two cubic controls
```

The \(O(g^{1/3})\) result is uniform over all native phases **within \(|s|\le\lambda\)**. Neither count supplies an actual ordinary-height witness.
