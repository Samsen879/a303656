Lean 4.28.0 now checks an **exact denominator-coupling theorem for two rational axes**. The norm-only claim is false even when the Gaussian norm is squarefree, both integral axis products are coprime to it, and both Gaussian outputs are integral.

### What the outputs force

Let \(z=u+iv\), \(N=u^2+v^2\ne0\), and \(a,s,d,t\in\mathbb Q\) with \(as,dt\in\mathbb Z\). Use the existing normalization
\[
W=\frac{s-Na+i(t-Nd)}{2\bar z},\qquad
P_-=2W(W+za+izd),\qquad P_+=2(W+za)(W+izd).
\]
The theorem `GaussianCoupled.minus_forces_coupling` needs only \(P_-\in\mathbb Z[i]\). In reduced terms, the axes have the form
\[
(Na,t,Nd,s)=(x/D,y/D,j/E,k/E),
\]
where
\[
\gcd(D,E)=1,\quad D,E\text{ odd},\quad
D\mid j,k,\quad E\mid x,y,\quad
D^2\mid x^2+y^2,\quad E^2\mid j^2+k^2.
\]
In particular, every prime in either denominator admits a square root of \(-1\) modulo that prime. Away from \(N\), the original denominators have exactly the support of these two pairs. Lean checks the scale bounds \(\operatorname{den}(Na)\mid\operatorname{den}(a)\mid N\operatorname{den}(Na)\) and the corresponding bounds for \(d\).

The proof first gets the integral sum and difference of the two diagonal square sums. If \(2(b^2+c^2)\) is integral, scaling by the reduced denominator of \(c\) shows that the reduced denominator of \(b\) divides it. Interchanging \(b,c\) gives equality. The integral axis products then give the opposite-numerator divisibilities and coprimality. Coprimality and the integral difference make each diagonal sum itself integral, so the congruences hold modulo the **squares** of the denominators.

Two further checked rules make this constructive.

- **Exact norm-bound criterion.** Within the coupled chart, \(2((Na)^2+s^2)\in\mathbb Z\) is equivalent to both reduced denominators of \(a,d\) dividing \(N\). It also forces \(s,t\in\mathbb Z\). This extra same-axis test collapses the two coprime denominators by forcing them equal.
- **Exact output criterion.** For primitive \(z\) of odd norm, set \(C=s^2+(Nd)^2-t^2-(Na)^2\), \(I=2(st-(Na)(Nd))\), \(R=u^2-v^2\), and \(J=2uv\). The coupling makes \(C,I\) integers. Both outputs are integral exactly when \(2N^2\) divides each of \(RC-JI\) and \(JC+RI\), and \(2ad\) is integral.

### Checked controls

For \(z=8+i\) and
\[
(a,s,d,t)=\left(\frac{58}{17},\frac{1060392}{29},\frac{17}{29},\frac{783}{17}\right),
\]
the two products are \(124752,27\), each coprime to \(65\). Both off-norm denominators occur, with \(D=17\), \(E=29\), and the actual outputs are \(9961574+2556522i\) and \(9961510+2556774i\).

Replacing only \(s\) by \(1088986/29\) preserves all the coupling constraints and \(2ad=4\). The new product \(as=128116\) remains coprime to \(65\), but the two oriented phase residues modulo \(8450\) are \(2228,2846\). Thus the coupled square tests alone do not certify either output.

A fresh source replay passed on **Lean 4.28.0, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`**, with Std only. The independent Python rational-arithmetic replay passed both controls. Lean rejected the false mutations \(17\mid65\) and \(8450\mid88777814728\). The new theorems use only `propext`, `Classical.choice`, and `Quot.sound`. The literal \(D=13\) source is unchanged. These results certify the algebraic tests for supplied data and leave the exponent-height and pointwise questions open.


### Independent replay

Obtain `D13.lean` from [#2271](https://github.com/Samsen879/a303656/pull/2271), `Descent.lean` from [#2300](https://github.com/Samsen879/a303656/pull/2300), and `GaussianExtract.lean` from [#2310](https://github.com/Samsen879/a303656/pull/2310). Verify `sha256sum -c DEPENDENCIES_SHA256SUMS`. Run `LEAN=/path/to/lean sh replay-coupled.sh`. A fresh independent build passed, including the exact interface lemmas, Python rational controls and two false mutations. No conjecture or actual D13 search conclusion follows.
