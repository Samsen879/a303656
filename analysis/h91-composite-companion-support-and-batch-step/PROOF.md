# H91: a composite companion-order exclusion and batch physical-step filter

Use the literal H91 clock and denominator \(Q=1621C^2\) of [#3348](https://github.com/Samsen879/a303656/pull/3348). The underlying two reached original reciprocal traces have distinct companion traces that are roots of \(H=X^2-49284X+28164\), as in [#3368](https://github.com/Samsen879/a303656/pull/3368). Both companion traces lie in the prime field on a good matched prime, including the nonsplit torus because taking the reciprocal trace is Frobenius invariant.

**Exclusion.** Put \(d=921769=457\cdot2017\), and \(L_j(X)=1+\sum_{i=1}^{(j-1)/2}D_i(X)\) for odd \(j\), where \(D_i\) is the Dickson trace. On a trace \(X=w+w^{-1}\), \(L_j(X)=w^{-(j-1)/2}(w^j-1)/(w-1)\). For a good inert prime matched to two distinct original traces, assume both companion orders divide \(3d\). Companion order one would make the original traces equal. A companion of order three would have trace \(-1\), so \(p\mid H(-1)=41\cdot1889\). Both primes are \(1\bmod4\); on a true root of \(W\), the square equation \(25W=(50Z^2+9)^2+44\) forces \(-11\) to be square, thus neither is inert for \(\sqrt{11}\) at an actual hit. In all remaining cases the cubed companion units have nontrivial orders dividing \(d\), so \(L_d(D_3(X))\) vanishes at both distinct roots of \(H\) modulo \(p\). Its remainder coefficients must both vanish.

The exact GMP coefficient gcd is \(60509\cdot20278919\) in the broad cubed fold. The independent primitive calculation \(L_d/(L_{457}L_{2017})\) leaves gcd \(20278919\) even with cubing; without cubing both broad and primitive gcds are already \(20278919\). At 60509 both raw companion orders are 6051 and 11 is square. The only good inert candidate from the gcd is therefore 20278919, which has ordinary original depth one from [#3371](https://github.com/Samsen879/a303656/pull/3371). This excludes the whole order family, for every relative slope. A separate exact ideal-span calculation finds scalar generator 1 for \(L_{457}(D_{15}(X))\) and \(L_{2017}(D_{15}(49284-X))\), ruling out their asymmetric simultaneous fold as well.

**Batch physical-step filter.** Use the exact support integer \(M\) defined by the coefficient gcd of the paired-order ideal, so for a matched prime \(p\), \(e=v_p(M)\) is the smaller of the two spectral depths of the asserted exact primitive orders. Indeed exact primitive factors read \(w^j-1\) up to a unit at the assigned roots; Vandermonde evaluation is unit since the trace roots are distinct. Taking product and quotient preserves the minimum deviation depth of the original two reached units because the square map on their principal units is invertible at odd \(p\). Assume the actual step's tame order divides \(D\) and \(p\nmid 2BDQ\). Form \(z=Z_{\gamma^{2BD}}\bmod M^2\), \(g=\gcd(M,z)\), \(R=\gcd(M,z/g)\). At a matched prime the norm-one identity gives the physical step depth \(h=v_p(Z_{\gamma^{2BD}})\), since the scalar coordinate is \(1\bmod p\). Reading modulo \(M^2\) is enough for
\[
v_p(R)=\min(e,\max(h-e,0)).
\]
An intrinsic odd mark requires \(e<h\), so must survive in \(R\); a unit batch clears the whole declared support without factoring \(M\). For depth two and two reached traces the test is exact for presence of a first odd digit; higher depths still require signed parity. The example \(M=25799\cdot20278919,\ D=\operatorname{lcm}(12899,921769)\) gives \(R=1\), whereas the deliberately nonunit modified cap \(25799D\) gives \(R=25799\) and reproduces an actual held-digit control. It cannot be reported as an intrinsic mark.

For exact odd orders \(m,n\), the support divides each exact quadratic norm of a primitive reciprocal factor. Such a factor has degree \(\varphi(m)/2\) or \(\varphi(n)/2\) with roots in \([-2,2]\). Since the roots of \(H\) lie in \((0,1)\) and below 49284 respectively, the elementary product bound gives \(\log_2 M\le9\min(\varphi(m),\varphi(n))\). The batch step uses \(O(\log(BD))\) rank-two modular multiplications at modulus \(M^2\). This excludes only the declared companion families, not arbitrary marked primes or the original integer norm.

Replay with GNU GMP and the pinned `h91_first_joint_odd_veto.py` from [#3208](https://github.com/Samsen879/a303656/pull/3208):
```sh
sha256sum -c SHA256SUMS.txt
g++ -O2 -std=c++17 support.cpp -lgmpxx -lgmp -o /tmp/h91-batch-support
set -o pipefail
(/tmp/h91-batch-support && python3 -I -B verify.py "$PINNED_NATIVE_SOURCE") | cmp EXPECTED.txt -
```
