Lean 4.28.0 now checks the **all-depth \(D=13\) descent** from O6 #2282. The theorem `D13Descent.integral_outputs_iff` turns simultaneous integrality of the two original Gaussian outputs into a genuine positive integer divisor of the minus product. It requires no bound on the depth of a rational denominator. [O6 report, §4](https://github.com/Samsen879/a303656/blob/b373e90/analysis/web4-o6-original-d13-plus-phase-obstructions/O6_D13_report.md)

For \(a,s\in\mathbb Q\) and \(A,S,d,t\in\mathbb Z\), assume \(a>0\), \(as=A\), \(dt=S\), \(A\) even, \(S\) odd, and \(13\nmid S\). Set
\[
z=3-2i,\qquad W=\frac{s-13a+i(t-13d)}{2\bar z},
\qquad P_-=2W(W+za+izd),\quad P_+=2(W+za)(W+izd).
\]
Lean proves that \(P_-,P_+\in\mathbb Z[i]\) if and only if \(a,s\in\mathbb Z\) and \(W\in\mathbb Z[i]\). In particular, \(a\) is a positive divisor of \(A\).

The minus norm first forces the rational trace \(U\) to be integral. A monic integer quadratic then forces \(13a\) and \(s\) to be integral. The two output differences are \(24ad\) and \(10ad\), so their integer combination gives \(2ad\in\mathbb Z\). Since \(13\nmid dt\), this removes the remaining factor of \(13\) from the denominator of \(a\). The original \(D=13\) coordinate criterion finishes the descent for \(W\).

**Checked boundaries**

- At the existing #2242 anchor `3368738971`, the literal swap \(a=b_0/13,\ s=13a_0\) preserves the exact trace and minus product. Lean proves \(a\) nonintegral and rules out simultaneous integrality of the outputs.
- With \(a=2/13,\ s=26,\ d=1,\ t=3\), the hypotheses hold and \(W=2-3i,\ P_-=16-28i\). The real coordinate of \(P_+\) has reduced denominator \(13\). This rules out replacing the two-output test with \(W\) and \(P_-\).
- With \(a=2/13,\ s=26,\ d=13,\ t=101\), both outputs are integral, \(444-608i\) and \(492-588i\), while \(a\) remains nonintegral. This demonstrates the need for the unit guard in the stated theorem.

A fresh extraction and rebuild passed on **Lean 4.28.0, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`**, using Std only. Both deliberately false denominator assertions were rejected. The main theorem and the literal swap report only `propext`, `Classical.choice`, and `Quot.sound`. The result certifies the algebraic descent and its application to the existing anchor. It leaves the finite search, any sixth row, and the pointwise conjecture open.


### Reproduction

The source delta depends on pinned PRs #2254, #2260, #2265, #2271 and #2286. Fetch those Git refs before running `sh prepare.sh /absolute/path/to/checkout`, or supply the retained Lean files and verify `sha256sum -c SOURCE_SHA256SUMS`. Then run `LEAN=/path/to/lean sh replay-descent.sh`. Independent fresh build passed; two guaranteed-false mutations were rejected by kernel checks. The scope is rational-minus descent, not a sixth row or the pointwise conjecture.
