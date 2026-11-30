# No translated torus power-map Gaussian norm for the protected +10 shift

Scope: every translated monomial torus substitution, not all rational maps, isolated integer witnesses, or norm status of any unstated phase. The replay verifies the literal veto, its escape modulo that one prime, and e=73 controls, not all 47 gates.

**The protected Pell-250 \(+10\) shift cannot be obtained from a Gaussian rational-function identity on any translated torus power map.** This holds for every power degree, including even degrees, and every nonzero scalar in \(\mathbb Q(\sqrt{10})\). It does not rule out isolated integer witnesses or a different type of parametrization. No tenth protected positive is certified.

### Obstruction for all translated power maps

Let \(K=\mathbb Q(\sqrt{10})\), \(x=(Y+\sqrt{250}Z)^2\), and \(S=x+x^{-1}=4Y^2-2\). Direct substitution gives
\[
2000(t+10)=g(S),\qquad g(S)=S^2+356S+19284.
\]
Set \(P(x)=x^2g(x+x^{-1})\). I claim that for every \(\lambda\in K^\times\) and \(n\ge1\),
\[
\frac{P(\lambda U^n)}{2000(\lambda U^n)^2}
\]
is not a norm from \(K(i)(U)\) to \(K(U)\). This includes the torus power maps of subprogressions of the original Pell exponent.

Take \(T=-178+20\sqrt{31}\) and a root \(\alpha\) of \(x^2-Tx+1=0\). Over the trace field \(S_0=K(\sqrt{31})\),
\[
N_{S_0/K}(T+2)=18576=144\cdot129,\qquad
N_{S_0/K}(T-2)=20000=10000\cdot2.
\]
Neither norm, nor their product, is a square in \(K\). Thus \(F=K(\alpha)\) is quadratic over \(S_0\), with reciprocal involution \(\sigma(\alpha)=\alpha^{-1}\). It admits a real embedding.

If \(\alpha/\lambda=z^2\) in \(F\), then \(z\sigma(z)=\pm1/\lambda\), and
\[
(z+\sigma(z))^2=(T\pm2)/\lambda.
\]
Taking the norm to \(K\) contradicts one of the two nonsquare classes above. The same argument with \(-\lambda\) rules out \(-\alpha/\lambda\) being square in \(F\), so \(\alpha/\lambda\) is nonsquare even in \(F(i)\).

Write \(n=2^j m\) with \(m\) odd. The polynomial \(X^{2^j}-\alpha/\lambda\) is irreducible over \(F(i)\). For the induction, the norm of a root at each nontrivial step is \(-\alpha/\lambda\), which remains nonsquare in the base field. Hence adjoining a \(2^j\)-th root over \(F\) does not add \(i\). The remaining equation of degree \(m\) has an irreducible factor of odd degree, so one can choose a root \(\xi\) with \(\lambda\xi^n=\alpha\) and \(i\notin K(\xi)\).

The minimal polynomial of \(\xi\) over \(K\) stays irreducible over \(K(i)\) and occurs once in \(P(\lambda U^n)\). At that divisor, every Gaussian rational-function norm has even valuation. The simple factor gives the obstruction.

### Actual protected controls

The known veto at \(k=0\) is exact:
\[
t+10\equiv169568\cdot302851\pmod{302851^2},
\qquad 302851\equiv3\bmod4.
\]
This prime does **not** veto every protected index. The exact order of \(\beta^2\bmod302851\) is \(151426\), and the identity phase is reached at \(k\equiv6721\bmod6883\). There \(t+10\equiv10\bmod302851\). This is an escape from one inert prime, with no norm claim for the surviving phase. The included replay checks the original boundary \(e=73\) at both controls.

