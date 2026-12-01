**The original degree-seven chart is excluded whenever the odd-valuation support of its sextic norm factor lies in \(\{2,3,5,7\}\).** More generally, every candidate with the required full Kummer words lies on one of a finite set of explicit genus-two twists. The exclusion uses a new all-depth obstruction at \(7\), followed by a joint square test at \(2\). It leaves other twists open. **The original genus-16 \(T\) remains UNKNOWN.**

### Joint isolation of the three norm factors

For \(X^7=k\), write
\[
w=t^7,\qquad M(k)=A^7+k^{20}(k-1)^7,\qquad
R(k)=\operatorname{Res}_X(X^7-k,J(X-t)).
\]
The ordinate norm is \((w-k)M(k)R(k)\). For reduced \(k=a/b\), denote the three homogenized factors by \(L_h,M_h,R_h\), of degrees \(1,27,6\). The exact Sturm calculation shows \(J>0\) on \(\mathbb R\). Squarefreeness of \(R\) then gives \(R(k)>0\): nonreal factors come in conjugate pairs, and a real zero contributed by such a pair would be repeated. An actual ordinate also requires \(k<w\), since \(H(X)<0\) at the real root for \(k>w\). Thus all three norm factors are positive for an actual candidate.

At each prime, a square total norm allows odd valuations on either zero or two factors. This gives squarefree labels \(d_{LM},d_{LR},d_{MR}\), with each label supported on the corresponding pairwise resultant. A denominator prime cannot be shared, since \(L_h\) and \(M_h\) are units there. In particular
\[
R_h=\delta\,z^2,\qquad
\delta=d_{LR}d_{MR}\ \mid\
\left|\operatorname{Res}\!\left(R,(w-k)M\right)\right|.
\]
The replay checks that the last resultant is nonzero and that \(R\) is squarefree of degree six. Thus each allowed \(\delta\) gives the genus-two curve \(y^2=\delta R(k)\). The necessary character triple for \(\delta\) at \(11,29,37\) is **\((-,+,+)\)**: the \(11\)-adic numerator phase gives \(R(0)\equiv2\), and the two required denominator phases give square leading terms for \(R_h\). The twist reduction still leaves the other norm factors and the full ordinate to check. [Genus-two models from squarefree sextics](https://doi.org/10.1137/25M1804650)

### Why the small-support chart closes

**At \(7\), \(R_h\) must be a unit.** Negative \(v_7(k)\) is excluded by the leading nonsquare \(-1\) in the ordinate norm. On integral phases, \(R(k)\) vanishes modulo \(7\) only for \(k\equiv w\). In that disk put \(s=v_7(k-w)\).

- If \(s=1\), the shifted polynomial \((t+d)^7-k\) is Eisenstein. In its totally ramified degree-seven field, \(v_7(d)=1/7\).
- If \(s\ge2\), take the seventh root \(\alpha\equiv t\bmod7\) in \(\mathbb Q_7\) and the root \(X=\alpha\zeta_7\) in the totally ramified cyclotomic factor. There \(v_7(X-t)=1/6\).

In both cases \(H(X)/(X-t)^6\) has residue \(-g'(0)J_4\equiv3\bmod7\), a nonsquare in the residue field \(\mathbb F_7\). This excludes the whole disk, at every depth.

If the odd-valuation support of \(R_h\) is contained in \(\{2,3,5,7\}\), the unit result at \(7\) and the character triple leave **only \(\delta=30\)**. This last choice fails at \(2\). A denominator at \(2\) leaves \(L_h,M_h\) odd and forces even \(v_2(R_h)\). For integral \(k\), \(M(k)\) is odd. If \(v_2(w-k)=2\), the square total norm again forces even \(v_2(R)\); if \(v_2(w-k)\ge3\), then \(R(k)\equiv R(w)\equiv4\bmod8\). Even \(k\) also forces even \(v_2(R)\). The only remaining case is \(v_2(w-k)=1\). There the required class \(30\) forces \(R(k)/2\equiv7\bmod8\), which occurs only at \(k\equiv3\bmod16\). At that residue the total norm divided by \(4\) is \(5\bmod8\), a contradiction.

**Native controls.** The previous three-place control \(k=11/(29\cdot37)\) lands in the newly excluded Eisenstein disk at \(7\). In contrast, \(k=1166/(29\cdot37)^2\) has actual local ordinates at \(7,11,29,37\) and square total norm over \(\mathbb Q_2\). Its rational norm is still nonsquare. Thus the \(7\)-adic test distinguishes genuine local phases and leaves a strict local-to-rational gap.

### Compact inline replay

This uses the previously handed-off `rank7_theta_trace_corestriction.py`. It does not factor the resultant.

Run `python3 -B genus2_twists.py`. Root exact source, resultant, and local arithmetic checks passed; independent proof audit pending. Degree-seven chart and Kummer candidate only. Builds on #1949/#1952/#1956.
