# Q4, d=65: short hard-label intervals

## Scope and prerequisites

Use the original determinant-four same-q progression, its phases 73 and 181 modulo 216, L=864·65 and the original Brun weight. The fixed shared part is M=g L 77², with g=2 or 4 on the respective phase. Keep the actual original hard q-band and real upper prefix u. Let r be the auxiliary synchronous shift in a dyadic block |r| ≍ T, where X^(3/4+δ) ≤ T ≤ cX for a fixed δ>0. Write Z_T=T/X^(3/4), U=X^(1/4)T and W=T X^(-1/4). The two shifted residual moduli Q_i satisfy q_i=|Q_i| ≍ U and have native form m_i+V_i r with (m_i,V_i)=1. The original h' band is nonzero and has |h'|≪K=X^(1/5), with L fixed. In this note Z_T is a scale, not the physical start Z.

At each fixed (physical row j, r, h') and fixed retained original angular pair, choose the actual integer representative interval on each side, at most one period. Work with one Cartesian rectangle of n_+, n_- cuts. Each side cut is an interval, or a bounded union of intervals. Fix these cuts and their weights before imposing the label J=n_++n_-. They may depend on j,r,h' and the angular pair. The label set may also depend on these parameters, but it is one hard integer interval of cardinality at most the cap L_J below. Endpoints can be open or closed as originally prescribed, by taking the corresponding integer set. No averaging over its starts occurs.

A near leg has its actual cut within O(W) of its native centre ξ_i=ell_i Q_i/m_i and length O(W). A far leg is a hard shell at distance ≍R from ξ_i modulo q_i, cut in O(1) intervals of length O(R), with W≤R≲U. On either leg the original Poisson amplitude must admit a modulated bounded-variation envelope of scale D_i, where D_i=W (near) or R (far). More precisely it is a sum of modulations of weights with support length O(D_i), each having supremum plus total variation O(D_i^(-1)), and with the sum of the absolute exterior coefficients O(X^ε). The native complete M-class interval satisfies this. Near the centre, extract the fixed carrier, then the original x-frequencies span O(1/W). In a far shell the original Abel formula in x has its two endpoint terms and differences of the slow reciprocal weight; the sum of absolute endpoint and difference coefficients is O(1). The factor 1/[q_i(1-e((ξ_i-n)/Q_i))] has supremum plus total variation O(R^(-1)) in the shell. A further sparse x-sieve on a far leg needs a separate proof of this envelope bound. A general joint mask depending on (J,n_+,n_-) also needs a separate decomposition or operator bound.

The two literal physical endpoints remain in the signed multiplier, with amplitude O(ω_j²), ω_j=U_(Z+H)(q_j)-U_Z(q_j), H=C X^(2/3). Their phase, the native 53/77 twist, the original hard frequency selector and the retained angular and gcd masks remain in the sums. The outer Fourier weight on this r block is O(1/T), with the native phase, and the angular normalization is ≍X^(-1). The result is for the unfiltered Poisson×Poisson component. Previously paid low-denominator deductions and literal physical endpoint atoms are separate.

## Signed correlation and what is uniform

Write K(n)=Kl_q(a n,b), (a,q)=1 and b equal to -4h' times a unit. All q here are coprime to the fixed M, so 2 and all its primes cause no extra conductor. For lag d and complete twist t, open the two sums and take the n transform:
 
    C_d(t) = q^(-1) sum_n K(n+d) conj(K(n)) e_q(-tn)
           = sum_{x,x-c units} e_q(adx+b(1/x-1/(x-c))), c=inv(a)*t mod q.

In particular C_d(0)=c_q(d) exactly. Let s(q) be the product of the full p^e with e≥2 dividing q. At the squarefree primes the two poles are simple and distinct when bt is a unit, and the prime Weil bound applies. At a squarefree prime dividing bt and at each higher prime power, the complete sum is bounded by the size of that local modulus. CRT gives
 
    |C_d(t)| ≪ε X^ε sqrt(q s(q)) sqrt((h',q)(t,q)).

This is uniform in d,t and h'. It uses neither equal valuations on the two sides nor coprimality of their Q_i. Take one demodulated envelope term on a leg. Its lag-d product has support length O(D_i) and amplitude plus total variation O(D_i^(-2)), with the original hard cuts included. The modulation contributes a constant in n. Complete this product using C_d. The zero twist contributes at most O(|c_q(d)|/D_i). For the other twists, summation of the Fourier interval weights with sqrt((t,q)) gives error

    ≪ε X^ε q^(3/2) sqrt(s(q)) sqrt((h',q)) / D_i².

For a frequency arc of width ≍1/L, use a smooth nonnegative majorant only on the positive second moment in that arc. Its lag coefficients are O_A(L^(-1)(1+|d|/L)^(-A)). The exact d=0 contribution uses c_q(0)=φ(q). The sum of absolute Ramanujan values for d≠0, with these weights, is Oε(X^ε), by |c_q(d)|≤sum_{a|(q,d)} a and counting nonzero multiples. Thus for S_i(θ)=sum_n A_i(n)e(nθ) and an arbitrary-position arc of width ≍1/L,

    integral_arc |S_i(θ)|² dθ
      ≪ε X^ε [ q_i/(D_i L) + 1/D_i
             + q_i^(3/2) sqrt(s_i) sqrt((h',q_i))/D_i² ].

For a modulation sum use Minkowski before squaring. This explains why the envelope condition is needed also for the far leg. The arc location is uniform. A hard label interval J_0 of cardinality L_J contributes exactly the common Fourier integral of its indicator times S_+(θ) conjugate(S_-(-θ)). The hard indicator is retained, with size ≪min(L_J,||θ||^(-1)). Use the local moments on dyadic arcs of effective L≤L_J, and Cauchy on both legs in that common θ variable. When L_J≲U, the 1/D_i term is absorbed after multiplying by L. This is the derivation of the scalar estimate rather than a product of pointwise one-sided scalars.

For h' summation, fix cut scales D_i up to bounded ratios and use a uniform upper cap L_J. It is permissible to choose different leg cuts, label positions, or a subset of legal h' for each angular pair and row. The scalar bound is uniform in those choices, provided the factorization for each h' is literal. If D_i vary substantially, split into dyadic scale classes and state the resulting loss. A single retained pair per h' is covered. Summing a growing number of angular pairs requires an additional accounting.

For each fixed j,r the moduli q_i are independent of h'. Cauchy in h' and the bound sum_{0<|h'|≪K} sqrt((h',q_i))≪ε K X^ε give

    sum_h |actual hard label scalar|
       ≪ε K X^ε product_i [
          q_i/D_i + L_J q_i^(3/2) sqrt(s_i)/D_i²
       ]^(1/2).                                             (2)

Count nonzero multiples here, preserving the original h' selection. The h'=0 term must remain outside. The corresponding product-gcd estimate used below is
sum_h sqrt((h',q_+)(h',q_-))≪ε K X^ε, because sqrt(ab)/lcm(a,b)≤1.

The formula for the common Fourier integral generally fails if one leg cut is recomputed from the tag J. A bounded sum of independently verified rectangular cuts can be handled one rectangle at a time. No coverage of an arbitrary label-dependent selector is asserted.

## Charged portions

Take S_0=Z_T^(3/5) and L_*=Z_T^(1/5). On r with both s_i≤S_0, W/sqrt(U S_0)≍L_*:

- Dual-near, D_+=D_-=W: one hard tag interval of length at most a constant times L_* costs K sqrt(X) X^ε before outer normalization.
- Mixed, D_+=W, D_-=R, or the exchanged orientation: one interval of length at most a constant times (R/W)L_* costs the same. With length at most a constant times L_* the mixed bound improves by sqrt(W/R).

On the remaining r, some Q_i(r) has a square divisor d² with d>S_0^(1/3). Indeed floor(e/2)≥e/3 for e≥2. Each d² determines at most one residue class of r, since (m_i,V_i)=1, or has no solution. Both sides together contribute at most O(T Z_T^(-1/5)+sqrt(U)) exceptional integers r. For each actual label on this part, use the two Weil bounds and the interval overlap bound. For dual-near the raw scalar is Oε(sqrt(X) X^ε sqrt((h',q_+)(h',q_-))) per label; for mixed it carries W/R. Multiplying by the appropriate length cap and by the exceptional proportion stays within budget. The term L_*sqrt(U)/T is a negative power throughout the stipulated T range. For the shorter mixed cap it also retains at least the stated sqrt(W/R) saving.

With the original 1/T Fourier weight, X^(-1) angular normalization, K=X^(1/5) and the true endpoint amplitudes, the baseline is

    Oε(X^(-3/10+ε) sum_{q_j≤u, retained} ω_j²).

Only the above short intervals are charged. An arbitrary long central interval, inter-interval correlations, any additional label-dependent cuts, and any unpaid projection terms have separate budgets. Do not add the short-interval bound over a long partition and identify the result with a full central bound. The previously handled macro-far and double-deep-tail portions are not counted again in this note.

## Exact replay

Run python3 -IB check_short_labels.py from this directory or the workspace root. The companion original source files are pinned by SHA-256 and loaded without modification. The replay uses the true T=floor(X^(4/5)) samples, both phase seeds, the (2,1) and (3,2) full 59-adic shared layers, actual dual-near and mixed hard tag intervals, and exact modular lag controls. It verifies the same original angle bracket at both physical endpoints, the hard q prefix and 53/77. The finite checks illustrate the stated scopes. The estimates and the square-divisor count above are analytic.
