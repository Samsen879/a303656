# Prove an effective growing-height obstruction for rational Pell charts

**There is an explicit exclusion for height-dependent rational Pell formulas.** Both the degree and the coefficient height may grow with the actual Pell parameter. In the ordinary range \(0<D\le100Z^2\), the same bound also forces any chart that outputs an integer \(D\) to reduce to a Laurent polynomial of width at most four.

Let \(\mathcal K=\mathbb Q(\sqrt{10})\), \(x=\beta^m\), and \(\beta=39480499+5\cdot2496966\sqrt{10}\). At the actual orbit point,
\[
Z=\frac{x^2-x^{-2}}{2\sqrt{250}}.
\]
Allow \(D(x)=P(x)/Q(x)\) to be chosen separately at each height. Suppose \(P,Q\) have degrees at most \(d\) and coefficients \(a+b\sqrt{10}\) with integers \(|a|,|b|\le H\), where \(H\ge1\). Set \(B=10^4(d+1)H^2\).

**Effective criterion.** If \(x\ge B^{2000}\) and \(D(x)\) is an integer in \(0<D(x)\le100Z^2\), then:

1. The rational function \(P/Q\) is identically of the form
   \[
   d_0+\sum_{j=1}^{4}(d_jx^j+\bar d_jx^{-j}),\qquad d_0\in\mathbb Q,\quad d_j\in\mathcal K .
   \]
2. The required \(F=D(200Z^2+36+11D)-16\) is nonsquare whenever its leading coefficient at positive infinity is a square in \(\mathcal K\). A negative leading coefficient or negative net degree also excludes a square.

For example, \(d,H\le x^{1/10000}\) satisfy the height hypothesis once \(x\ge(2\cdot10^4)^{5000}\). This is a simultaneous growing-degree and growing-coefficient bound. It leaves positive leading coefficients outside the square class of \(\mathcal K\) undecided.

### Proof of the effective bounds

For a nonzero integral quadratic-field coefficient whose two embeddings have magnitude at most \(B\), its magnitude in either embedding is at least \(B^{-1}\), by its integer norm. At a positive argument at least \(2B^2+1\), a polynomial with such coefficient bounds has magnitude between \(x^e/(2B)\) and \(2Bx^e\), where \(e\) is its degree. Applying this to \(P,Q\) forces \(0\le\deg P-\deg Q\le4\) from \(1\le D\le100Z^2\).

For the Laurent conclusion, divide \(P\) by \(Q\) at infinity. The polynomial part has at most five terms, embedding magnitudes at most \(B^{15}\), and a common integer denominator at most \(B^{10}\), obtained using powers of the norm of the leading coefficient of \(Q\). Its error at \(x\) is at most \(B^{20}/x\), including the error from adjoining the reflected conjugate of its nonconstant terms. This reflection puts those terms on the rational denominator grid because \(\bar x=x^{-1}\) and \(x\) is an algebraic integer unit. An irrational constant term is separated from the grid by at least \(B^{-37}\), by its quadratic norm. A rational constant term instead forces exact equality on the grid at the given \(x\). Clearing denominators in that equality gives a polynomial with coefficient embeddings at most \(B^{27}\). If it is nonzero, the ordinary root bound is less than \(B^{56}\). Thus equality at the specified height forces the Laurent identity.

For the square test, write
\[
F=\frac{M_1}{N_1},\qquad
\begin{aligned}
M_1&=PQ(x^8+178x^4+1)+55x^4P^2-80x^4Q^2,\\
N_1&=5x^4Q^2.
\end{aligned}
\]
Both have coefficient embeddings bounded by \(B\), and the net degree \(r\) of \(F\) is at most eight. The negative-degree and negative-leading-coefficient cases follow from the same leading-term bounds.

Put \(\sigma=\rho^m\), where \(\rho=4443+1405\sqrt{10}\), so \(\sigma^2=x\) and \(\bar\sigma=(-1)^m/\sigma\). For the remaining case, match the leading \(r+1\) terms of \(F(\sigma^2)\) to the square of a degree-\(r\) polynomial \(R(\sigma)\). If \(n_0,m_0\) are the leading coefficients of \(N_1,M_1\) and \(\omega_0=\sqrt{m_0/n_0}\in\mathcal K\), then \(\theta=n_0\omega_0\) is integral because \(\theta^2=m_0n_0\). Each subsequent coefficient is obtained by dividing the remaining leading error by \(2\theta\).

For explicit bounds, take \(L=2|\operatorname{Nm}(n_0\theta)|\le B^5\). The leading coefficient has denominator dividing \(L\). At step \(j\ge1\), the denominator divides \(L^{4j-1}\), and the two embeddings have magnitude at most \(B^{10j-3}\). These bounds follow directly from the coefficient recurrence: the product terms use indices \(l,k<j\) with \(l+k\le j\), and the number of terms is less than \(B\). Thus all coefficients of \(R\) lie on the \(1/\ell\) grid over \(\mathbb Z[\sqrt{10}]\), with \(\ell=L^{31}\le B^{155}\), and have embedding magnitudes at most \(B^{77}\).

After matching, \(M_1(\sigma^2)-N_1(\sigma^2)R(\sigma)^2\) has degree at most \(2\deg N_1+r-1\) and coefficient embeddings at most \(B^{157}\). Dividing first by \(N_1(\sigma^2)\), then by \(\sqrt F+R(\sigma)\), bounds the square-root error by \(B^{162}/\sigma\). Adjoin the trace reflections of the nonconstant terms of \(R\). The additional error is less than \(2B^{77}/\sigma\), and the reflected terms take values on the rational \(1/\ell\) grid. An irrational constant term is separated from that grid by at least \(B^{-389}\). If the constant is rational, any integer square root must equal the trace Laurent polynomial exactly, since the total error is less than \(B^{163}/\sigma\).

In the rational-constant case, clear denominators in this last square equality. The resulting polynomial has coefficient embeddings at most \(B^{470}\), so every root of a nonzero such polynomial has modulus at most \(1+B^{940}\). The polynomial is nonzero by the \(5483\)-adic norm obstruction: the fixed norm polynomial has a simple root at \(4535\bmod5483\), and its pullback by \(x=\sigma^2\) has a simple root at \(4358\bmod5483\). There \(10\) splits and \(11\) is nonsquare, so a rational-function norm cannot have the required simple zero. Since \(\sigma\ge B^{1000}\), this rules out the exact equality.

### Height-dependent control

A concrete family in the theorem is
\[
D_n=(6(Z+n)+3)^2+(2(Z+n)-7)^2,\qquad 15\mid n .
\]
Its numerator over \(25x^4\) is
\[
x^8+(20n+2)\sqrt{10}\,x^6+
(1000n^2+200n+1448)x^4-(20n+2)\sqrt{10}\,x^2+1 .
\]
The leading coefficient of \(F\) is \((4/25)^2\). On the protected orbit \(K+Tj\), \(Z\equiv48\bmod60\). Consequently \(D_n\equiv2\bmod40\) and the displayed Gaussian pair is primitive: its common divisor divides \(24\), while both coordinates are odd and the second is a unit modulo \(3\). For instance, one can grow \(n\) as \(15\cdot2^{\lfloor\log_2 U_\rho/100000\rfloor}\), where \(U_\rho\) is the rational coordinate of \(\rho^m\). This stays in the effective range at the frozen heights.

I ran an exact finite Pell check at exponent \(12001\), with \(n=30\), \(H=907448\), and \(\sigma>B^{1000}\). It confirmed the numerator identity, primitive support, normalization, and nonsquare \(F\). That finite check is separate from the protected orbit. I also reran all nine positive identities, all 47 negative blocks, and the protected \(e73\) congruence. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py`.

The result rules out a class of genuinely height-dependent choices. It leaves larger coefficient budgets, algebraic rather than rational choices, and the positive leading square classes outside \(\mathcal K\) open. No tenth protected integer-coordinate witness was found.
