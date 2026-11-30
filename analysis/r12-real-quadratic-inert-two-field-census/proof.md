# Frozen +9: complete finite exclusion of small real quadratic fields inert at 2

**Result.** For every positive squarefree integer D ≤ 12000 congruent to 5 modulo 8, no rational embedding of Q(sqrt(D)) into 2×2 matrices contains an integral certificate for the original frozen +9 pair. The field element and rational embedding may vary with the frozen index. Other residue classes at 2 and larger D are not covered. This does not decide the tenth positive.

## Reduction

Use the determinant-four Gram equivalence in [#653](https://github.com/Samsen879/a303656/pull/653/files), with A = 1+30U² and B = 5A−4 on the fixed progression from [#213](https://github.com/Samsen879/a303656/pull/213/files). A certificate L has determinant ±1 or ±2 and real eigenvalues; its quadratic eigenvalue field must be unramified and inert at 79 because the characteristic discriminant is a nonsquare 79-adic unit. This removes 619 of the 1216 D values. For the other 597, D ≡ 5 mod 8 implies 2 is inert. An algebraic integer of even norm then lies in 2 O_F, so its norm is divisible by 4; ±2 are excluded.

Write τ for the integral trace. For determinant +1 the necessary square is 5A−τ²; for determinant −1 it is B−τ². Neither condition depends on the choice of rational basis. These are necessary, not claimed sufficient on their own.

## Units and certificates

The first continued-fraction solution of x²−Dy²=1 generates the positive norm-one subgroup of Z[sqrt(D)]. Reduction in the maximal order modulo 2 takes values in the group of order 3, with kernel the units in that suborder, so the index of this subgroup in the maximal-order positive norm-one subgroup is 1 or 3. Test exact cube-root existence by t³−3t=2x and t²−4=Dz², t≡z mod 2. This recovers the maximal-order norm-one generator ε. For trace T of ε, a norm-minus-one generator exists exactly when m²=T−2, m²+4=Dj², and m≡j mod 2 have integer solutions with m,j>0; then its square is ε. An overall sign of a unit never affects the square test. [Generalized Pell units, Stanford notes](https://math.stanford.edu/~conrad/154Page/handouts/genpell.pdf)

Each supplied witness prime is checked prime and checked to fix the actual frozen Pell ring because β^M = 1 mod p. The code recomputes the true A and B from β^(2R), enumerates the full order orbit of ε in the quadratic ring mod p (including when p ramifies), and records allowed exponents for the relevant fixed-norm coset. An empty residue intersection over the shared periods excludes all unit powers. There are 857 sign certificates: 304 with one row, 546 with two, and 7 with three. The other 337 fields in the 597 have no norm-minus-one unit. The choice of certificate is not asserted minimal. The independent search used only protected primes ≤4000; replay validates the complete table without repeating the search.

Run `python replay.py` with `certificates.json` beside it. This finite certificate does not exclude any particular fixed field outside its stated domain without further checks.
