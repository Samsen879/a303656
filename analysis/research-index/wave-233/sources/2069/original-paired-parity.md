# Original paired branch word: exact odd-parity correction

**All exclusions in degrees \(0\)–\(15\) survive for the original paired Kummer target.** The exact odd-degree branch word does need a correction, but every veto used in the exclusion survives that correction. The degree-16 classification and its positive witness also survive, since the two words agree in even degree.

### The correction and why the vetoes survive

Write \(z=\beta-t\), \(q(z)=S(t+z)/S(t)\), and \(\theta=4k/z\). The quotient of the inherited word by the original word is
\[
\frac{kz^{r+1}q(z)}{(-1)^r\theta^{r-1}q(z)}
=(-1)^r4^{1-r}k^{2-r}z^{2r}.
\]
Its square class is trivial for even \(r\) and \([-k]\) for odd \(r\). For the literal constants, \(-k\equiv5\bmod8\). Thus an implementation checking **exact odd-degree squareness** must multiply the inherited word by \(-k\), or directly test \(-q(z)\). The latter follows because \(\theta^{r-1}\) is square in odd degree. [Inherited classifier, #2069](https://github.com/Samsen879/a303656/pull/2069/files)

The proof transfers gate by gate:

- **Primitive normalization and the \(G\)-screen.** Put \(Q=2^n S/S(t)\), integral and primitive. On the unramified degree-19 branch, \(Q(\beta)\) and \(z\) are units, so either word forces \(n\) even. After removing \(2^n\), the original odd word is \(-Q\). The inherited odd word reduces to the same polynomial modulo 4, since \(k\equiv-1\bmod4\) and \(z^{r+1}\) is square. This holds on both \(G\)-components, including when \(Q\) is a nonunit on the degree-8 component.
- **Near rational branch.** The \(J\)-root \(\alpha\equiv12\bmod32\) has \(v_2(\alpha)=2\) and angular unit \(3\bmod4\). The original odd word requires \(Q(t+\alpha)\) to be a negative square. The inherited word requires the same valuation parity and the same angular unit modulo 4. Thus \(Q(t)=1\) still fails. If \(n\ge2\) is even and \(Q'(t)\equiv3\bmod4\), then \(Q(t+\alpha)/4\equiv2^{n-2}+1\bmod4\). This forces odd valuation at \(n=2\), and the wrong unit modulo 4 at \(n\ge4\).
- **Near-cluster norm.** For the monic near factor \(E(z)\) of degree \(m\), write \(Q(t+z)=E(z)V(z)\) and \(U(z)=G(t+z)J(z)/(z-\alpha)\). The ordinate gives a square norm \((-1)^m E(0)E(\alpha)N_E(U)\). Since \(V(0)V(\alpha)\equiv1\bmod4\), either branch word gives the same necessary congruence \(N_E(U)\equiv(-1)^{m+r}\bmod4\).
- **Other gates.** The simple, double, odd-zero and Eisenstein cluster vetoes only inspect the \(H_-\) ordinate. The exact far rational veto in degree zero is in even degree.

I reran the independent census with the original odd multiplier \(-1\). In degrees \(0,\ldots,16\), the candidate counts before the remaining gates were `0,1,1,3,3,7,8,16,18,34,38,72,81,150,177,345,501`. All degrees below 16 again had zero survivors. The sole degree-16 survivor was the established mod-4 row. Thus the correction is to the **exact odd word**, rather than to the census or its conclusion.

### Literal controls for the distinction

The discrepancy is real even for supports with a square ordinate. At the near rational \(J\)-branch, \(S=X-t-60\) passes the inherited word and fails the original word. For \(S=X-t-112\) the results reverse. Both ordinates at the support root have valuation 6 and angular unit \(1\bmod8\). These controls concern the named branch.

```python
t = 5**10
J = [
    1262378016842056331057095518900,
    11537212789122740103355209,
    96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904,
]

def ev(f, x):
    value = 0
    for c in reversed(f):
        value = value*x+c
    return value

def G(x):
    return x**27-x**20+3**540-3**113+7986363

def unit(n):
    v = (abs(n)&-abs(n)).bit_length()-1
    return v,(n >> v)%8

F0 = G(t)*J[0]
k = -F0//4
assert k%8 == 3 and F0%11 == 4
assert J[1]%2 == 1
assert J[0]%2 == 0
alpha = 0  # the near branch is the even root
for j in range(2,8):
    roots = [a for a in (alpha, alpha+2**(j-1))
             if ev(J,a)%2**j == 0]
    assert len(roots) == 1
    alpha = roots[0]
assert alpha == 108

for s, expected in [(60,(2,5)), (112,(-2,1))]:
    assert unit(-s*G(t+s)*ev(J,s)) == (6,1)
    v,a = unit(alpha-s)
    w,b = unit(s)
    original = v-w, a*pow(b,-1,8)%8
    assert original == expected
    inherited = original[0], original[1]*(-k)%8
    assert (original[1]==1, inherited[1]==1) == (s==112,s==60)
```

