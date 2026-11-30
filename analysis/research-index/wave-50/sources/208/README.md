# Real Gaussian representation counts have a growing finite congruence profile

Use all native labels s=A^c+B^d≤2X with multiplicities, for (A,B)=(3,5) or (7,13). Set C=log X, M=C²/(log A log B), G_X(n)=Σ_s r(n−s), using the signed ordered two-square count including r(0)=1. In the actual integer window X<n≤2X put V_X=G_X/M. For each q let P_q be the true whole-modulus law of the native eventual cycles, and define
```
nu_q(a) = #{u,v mod q : u²+v²=a mod q}/q,
H_q = P_q * nu_q,
||H_q||² = (1/q) Σ_a H_q(a)².
```
Convolution uses P_q as a probability vector, so H_q has average 1.

**Theorem.** For fixed q, the real squared error between V_X and pi H_q(n) tends to L−pi²||H_q||², where L is the actual second moment from [#197](https://github.com/Samsen879/a303656/pull/197). Furthermore, put T=floor(sqrt(log log X)) and Q(X)=lcm(1,…,max(1,T)). Then the real mean squared error between V_X and pi H_{Q(X)}(n) tends to zero. These statements do not assume that the analogous indicator error vanishes.

## Actual one-point means, even for slowly growing modulus

The lattice count in a fixed residue pair (u,v) mod q in a radius-sqrt(Y) disk is pi Y/q²+O(sqrt(Y)/q+1), by translating the q×q squares around lattice points and bounding the boundary annulus. Sum over all pairs of appropriate norm and subtract two disks. Negative residual bounds are cut at zero and the origin is counted according to the exact half-open window convention. This gives the conditional mean of V_X on an actual residue a modulo q as pi H_q(a) plus a uniform error
```
O(q²/C + q²/sqrt(X) + q³/X)
```
for q≤C^(1/8). In detail, only O(C) labels fall outside the rectangle with both powers ≤X/4; their profiles are bounded by ||nu_q||_infinity≤q and their per-class shell error is O(q sqrt(X)+q²) before normalizing. Each of the other labels has full residual length X. Frequencies in each exponent interval are within O(q/C) in total variation of the eventual cycle, since both preperiod and period are ≤q. This gives O(q²/C) after convolution with nu_q, with intervals of unequal sizes and the difference between M and the rectangle size absorbed. Multiplication by the actual class normalizer X/q+O(1) incurs a smaller error. Thus the asserted mean approximation preserves the joint native phases.

## Congruence energy accounts for the whole real second moment

For an additive character of exact denominator d, the raw quadratic Gauss sum g(a,d)=Σ_x exp(2pi i a x²/d) has squared absolute value d for odd d, zero for d≡2 mod 4, and 2d for 4|d. Indeed expand the squared sum with x−y=h: the y-sum vanishes unless d divides 2h, leaving h=0 and, when even, h=d/2. This gives corresponding factors 1,0,4 times d^−2 for the squared Fourier coefficient of nu_q. Let E_d be the squared primitive-character energy of P_d. Then q rho(q)=Σ_{d|q} E_d and Parseval gives
```
||H_q||² = Σ_{d|q} w(d) E_d/d²,
w(d) = 1 (odd), 0 (2 mod 4), 4 (4 divides d).
```
All terms are nonnegative. By the order-tail bound of #197 the full series converges. Möbius inversion is absolutely summable here: after interchange, the inner sum of |w(kd) mu(k)|/k² is uniformly bounded. The odd Euler product is 8/pi². The two terms at odd u and 2u combine to a dyadic factor 1/2 because rho(2u)=rho(u) (all labels are even), and the multiples of 4 have factor 3 on rho(d)/d. Therefore the full series equals L/pi² exactly. Along Q(X), every fixed denominator eventually occurs. Also log Q≤T log T, so Q≤C^(1/8) for sufficiently large X.

The exact squared-error identity now follows by conditioning and using the slowly growing modulus bound, the bounded congruence energies, and the real nonlocal second moment of [#197](https://github.com/Samsen879/a303656/pull/197). Class-size differences O(1) cost O(q/X) times the bounded congruence energy. The entire argument is about actual squared counts, not almost sure pointwise convergence.

## Controls and a remaining test

From q=24 to 120 the limiting increase in explained Gaussian variance is pi² times 11/288 for 3/5 and 319/57600 for 7/13. The same squared-conditional-mean difference for the normalized indicator of [#198](https://github.com/Samsen879/a303656/pull/198) is zero: its additional split-prime coordinate is uniform, so convolution ignores it despite shared label phases.

The growing profile gives a direct sufficient density-one criterion: if the limiting fraction of H_{Q(X)} values ≤epsilon vanishes as epsilon decreases to zero, then the fraction of actual V_X=0 vanishes. This follows by the displayed mean-square convergence and the bound on the event V_X=0 with H_{Q(X)}>epsilon. The needed lower-profile statement and the original pointwise conjecture are not proved here.

Run `python3 verify.py` (standard library). It directly enumerates modular norm counts and independently reconstructs the primitive energies by divisor subtraction, with exact arithmetic on both native families.
