# Wave 120 · Coupled H91 square-slope audit

**Disposition.** The corrected #1568 exclusion holds on both signs, and its certified strips contain \(O(\sqrt Z)\) integer multipliers for fixed \(h\) and compact slope range. The old independent box fails its stated numerical bound. It supplies no protected integer witness. The optional #1570 check verifies the full-window refund and its native comparison, with an explicit measurability requirement for fixed-slice gates.

## #1568 · Identity, signs, and the old box

Take \(a,b,w>0\), \(w^2=11a^2+100hb^2\), and reduced slope \(a/(hb)\) with \(L\le a/b\le U\). Write \(x=hbr=aZ+j\), \(f=2/(hb^2)\), \(R=wZ+11aj/w\), \(N=hb^2(550j^2/w^3+9/w)\). Then
\[
F+16=f^2x^2(R^2+2wN),\qquad S=f(xR+aN).
\]
Subtracting \(S^2\) and using \(wx-aR=(100hb^2/w)j\) gives exactly the pinned residual \(E\). Expansion of \(S\) gives \(w^3S\in\mathbb Z\). If \(S\ge w^{-3}\), then \(0<|E|<S/w^3\) puts \(F\) between the two adjacent squared grid points on the applicable side. This holds for negative as well as positive residuals. [Pinned #1568](https://github.com/Samsen879/a303656/commit/a282681cb5074c9c661148806dddf17e9f5cdd1d) · [Fixed-slope precursor #1563](sources/pr-1563/README.md)

For the quantitative step set \(t=a/b,\ u=j/b,\ \omega=w/b,\ n=N/(hb)\). The exact expression is \(800nu(tZ+u)/\omega-4t^2n^2-16\), \(n=550u^2/\omega^3+9/\omega\). On the given compact range, \(n\le M(1+u^2)\). For \(Z\ge1,\ \eta\le1/2\), the coupled conditions imply \(|u|\le Z\). Multiplying by \(b^3\) then gives the two stated bounds \(A Z(b^2|j|+|j|^3)\) and \(B(b^3+2bj^2+j^4/b)\). The first is at most \(2A\eta^3Z^2\). Since \(|j|\ge1\), \(b\le\eta^{3/2}\sqrt Z\). The three terms of the second bracket, before their coefficients \(1,2,1\), are bounded separately by \(\eta^{9/2}Z^{3/2},\eta^{7/2}Z^{7/6},\eta^4Z^{4/3}\). Each is at most \(\eta^3Z^2\). Thus \(w^3|E|<sZ^2\le S\) under the pinned choice of \(\eta\). The bound \(S\ge sZ^2\) follows from \(tZ+u\ge LZ/2\) once \(Z^{2/3}\ge2/L\).

For \(j<0\), \(tZ+u>0\) makes every term in \(E\) negative. For \(j>0\), the lower bound on \(n\) gives \(E\ge(1+u^2)[cZu-B(1+u^2)]\). Here \(u+1/u\le\eta Z^{1/3}+\eta^{3/2}\sqrt Z\le2\eta Z^{2/3}\). The stated cutoff \(Z\ge(1+2B\eta/c)^3\) makes \(E>0\). Together with \(Z\ge s^{-1/2}\) this proves both grid inequalities. The independent checks used \(r=41^{320}\) at \(j=181,-699\).

At an actual center \(j=0\), the conic mod 8 forces \(a\) even and reducedness implies \(hb\mid Z\), hence even \(r\), which violates the normalization. In the separate relaxed-parity case, \(wS\in\mathbb Z\), \(S/w\ge2LZ\) using \(hb\mid Z\), and \(-E=324a^2/w^2+16<46\). The center certificate then holds at \(Z>23/L\).

The independent old-box reconstruction gives \(b=999999999999999989,\ j=9\). It satisfies \(b\le\eta Z^{2/3}\), \(|j|\le\eta Z^{1/3}\), \(D\equiv2\bmod40\) and \(44\mid Z\), while \(E>2S/w^3\) and \(b^2|j|>\eta^3Z\). Its multiplier is divisible by the inert prime 3. This fixture refutes the numerical bound on the old congruence box and leaves the narrower support-restricted question separate.

## Rational conic count and coverage

Fix a rational conic point \((a_0,b_0,w_0)\) with \(b_0>0\). Use coprime line parameters \(m,n\), \(Q=m^2-11n^2,\ J=11a_0n-w_0m\). The second-intersection projective coordinates are
\[
(a_0Q+2nJ,\ b_0Q,\ w_0Q+2mJ).
\]
A common divisor divides \(b_0Q,2b_0nJ,2b_0mJ\), hence \(b_0\gcd(Q,2J)\). Modulo \(\gcd(Q,J)\), \(w_0^2Q\equiv-1100h b_0^2n^2\), and \(\gcd(Q,n)=1\). Thus the common divisor divides \(2200h b_0^3\). Independently replayed with base points of denominators 1 and 7.

The three quadratic forms have no common zero on the real unit circle: if \(Q=0\), simultaneous vanishing requires \(J=0\), which would give \(w_0^2=11a_0^2\). Compactness bounds the maximum output below by a positive constant times \(m^2+n^2\). After dividing by the bounded gcd, compact slope range bounds all three reduced coordinates by constant multiples of \(b\). Hence \(b\le B_0\) gives \(m^2+n^2=O(B_0)\), and the number of reduced slopes is \(O(B_0)\), allowing the fixed chart center separately. If there is no rational conic point there are no strips to count.

Distinct centers are separated by at least \(Z/(hb_1b_2)\), and the sum of radii divided by that separation is at most \(\eta(b_1+b_2)Z^{-2/3}\le2\eta^{5/2}Z^{-1/6}<1\). A dyadic \(b\)-block around \(B\) has \(O(B)\) slopes with total length \(O(\min(Z^{1/3},Z/B^2))\). Summing gives \(O(Z^{1/3}\log Z)\) real length. Add at most one integer per strip, using \(O(\sqrt Z)\) strips, to obtain \(O(\sqrt Z)\) integer multipliers. Around a fixed rational nonslope the same separation, minus the relevant radius, is at least \(\sqrt Z/(2hb_*\eta^{3/2})\) once \(Z^{2/3}\ge2\eta b_*\). This is a **lower bound** on the uncovered neighborhood size, with no matching upper bound claimed by this audit. None of these counts determines how many points outside the strips satisfy the integer norm condition.

## #1570 · Event-local first-moment refund

The exact pointwise relation underlying (1) is
\[
w(Y-F)^2=W(Y-F)^2-[2sgY-s(2Fg+g^2)]-s(Y-G)^2.
\]
The last term is nonnegative before subtraction. The finite-window inequality therefore holds for the actual counts and weights, and the subtracted signed term is only first order in \(Y\). Whole-modulus conditioning gives the Haar refund \(\mathbb E[s(G-F)^2]\) when \(sg\) is measurable at the finer branch modulus \(Q_a\). For a fixed-slice gate this requires explicit measurability, for example \(216\mid Q_a\) (as well as \(b\mid q_a\mid Q_a\)). In a formulation allowing a slice unseen by \(Q_a\), the claimed conditional expectation step is unjustified; one can enlarge the finer modulus and use its projection. The native example uses the entire target space, so its refund is unaffected. The endpoint first-moment bound follows from the earlier length-weighted \(69q/\log X\) error and the two closed-disk coset errors, giving \(60q/\sqrt X+16q^2/X\) after the \(V_X/\pi\) normalization. [Pinned #1570](https://github.com/Samsen879/a303656/commit/0155da9e8987db279fc98d9f25f44f226682d66a)

The independent check builds the reference Gaussian profile by separate prime-power kernels and a single joint exponent-cycle law, then projects the reference to the candidate moduli. It recovers the energy gain \(4909939/27014006250\), the four event-cost ticks \(36861865407,32162731251,36763307341,30648521541\), and the positive refund tick \(3538261849\). The energy-optimal branching worsens the common-reference event bound relative to the fixed \(1320\) choice. The omitted energy remains unbudgeted for a new ppm bound.

## Index and replay

The complete local checker verifies the exact heads and three standard-library replay receipts. The #367, #356, #693 and #765–774 scopes remain in place. The effective #1560 bounds remain strictly below **224.21 ppm overall** and **226.89 ppm per fixed class** for every real \(X\ge 2^{Q^4}\), \(Q=2^{2w^2},\ w=2^{400}\). The H91 tenth protected witness remains open. [Pinned effective #1560](https://github.com/Samsen879/a303656/commit/376fa9986285fa1a6bc3cbc0725478ebe3096f89) · [Wave 117 scope](sources/wave117-scope.json)
