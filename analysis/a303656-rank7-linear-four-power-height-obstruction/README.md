# Literal rank-7 four-power Gaussian construction obstruction

**The literal rank-7 cofactor \(C\) remains UNKNOWN.** I proved a factorization-free obstruction for a specified family of direct Gaussian constructions: after clearing the native denominator in \(\mathbb Z[i]\), no integer linear formula in the four native powers can give the target norm if every real and imaginary coefficient has absolute value at most \(131072\). The proof uses eight integer inequalities and covers the whole coefficient box without enumeration.

### The literal obstruction

Write
\[
A=3^{270},\qquad B=5^{135},\qquad S=3^{113},\qquad T=5^{100},
\qquad N=A^2+B^2-T^2-S+7986363.
\]
Thus \(C=N/(441\cdot39929)\). Since \(39929=100^2+173^2\) is prime, any Gaussian representation of \(C\) gives one of \(N\) by multiplication by \(21(100+173i)\). Conversely, any representation of \(N\) can be divided first by \(21\), then by an appropriate Gaussian factor of \(39929\), to recover a representation of \(C\).

The excluded family is
\[
z=A g_A+B g_B+T g_T+S g_S+g_0,\qquad
g_j\in\mathbb Z[i],\qquad
|\Re g_j|,|\Im g_j|\le H=2^{17}.
\]
Suppose \(z\bar z=N\). Compare the contributions at \(A^2,AB,AT,B^2,AS,BT,BS\) in that order. At each step, the replay bounds the remaining discrepancy strictly below the smallest nonzero contribution at the current scale.

1. The \(A^2\) comparison forces \(|g_A|^2=1\). Rotate to \(g_A=1\).
2. The \(AB\) and \(AT\) comparisons force \(\Re g_B=\Re g_T=0\).
3. The \(B^2\) comparison forces \(|g_B|^2=1\). Conjugate if needed so \(g_B=i\).
4. The \(AS\), \(BT\), and \(BS\) comparisons force \(\Re g_S=0\), then \(g_T=0\), then \(g_S=0\).

The remaining \(z=A+iB+g_0\) can change \(A^2+B^2\) by at most \(2H(A+B)+2H^2\). The literal correction has absolute value \(T^2+S-7986363\), which is strictly larger.

There is also a uniform identity obstruction. With the four powers replaced by independent variables, \(A^2+B^2-T^2-S+7986363\) is irreducible even over \(\mathbb Q(i)\), since it is monic up to sign and linear in \(S\). It is fixed by complex conjugation, so its valuation in any rational-function Gaussian norm is even. The integer comparisons above are what make the bounded result apply to the **literal specialization**.

### Exact controls

- **Positive at the same scale.** \((A-519)+i(B-1343)\) lies inside the coefficient box and is exactly divisible by \(21(100+173i)\). The quotient gives an integer two-square witness for an 832-bit comparison value.
- **Raw negative near the literal target.** \(C+188\) is also 832 bits, agrees with \(C\bmod4\), and is \(7\bmod49\). Its odd valuation at \(7\) rules out a Gaussian norm. That valuation belongs to the control alone.


Run `python -I -B verify.py`. Root replay passed the complete eight inequalities and both exact controls. The targeted ansatz is strictly bounded; no arbitrary Gaussian representation claim.
