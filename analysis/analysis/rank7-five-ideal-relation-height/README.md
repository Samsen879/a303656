# Bound the full signed five-ideal relation lattice for rank 7

An exact norm-ideal argument and iterated weighted divisor thresholds force any principal relation with anchor exponent ±1 above 2^725 in smooth product. A disjoint weighted ball gives an unconditional subgroup size lower bound of 5,117,348,549, without claiming this for the odd component. Literal C and T remain UNKNOWN; finite reduction and controls replayed.

**The literal rank-7 \(C\) and the genus-16 class \(T\) both remain UNKNOWN.** I obtained a bound for the full signed exponent lattice of the five split ideals. Every principal relation with anchor exponent \(+1\) or \(-1\) must satisfy
\[
\prod_{p\in\{3,5,13,79,179\}}p^{|e_p|}\ \ge L_* > 2^{725},
\]
where the checker below gives the exact \(L_*\). The five ideals alone generate a subgroup of order at least **5,117,348,549** in the original order. The first bound covers all sign choices and arbitrary exponents through a norm inequality. The second is a full class-group bound, with no assertion about its odd part.

### Proof

Work in \(\mathcal O=\mathbb Z[\sqrt{-C}]\). Let \(N=C-2370^2\) and use the established anchor \(g=[(N,r+\sqrt{-C})]\), where \(r=2370\cdot 2^{(N-1)/4}\bmod N\). For each of the five primes choose the ideal \(h_p\) from the first root of \(-C\bmod p\). These ideals are prime to the order discriminant. A negative exponent can be represented by the conjugate ideal to the corresponding positive power.

Write \(S=\prod p^{|e_p|}\). If \(g\prod h_p^{e_p}=1\), the integral product ideal has norm \(NS\) and has a generator \(x+y\sqrt{-C}\) with \(x^2+Cy^2=NS\). For any divisor \(d\mid S\) formed by selecting part of the exponent at each prime, the generator satisfies \(x\equiv s y\bmod Nd\), where \(s\) is the CRT combination of the anchor root and the selected oriented roots. Substituting \(x=Nd\,u+sy\) gives
\[
S=d\left(Nd\,u^2+2suy+\frac{s^2+C}{Nd}y^2\right).
\]
The least positive value of the binary form in parentheses is its first coefficient after Gauss reduction. Indeed, a reduced form with coefficients \((a,b,c)\) satisfies \(2|b|\le a\le c\), so its value is at least \(a(u^2-|uy|+y^2)\). Thus each selected divisor gives a certified lower bound for \(S\). Inversion handles anchor exponent \(-1\).

The selection rule covers every exponent vector at once. Given a current lower bound \(S\ge L\), let \(A=\lfloor60\lfloor\log_2 L\rfloor/137\rfloor\). Sort the five full prime powers as \(z_1\ge\cdots\ge z_5\), including \(1\) for absent primes. Some \(z_j^j\ge 2^A\). Otherwise \(S^{60}<2^{137A}\le L^{60}\), since \(\sum_{j=1}^5 60/j=137\). For that \(j\), select the top \(j\) primes and at each use the smallest power \(d_p\) with \(d_p^j\ge 2^A\). The checker takes the minimum over all \(242=\sum_j\binom5j2^j\) subset and orientation choices. Iteration gives bit lengths **416 → 591 → 668 → 704 → 720 → 726** before the rule stops improving the bound.

For the unanchored relation lattice, a nonzero relation with norm \(S\) requires \(S\ge C\). A principal generator with \(y=0\) would have \(S\mid x\) and \(x^2=S>1\), which is impossible. Otherwise \(x^2+Cy^2\ge C\). Now take all signed vectors of weighted length at most \(\lfloor\log_2((C-1)^{32})\rfloor\), using weights \(\operatorname{bitlength}(p^{64})\). Each vector has norm product at most \(\sqrt{C-1}\), so the difference of any two has norm product at most \(C-1\). Their classes are therefore distinct. The checker counts this set by dynamic programming.

**Controls.** At \(C=425\), \(58^2+425=421\cdot9\) gives a genuine principal relation with root \(4\bmod9\), and \(425=13^2+16^2\). Reversing only the root modulo \(9\) fails. At \(C=129\), \(4^2+129=29\cdot5\) gives another genuine oriented principal relation, yet \(v_3(129)=1\). This refutes the converse that finding such a relation certifies a two-square norm. For the literal \(C\), the missing step is a relation outside the proven lower bound that yields an actual factor or coordinates, or an independent certificate for either.

### Standalone Python replay

Run `python3 -I -B check.py` in this directory.
