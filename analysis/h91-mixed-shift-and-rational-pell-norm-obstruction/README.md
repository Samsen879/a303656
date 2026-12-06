# Rule out a second fixed mixed-shift parameter and rational Pell squares

**Two exact obstructions narrow the next search.** In the mixed half-index model, allowing both \(U\) and \(V\) in the Gaussian and slope directions still leaves only one constant-shift parameter. Its center error has a strictly positive quadratic coefficient. Separately, **no rational function of the Pell parameter makes \(F\) a square identically**. Combined with a trace argument, this gives an effective finite-height cutoff for each fixed rational model whose leading square root lies in \(\mathbb Q(\sqrt{10})\), including fixed shifts where the earlier irrational constant vanishes.

### Mixed directions still have only one constant shift

Put \(\delta=\sqrt{250}\), \(f(t)=200/(t^2-11)\), and \(f_i=f^{(i)}(t_0)/i!\) for a rational \(t_0>\sqrt{11}\). Consider
\[
D=\|gZ+h(U,V)+r\|^2,\qquad
t=t_0+\frac{\mathsf A(U,V)+C}{Z+\Lambda(U,V)+\nu}.
\]
Here \(g,r\in\mathbb Q^2\), \(\|g\|^2=f_0\), \(C,\nu\in\mathbb Q\), and \(h,\mathsf A,\Lambda\) are fixed rational linear forms in \(U,V\). The target center is \((Z^2+9/50)f(t)\). Compare coefficients using \(U=\delta V+O(V^{-1})\). Write \(h,A,\lambda\) for the resulting coefficients of \(V\), in \(\mathbb Q(\delta)\), with \(A\ne0\).

Matching the leading offset terms forces
\[
2g\cdot h=f_1A,\qquad \|h\|^2=f_2A^2-f_1A\lambda .
\]
Write \(g^\perp\) for the quarter-turn of \(g\), and set
\[
h=\frac{f_1A}{2f_0}g+B g^\perp,\qquad
r=\frac{f_1C}{2f_0}g+d\,g^\perp,\qquad z=B/A.
\]
For differences of two admissible constant shifts, matching the remaining growing term gives
\[
2f_0z\,d+f_1\nu=(E+f_0z^2)C,\qquad
E=f_2-\frac{f_1^2}{4f_0}.
\]
If \(z\notin\mathbb Q\), comparing in the basis \(1,z\) gives
\[
d=\tfrac12\operatorname{Tr}(z)C,\qquad
f_1\nu=(E-f_0\operatorname{Nm}(z))C.
\]
There is therefore only one shift direction. The coefficient of \(C^2\) in the limiting \(D\)-minus-center error is exactly
\[
\boxed{\frac{f_0}{4}(z-\bar z)^2>0.}
\]
Indeed, the quadratic contribution is \(\|r\|^2-f_2C^2+f_1C\nu\). The cubic and quartic parts of the center contribute at most linear and constant terms, respectively, to that limiting error. In the preceding shifted construction \(C=A\xi\), and this formula recovers \(500b^2\xi^2\).

If \(z\in\mathbb Q\), the inhomogeneous matching equation has no rational constant shifts. Its right side is the cubic coefficient divided by \(2\delta A\), a nonzero rational multiple of \(A^2/\delta\). The cubic coefficient divided by \(A^3\) is rational and nonzero by the earlier Cauchy–Schwarz bound. And \(A^2/\delta\) is irrational for every nonzero \(A\in\mathbb Q(\delta)\). The left side is rational. Thus neither case supplies a second constant counterterm. This obstruction allows both half-index directions to be mixed, but fixes their coefficients as the constant shifts vary.

### Exact squares in fixed rational Pell models

Set \(\mathcal K=\mathbb Q(\sqrt{10})\), \(T=U+\delta V\), and \(B_Z=100Z^2+18\). If \(F=D(200Z^2+36+11D)-16\) were a rational-function square \(C_*^2\), completing the square would give
\[
(11D+B_Z+\sqrt{11}C_*)(11D+B_Z-\sqrt{11}C_*)
=B_Z^2+176=\frac{f_*(T)}{100T^8},
\]
where
\[
f_*(T)=T^{16}+356T^{12}+49286T^8+356T^4+1.
\]
At \(p=5483\), \(10\) is a square and \(11\) is a nonsquare. The polynomial \(f_*\) has the simple root \(4535\bmod p\), with derivative \(3689\bmod p\). Embed \(\mathcal K\) in \(\mathbb Q_p\) and Hensel-lift the root. At this lifted root, conjugation in \(\mathbb Q_p(\sqrt{11})/\mathbb Q_p\) fixes the root and preserves order of vanishing. A rational-function norm therefore has even order there, including when its factors have poles. The right side has order one. This proves the obstruction for **every** \(D\in\mathcal K(T)\).

The same obstruction holds after \(T=S^2\). The root \(4535\) is \(4358^2\bmod5483\), and the derivative of \(f_*(S^2)\) at \(4358\) is \(1012\bmod5483\).

This gives an effective statement about actual square values. Let the leading coefficient of \(F(T)\) at positive infinity be a positive square in \(\mathcal K\). Write the frozen step as \(\rho^2\), where \(\rho=4443+1405\sqrt{10}\) has norm \(-1\). At half-index \(m\), take \(S=\rho^m\), so \(T=S^2\). The Laurent square-root expansion of \(F(S^2)\) has a polynomial part \(\sum_{j\ge0}c_j S^j\) over \(\mathcal K\), with error \(O(S^{-1})\). For \(j>0\),
\[
c_j S^j+\overline{c_j}(-1)^{mj}S^{-j}
\]
is a trace on a fixed rational grid. Consequently:

- If \(c_0\notin\mathbb Q\), its fixed distance from that grid excludes all sufficiently large squares.
- If \(c_0\in\mathbb Q\), a sufficiently large square must equal the square of the trace Laurent polynomial exactly. On either parity of \(m\), their difference is a nonzero rational function by the norm obstruction above. Its numerator has an effective root bound.

Both cutoffs are computable from the fixed model. In particular this applies to **every fixed shift** of the preceding rational-center construction, including a shift with zero irrational marker. It does not give a uniform cutoff as the coefficients vary with height.

### Exact control

I reproduced the simple root from the native \(5483\) negative control and checked that its original odd valuation and \(e73\) persist. I also reran the separate verifier for all nine positive identities and 47 negative blocks. The last two assertions below check an actual integer-coordinate \(+25\) identity off the protected orbit. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

```python
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

assert sha256(Path("verify.py").read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path("verify.py")
R,M,K0,A,pell = (s[k] for k in ("R","M","K0","A","powring"))
p = 5483
assert all(p%d for d in range(2,isqrt(p)+1))
assert (267**2-10)%p == 0 and pow(11,(p-1)//2,p) == p-1
assert 4443**2-10*1405**2 == -1
assert (4443**2+10*1405**2,2*4443*1405) == (39480499,5*2496966)

m = R+M*(K0+274*A)
u,v = pell(m,p)
T = (u+5*267*v)%p
S = pow(4443+1405*267,m,p)
assert (T,S) == (4535,4358) and S*S%p == T
f = lambda x: x**16+356*x**12+49286*x**8+356*x**4+1
df = lambda x: 16*x**15+4272*x**11+394288*x**7+1424*x**3
assert f(T)%p == 0 and df(T)%p == 3689 and 2*S*df(T)%p == 1012

z = pell(2*m,p*p)[1]
assert (100*z**4+36*z*z+5)%(p*p) == p*2678
q = 4259**2
z = pell(2*m,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

z = 115092
assert 362*(200*z*z+36+11*362)-16 == 30968090**2
assert 249554927749**2+159539423112**2 == 500*z**4+180*z*z+25
```

A bounded-error growing family would need a height-dependent direction or a different coordinate model. Individual protected integer solutions remain possible outside these obstructions. No tenth witness was established.
