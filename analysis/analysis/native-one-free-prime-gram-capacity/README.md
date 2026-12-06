# Cap the one-free-prime false/false family below a useful Gram budget

Exact polynomial-exponent capacity bounds put the specific original-cutoff family below 10^-6 of Gram, and its full admissible one-free-prime range below 0.034 in one orientation, compared with >0.5705 needed. No covariance or global-rate improvement. Root exact numerical enclosure passed; independent analytic audit queued.

**The proposed family is too small to close the benchmark, even if every unresolved three-companion case is settled.** At the original cutoff, the entire previously specified box can remove less than \(10^{-6}\) of the normalized pair Gram. More generally, varying the exponents throughout the feasible range of the same one-free-prime construction raises that ceiling to less than **\(0.034\) of the Gram**. The benchmark requires a deduction greater than \(0.5705\) of the Gram.

These are upper bounds on the weight available for subtraction. They give no new covariance or exception bound.

### Ceiling for the whole construction

Keep the actual [native labels](https://github.com/Samsen879/a303656/pull/1819), the \(71/179\bmod216\) cells and their \(n\equiv0\bmod7\) refinements, and the literal window \(I=(x,x+Y]\). Write \(T=|C\cap I|\), \(L=\log X\), and \(D=\lfloor\sqrt T/L^5\rfloor\). As before, the left remainder is \(mp_1p_2P\), where \(p_1,p_2\) are inert marks, \(m\) is split-supported, and \(P\) is the free split prime. The right remainder has a valuation-one inert mark \(q\), and its other inert factors exceed \(X^\zeta\).

Put \(u=\log_X p_2\), \(v=\log_X q\). Consider the same cutoff ordering \(p_2<q\), \(p_1p_2<D<p_1q\), with distinct right companions and fixed power margins in the semilinear level condition. The proof may vary the bands or take a union of admissible fixed bands. The necessary inequalities are
\[
 \zeta\ge(1-v)/5,\qquad
 v+\zeta<\tfrac12(1-\log_X(mp_1p_2)),\qquad
 \log_X p_1+v\ge\tfrac12-o(1).
\]
The first ensures at most three remaining inert factors by parity and height. The second is the square-root distribution budget for the free prime. Thus the relaxed admissible region is
\[
                         0<u<v,\qquad 10u+6v\le1.
 \tag{1}
\]
The upper bound below discards \(p_1,m\) altogether after deriving this region. There is no separate charge or gain for each choice of those variables.

For a point in the family, put \(a=\log p_2/\log D,\ b=\log q/\log D\), and let \(\gamma_i=\log Q_i/\log D\) for the right companions below \(D\). The original polynomial has the uniform bounded-mark expansion
\[
 \Lambda_D=-a-\sum_i F(1-\gamma_i)
                 +\sum_{i<j}F(1-\gamma_i-\gamma_j)+o(1),
 \quad
 F(w)=(w)_+-(w-a)_+-(w-b)_++(w-a-b)_+.
\]
Here \(0\le F\le a\), with support \(0<w<a+b\). The formula follows from the optimal divisor coefficients with their hard cutoff. On polynomial complementary arguments the denominator asymptotic gives the logarithmic ramp. On smaller arguments, monotonicity gives uniform \(o(1)\) after taking the polynomial boundary exponent to zero. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

Condition (1) implies \(\zeta\ge 2u+v\) and \(3\zeta\ge1/2\), with strict inequalities under the level slack. If a singleton tent is nonzero, its companion has raw exponent greater than \(1/2-u-v+o(1)\). Two such companions, together with a third of exponent at least \(\zeta\), would exceed the right height budget \(1-v\). Only the three-companion case could have two singleton terms in the first place, because the total number of companions is odd. Also, any pair involving an active singleton has product above \(D\), since the other companion exceeds \(X^\zeta\). So there is at most one singleton penalty and at most one pair refund when it occurs. Without an active singleton there are at most three pair refunds. Both cases give
\[
                       |\Lambda_D|\le2a+o(1)=4u+o(1).
 \tag{2}
\]
This estimate includes the unresolved three-companion configurations.

For fixed \(p_2,q\), every target lies in the genuine simultaneous progression \(p_2\mid n-s,\ q\mid n-t\), and there is no other inert prime below \(J=X^{(1-v)/5}\) on either remainder. On this progression apply the ordinary pair upper sieve at divisor cutoff \(J\), omitting \(p_2,q\). Its main term is bounded by
\[
 (1+o(1))\,\frac{T\mathcal C_\kappa(t-s)}{L}
                    \frac{\pi}{4 p_2q\,((1-v)/5)}.
\]
The omitted-prime factors are \(1+o(1)\) on fixed polynomial bands. The count uses the two actual floor endpoints. The per-pair sieve expansion error is \(O(J^2L^2)\), and its sum over all \(p_2,q\) in (1) is \(O(X^{1/2}L^3)\): for fixed \(q\), the number of possible \(p_2\) is at most \(X^{1/10}q^{-3/5}\), while \(J^2=X^{2/5}q^{-2/5}\). This is \(o(T/L)\).

Now combine (2) with inert-prime harmonic measure \(du/(2u)\,dv/(2v)\). Enlarging any fixed admissible bands to the full triangle gives the ceiling
\[
 5\pi\int_0^{1/6}\int_0^{\min(v,(1-6v)/10)}
       \frac{u}{v(1-v)}\,du\,dv
 \le 6\pi\left[\frac1{1024}+
       \frac{\log(8/3)-105/128}{200}\right]
 <0.034.
\]
The integral is finite at zero, so taking the supremum over fixed admissible bands introduces no boundary loss. For the previously specified box, \(u\in[.001,.0015]\), \(v\in[.012,.013]\), the known sifting height \(X^{.240}\) gives the tighter ceiling
\[
   \frac{\pi(.006)^2}{16(.240)}
      \log(3/2)\log(13/12)<10^{-6}.
\]

The argument is uniform in the actual label pair. It also applies on the exact inert-square quotient strata: use that stratum’s actual progression length and corresponding pair kernel, then sum the nonnegative stratum kernels. The resulting normalization is the true \(b_2\) Gram. In particular, square extraction does not multiply the available fraction by the number of strata.

For comparison, reaching a \(226.89\) ppm zero bound by this second-moment comparison would require a reduction of at least
\[
        \frac\pi2-\frac1{1-0.00022689}>0.5705
\]
in Gram units. Even adding the reversed orientation at full capacity would leave more than \(0.5025\) to find elsewhere. The biggest certified obstruction is therefore the **total weight capacity of this construction**, rather than the count on its last critical strip. A subtraction of benchmark size requires sectors beyond this cutoff ordering and one-free-prime level budget.

### Exact rounding replay

This certifies the displayed ceilings using integer arithmetic. The logarithm bound is the positive \(\operatorname{artanh}\) series with a geometric tail bound.

Run `node check.js` in this directory.

Executed output, with the rational upper bounds scaled by \(10^{12}\) and \(10^9\) and floored:

```text
956249 33549615
```
