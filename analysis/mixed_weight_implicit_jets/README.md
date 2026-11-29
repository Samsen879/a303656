**A weighted implicit graph admits a separate precision budget for every mixed Hasse coefficient and every output row.** On a literal index-1 control, the resulting replay uses five scalar graph solves and jets with \(6,4,3,1,1\) active coefficients. It agrees with independent original-coordinate evaluation at all 15 mixed lower nodes. One mixed coefficient is \(13\bmod121\), and dropping its second digit changes the predicted original row at \(11^9\).

### Mixed weighted implicit-jet theorem

Let \(G(y,u)=0\) be regular equations over \(\mathbb Z_p\) with a unit square \(y\)-minor at a compatible residue. Let \(F_i(y,u)\) be the remaining integral output rows, each requested mod \(p^{E_i}\). The equations and outputs may be polynomials or integral analytic germs on the fixed residue ball.

Take an integral formal section \(u=\Psi(X,T)\) centered on the ball. Use positive integer weights \(a,b\) and physical parameters \(X=p^a x,\ T=p^b t\), with powers applied coordinatewise. The section may mix \(X,T\) nonlinearly. After solving \(G\), let \(H_{i,\alpha}(x)\) be the coefficient of the **unscaled** \(T^\alpha\) with \(X=p^a x\).

1. **Coefficient precision.** In row \(i\), keep \(H_{i,\alpha}\) mod \(p^{E_i-b\cdot\alpha}\). If \(b\cdot\alpha\ge E_i\), the term vanishes at that precision.
2. **Outer Newton budget.** For each retained coefficient, use only the lower set
   \[
   \{\beta\ge0:a\cdot\beta+b\cdot\alpha<E_i\}.
   \]
   Newton inversion works when the factorials on this set are units. At an outer node \(q\), an implementation can omit every jet slot with \(a\cdot q+b\cdot\alpha\ge E_{\max}\). The retained slots still require their original precision. The node weight reduces the number of slots.
3. **Actual carries.** If a row is to be divided by \(p^d\), certify divisibility of the reconstructed **scaled** coefficients before dividing. The output then has precision \(p^{E_i-d}\).

**Proof.** Hensel lifting at the center and formal implicit lifting give an integral graph. At a fixed outer node, the unscaled jets can be solved in the quotient ring with coefficient slots
\[
[T^\alpha]\ \bmod p^{\max(E_{\max}-b\cdot\alpha,0)}.
\]
This is a ring quotient: multiplication by another monomial only lowers the precision needed for the product. Solve by increasing total degree. At degree \(\alpha\), a change in the regular coordinates contributes the same constant unit Jacobian times the coefficient change. All other terms are already determined by lower degrees. A downward subset of slots works by the same argument.

After substituting the outer scaling, the coefficient of \(x^\beta\) in \(H_{i,\alpha}\) is divisible by \(p^{a\cdot\beta}\). Scaling \(T^\alpha\) adds \(p^{b\cdot\alpha}\), proving the lower-set bound. On that set the Newton evaluation matrix is triangular with unit factorials, proving coefficient recovery and the divisibility test.

The precision bound is sharp under these hypotheses. In a unit equation \(y-\lambda T^\alpha=0\) with output \(y\), changing \(\lambda\) by \(p^{E_i-b\cdot\alpha-1}\) changes the physical output mod \(p^{E_i}\) at \(t=(1,\ldots,1)\). This ambiguity survives even if the output is known to be divisible by \(p^d\) for \(d<E_i\).

### Independent literal index-1 check

The replay uses the pinned index-1 seed, twist \(1\), gauge \(x_2=1\), and the previously verified eighth-layer point on the \(u+v=-1\) line. It varies three physical free coordinates from that point:

| Parameter | Zero-based coordinate | Displacement |
|---|---:|---:|
| Outer \(x\) | 28 | \(p^2x\) |
| Jet \(u\) | 27 | \(p^3u\) |
| Jet \(v\) | 29 | \(p^4v\) |

It recovers original row 14 mod \(p^9\) and rows \(15,28,29,30,31\) mod \(p^8\). At \(x=0\), the unscaled \(uv\) coefficients are \(13\bmod121\) in row 14 and \(2\bmod11\) in row 15. The independent original row-14 rectangular difference is \(13p^7\bmod p^9\). Replacing \(13\) by \(2\) changes it by exactly \(p^8\). [Pinned evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

On the explicitly restricted panel \(x=0,\ 0\le u,v<11\), the seventh-layer roots are exactly \((0,v)\), and the sole eighth-layer root is \((0,0)\). The matched \((0,1)\) point shares the original residue mod \(p^4\) with the positive. Its raw row-14 carry is \(10\) at the next layer, and its original Jacobian row 14 is zero. This is a check on that panel and the stated mixed-precision chart.


### Replay

Run `python -B index1_mixed_jet.py`. The 15 original-equation nodes test the separate precision budgets and the independent mixed coefficient. This is a tool for a chart with a unit regular minor; it does not assert formal coefficient recovery from nonunit-factorial outer samples.
