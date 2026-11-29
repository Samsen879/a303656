# Real two-square indicator correlation and its remaining variance

Use the same (A,B), label multiplicities, M and real window X<n≤2X as in [the actual Gaussian correlation theorem](https://github.com/Samsen879/a303656/pull/197). Put b(m)=1 if m is a nonnegative sum of two squares and 0 otherwise, and let T_X(n)=sum_s b(n−s). Write C_b(X) for the ordered distinct-value label correlations, i.e. omit all pairs of equal numerical labels, not just identical exponent pairs. Let beta be the Landau–Ramanujan constant. Write S for the positive odd integers supported only on primes that are 3 mod 4 (including 1). With the full composite-modulus energy rho of the native label law, define
```
I = (1/4) Σ_{q in S} rho(q)/q
    + (3/2) Σ_{4|q, odd_part(q) in S} rho(q)/q.
```

**Theorem.** The actual normalized indicator correlation C_b(X) log(X)/(X M²) has liminf at least I>0 and finite limsup. This does not assert that the limit exists. For each j let Q_j=2^j ∏_{p≤j, p=3 mod 4}p^j and U_X=sqrt(log X) T_X/M. Convergence to I is equivalent to
```
lim_{j→∞} limsup_{X→∞} E_X Var_X(U_X | n mod Q_j) = 0,
```
where E_X and Var_X concern uniformly sampled actual integers in the window, not a local measure.

## Fixed-modulus lower bound

For fixed q let mu_q be the limiting probability distribution of the residue of a positive two-square integer. Use the unconditional Landau and [Prachar](https://doi.org/10.1002/mana.19530100103) results (see [Gorodetsky §1A](https://arxiv.org/pdf/2111.12662) for the statement of the fixed-modulus unit case). Nonunit residues follow by peeling the prescribed prime powers. An inert power must have even valuation; at a split prime every valuation is allowed; at 2 the residual odd part must be 1 mod 4. Applying the unit formula separately to the remaining residue classes gives CRT factorization of mu_q, as distinct from the native label law P_q, which is not prime-wise independent. Infinite valuation tails can first be cut at a fixed exponent H and then bounded by the Landau estimate applied after dividing by p^H if split or dyadic, or by p^(2 ceil(H/2)) if inert. This gives respectively O(p^−H) or O(p^−2ceil(H/2)) in the normalized limiting mass.

For labels ≤X/2 the residual interval endpoints are between X/2 and 2X. The fixed-modulus prefix asymptotic is uniform there and gives interval length X. The other O(log X) labels contribute at most O(X log X), negligible on the first-moment scale XM/sqrt(log X). Thus the limiting conditional mean in residue class v is beta q (P_q * mu_q)(v), and squared conditional means give a lower bound beta² q sum_v (P_q * mu_q)(v)^2. The equal-label square terms contribute O(X (log X)^(3/2)) on the unnormalized scale by the Landau bound and the O((log X)^2) collision count in #197, hence are negligible even before passing to the conditionals.

## Explicit supremum

For a primitive additive character of denominator p^a, the absolute Fourier coefficient of mu is p^−a if p is inert, zero for split p. To see the inert magnitude, the exact even valuation 2i has weight (1−p^−2)p^−2i and is uniform on the residual units. The only nonzero primitive contributions are the zero residue and, when a is odd, the shell at a−1. For p=2 the coefficient vanishes at a=1 and has magnitude 2^(1−a) at a≥2: shells below a−2 sum to zero, a−1 cancels the zero residue, and a−2 has all its mass on one odd part mod 4.

For an exact denominator d let E_d be the sum of squared Fourier coefficients of P over the primitive frequencies. Parseval gives q rho(q)=Σ_{d|q}E_d. The supremum of the lower bounds over q is beta² Σ_d w(d)E_d/d², with w=1 on odd inert denominators, 4 on denominators divisible by 4 with inert odd part, and 0 otherwise. All summands are nonnegative, and convergence follows from E_d≤d rho(d) and #197. Möbius inversion and absolute summability permit changing order: the odd Euler factor is ∏_{p inert}(1−p^−2). At 2 the coefficients on rho(u), rho(2u) for odd u combine to 1/2 times the odd factor because every label is even and rho(2u)=rho(u); the coefficients on rho(q)/q for 4|q have dyadic multiplier 3. As beta² times the odd product is 1/2, this gives the stated I exactly.

## Upper bound and the gap

Rieger's positive-shift sieve bound, as stated in [Kurlberg–Ueberschär, Theorem 3.2 and Remark 4](https://arxiv.org/pdf/1311.1396), bounds each nonzero-shift real pair contribution by O(X/log X) times ∏_{p|h, p=3 mod 4}(1+1/p), using the containing positive residual interval 1≤j≤2X and 0<h≤2X. The possible j=0 contributes at most one. Average the displayed factor using the divisor tail from #197, as its expansion uses only squarefree inert divisors with weight 1/q. This gives the uniform finite limsup. Finally apply the exact decomposition of E_X U_X² into the squared conditional mean and the expected conditional variance. The first term tends to the fixed-Q bound, and those bounds increase to I along Q_j. The omitted equal-value terms are negligible. This proves the stated equivalence, not the vanishing condition itself.

Run `python3 verify.py`. It uses elementary exact finite arithmetic to confirm two positive fixed-q constants (divide by beta²): 155/144 for 3/5 mod 24, 3047/2352 for 7/13 mod 168. It also checks endpoint and nonfactorization controls independently of the limiting proof.
