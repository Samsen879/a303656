**Two disjoint parts of the primitive \(17\)-free residual can be paid for \(9{,}161{,}964\) limiting ticks.** Omitted powers with regular base-3 lifting cost at most \(87{,}161\) ticks. The remaining conductors with a sufficiently large cofactor-conditioned subgroup at a prime \(p>Z\) cost at most \(9{,}074{,}803\). This leaves **\(18{,}383{,}810\) ticks** of the \(27{,}545{,}774\)-tick target for all other primitive conductors. I have no bound at that level for the remainder, so **\(s=67\) remains unproved**.

### A twisted-subgroup bound with the cofactor retained

Use the previous definition of \(A(d)\), the centered phase energy summed over primitive additive frequencies of denominator \(d\). For \(d=p^h r\), \(p\nmid r\), define
\[
u=\frac{\operatorname{ord}_{p^h}3}
        {\gcd(\operatorname{ord}_{p^h}3,\operatorname{ord}_r3)},\qquad
v=\frac{\operatorname{ord}_{p^h}5}
        {\gcd(\operatorname{ord}_{p^h}5,\operatorname{ord}_r5)}.
\]
For every allowed \(p^h r\),
\[
\boxed{\quad
\frac{A(p^h r)}{(p^h r)^2}
\le
\frac{4501365707669}{4000000000000}
\frac{\rho(r)}{r\,uv\,\operatorname{lcm}(u,v)} .
\quad} \tag{1}
\]

To prove (1), extend the cofactor frequency sum to all frequencies and apply Parseval modulo \(r\). At each cofactor sum, use convexity over its ordered residues \((3^c,5^e)\bmod r\). Those residues fix the two exponent classes. The corresponding local orbits are cosets of subgroups of sizes \(u,v\), with the original phases still read from those same exponents.

For a fixed phase \((m,j)\), expand on the two remaining exponent clocks. The Fourier coefficients factor into twisted sums on the two local subgroup cosets. A clock character contributes only if it descends to the corresponding local subgroup. The squared twisted sums are invariant under multiplication of the frequency by their respective subgroups. On each coset of the product subgroup \(J\), the mean of their product is the product of their means. Indeed, every intersecting pair of subgroup cosets has exactly \(|H_3\cap H_5|\) elements. Complete additive Parseval bounds the two sums of squares by \(p^h/u\) and \(p^h/v\), and \(|J|=\operatorname{lcm}(u,v)\).

Centering the phase vector is an orthogonal contraction. Cauchy–Schwarz on each phase fibre leaves a factor bounded by the maximum fibre size. For \(m=1,4,8,16,32\), these factors are \(0,1,1,2,4\) at \(j=0\) and \(1,1,1,1,2\) at \(j\ge1\). The latter bound holds at every depth because fixing the first-exponent tag determines its residue modulo 4. Summing with the frozen \(w_m5^{-j}\) gives the coefficient in (1).

Apply (1) when \(p>Z\), \(h=1\), and
\[
uv\,\operatorname{lcm}(u,v)\ge p^2/2^{16}.
\]
The positive prime union retains the full cofactor sum, bounded by \(41/25\). The frozen ordinary-prime estimates give \(\sum_{p>Z}p^{-2}\le 1.0003/(Z\log Z)\) by partial summation. This gives **\(9{,}074{,}803\) ticks**. [Frozen prime estimate] · [Whole-cofactor estimate]

### Exact cancellation at an omitted prime power

Suppose \(h\ge2\) and \(v_p(3^{\operatorname{ord}_p3}-1)=1\). If \(p^{h-1}\nmid\operatorname{ord}_r3\), then
\[
A(p^h r)=0.
\]
Shift the first exponent by the LCM of its order modulo \(p^{h-1}\), its order modulo \(r\), and its phase period. This preserves the cofactor residue and every phase label. The phase periods have only prime factors 2 and 5. The shift therefore generates all \(p\) top-digit lifts, which cancel at every primitive frequency.

For the remaining conductors in this class, the cofactor order is at least \(p^{h-1}\). Applying the inherited \(((6/5)\log K+8/5)/K\) cofactor majorant at \(K=p^{h-1}\) and summing the missing powers gives **\(87{,}161\) ticks**. The sum splits at \(\lfloor\sqrt Z\rfloor\). Above that point it starts at \(h=2\). Below it, the first missing power exceeds \(Z\). This bound covers a conductor once if any omitted power qualifies. The large-subgroup charge is then applied to conductors outside that class.

### Native obstruction and finite-window scope

The primes
\[
p=43811017175060311549,\qquad r=175244068700241246193
\]
have order pairs \((3q,q)\) and \((2q,48q)\), respectively, for the same prime \(q=3650918097921692629\). Both are omitted and the conductor \(pr\) lies on the actual smooth support. Its cofactor-conditioned products in (1) are **9** at \(p\) and **4,608** at \(r\). Large unconditional orders therefore do not give the required subgroup sizes.

This conductor also has genuine primitive energy. The \(m=8,j=0\) phase reads the sign \((-1)^e\). At a primitive CRT frequency, group each orbit sum by its residue modulo \(p\). Each nonempty coefficient is a sum of distinct powers of \(\zeta_r\), with signs on the \(5\)-axis. Its constant coefficient is zero, so it cannot vanish by the prime cyclotomic relation. The resulting polynomial in \(\zeta_p\) has zero constant coefficient and a nonzero coefficient. It remains nonzero over \(\mathbb Q(\zeta_r)\).

All bounds above concern the limiting vectors. For the literal exponent prefixes, restriction to the specified primitive modes is an orthogonal contraction in the existing prefix comparison. The **\(79{,}686\)-tick squared prefix allowance is still paid once**. The short-exponent correction, adaptive weight, and denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\) stay in the whole-window transfer. [Primitive target and prefix replay]


Run `python3 -I -B check.py` for independent exact factor, order and ceiling verification. This is two parts of a required upper bound; the remaining 18,383,810 ticks are not paid.
