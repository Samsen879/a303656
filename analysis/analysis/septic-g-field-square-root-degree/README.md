# Bound the degree of a rational G-field square root on two local branches

**The \(G\)-field square root must have degree at least \(23\)** in the basis \(1,\gamma,\ldots,\gamma^{26}\) whenever the support has two nonintegral roots at \(7\). **If the support has four nonintegral roots at \(11\), the bound is \(25\).** These bounds apply to rational square roots with arbitrary coefficient denominators. The exact residue censuses below also identify when the lower bound is \(26\).

This excludes an entire low-degree family of global norm equations. It gives an additional exact relation between the quotient evaluated at \(t\) and the literal rank-seven cofactor \(C\). **The original \(T\) and \(C\) remain UNKNOWN.**

### From \(P(t)=s^2\) to a degree bound

Let \(P=DS\) be the primitive integer numerator of a septic support realizing the target. The forced negative \(G\)-word and \(P(t)=s^2\) give
\[
-P(\gamma)=W(\gamma)^2,\qquad W\in\mathbb Q[X],\quad \deg W\le26.
\]
At \(p=7,11\), \(\bar G\) is squarefree. The algebra \(\mathbb Z_p[X]/G\) is therefore a product of rings of integers of unramified fields. Since \(W(\gamma)^2\) is integral, so is \(W(\gamma)\) in every component. Thus **the coefficients of the degree-\(\le26\) representative \(W\) are \(p\)-integral**, and reduction gives
\[
\bar W^2\equiv-\bar P\pmod{\bar G}.
\]

Write \(S=AB\) locally, with \(B\) the monic integral part and \(A\) the factor of negative-valuation roots. Then \(\overline{DA}\) is a nonzero constant \(\rho\), so \(\bar P=\rho\bar B\). Also \(DA(t)\equiv\rho\bmod p\). The exact square \(P(t)\) forces \(\chi_p(\rho)\) to equal the normalized unit sign of \(B(t)\). This sign is the required denominator sign from the quintic census at \(7\), and the corrected character at \(X-\bar t\) at \(11\). Replacing \(\rho\) by any representative of the same square class preserves every possible square-root degree.

Taking both signs of each nonzero root in the residual field factors of \(G\), and assembling by polynomial CRT, gives:

| Local support condition | Admissible residual \(B\) | Minimum degree \(23\) | \(24\) | \(25\) | \(26\) |
|---|---:|---:|---:|---:|---:|
| Two nonintegral roots at \(7\) | 70 | 1 | 8 | 36 | 25 |
| Four nonintegral roots at \(11\) | 7 | 0 | 0 | 4 | 3 |

These are minimum degrees **in the residue algebra**. Since reduction cannot increase degree, they give the stated bounds over \(\mathbb Q\).

### Global quotient consequence

The equation can be written
\[
W(X)^2+P(X)=G(X)Q(X),\qquad Q\in\mathbb Q[X].
\]
Its quotient has odd degree \(2\deg W-27\) and positive square leading coefficient. The two local classifications force \(\deg Q\ge19\) and \(\deg Q\ge23\), respectively. Evaluating at \(t\) gives the exact positive norm identity
\[
W(t)^2+s^2=G(t)Q(t),\qquad Q(t)>0.
\]
Here \(G(t)=21^2(100^2+173^2)C\). Consequently, for **every** inert prime \(p\equiv3\bmod4\),
\[
v_p(Q(t))\equiv v_p(C)\pmod2.
\]
In particular, establishing that \(Q(t)\) is a rational two-square norm in a genuine candidate would certify that \(C\) is an integer two-square norm, by the inert-prime criterion. The identity supplies a transfer test, while the degree bounds rule out obtaining it from a low-degree \(Q\) on these local branches.


### Replay

Run `python3 -B replay.py` with SymPy. The local J list uses distinct factors, allowing the known repeated X-2 at 7. Exact residual CRT square-root censuses force degree >=23 with two nonintegral roots at 7, or >=25 with four at 11. Establishes a rational two-square transfer identity via Q(t), not any actual rational root or resolution of C/T.
