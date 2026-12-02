The base-5 phase condition can be weakened while keeping both phase payments unchanged. With the existing 24400-cut modulus, both strict scalers replayed at the earlier onset **\(X\ge 2^{584\,240\,000}\)**.

| Scaler | Strict exception ceiling in \((X,2X]\) |
|---|---:|
| Physical moment | **10.8713694269877228%** |
| Safe moment | **10.8749336011003550%** |

The denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\) for every real \(X\) in the half-line. This advances the onset by \(55{,}760{,}000\) in \(\log_2 X\) and gives a looser ceiling than the one already certified from \(2^{640\,000\,000}\). I replayed both scalers with strict assertions and inherited the exact 24400-cut modulus receipt.  · 

### The phase guard

Write \(c=.99\log X\), \(A_3=.91c\), \(A_5=.621c\). The literal lengths are \(L_j=\lfloor(c-\log4)/\log j\rfloor+1\) and satisfy \(L_j\ge A_j\) throughout the range. In the directed phase inequality, a projection with axis support sizes \(u,v\) and maximum sum fiber \(f\) adds \(f\sigma_5\) and \(f\sigma_3\) to the two coefficients. For a cyclic segment of length \(\ell_j\) and \(u\) phases, the squared phase imbalance is
\[
\sigma_3=\frac{r(u-r)}{u\ell_3^2},
\qquad r=\ell_3\bmod u.
\]
If the segment is padded with the uniform orbit law with weight \(1-\ell_3/L_3\), the denominator becomes \(uL_3^2\). This also gives zero imbalance when the transient exhausts the prefix. The base-5 formula uses \(v\) in place of \(u\).

The actual \((u,v,f)\) at \(8,13,533\) are \((2,2,1),(3,4,2),(24,20,5)\). Thus the largest coefficient errors on the two axes are \(30/\ell_3^2\) and \(25/\ell_5^2\), or the corresponding expressions with \(L_j\) when padded. The retained preperiods are at most \(16,11\). The single condition
\[
\boxed{A_5>5\cdot2^{25}+16}
\]
therefore suffices. It gives \(\ell_5>5\cdot2^{25}\) and \(\ell_3>6\cdot2^{25}\), using \(A_3/A_5=910/621\). Both coefficient errors are at most the original \(2^{-50}\).

The separate phase-mass terms also keep their original payments. For retained \(8\mid d\), \(\ell_j\ge A_j/2\) gives squared rounding cost at most \(4/A_5^2\) per conductor. That branch has reciprocal mass below \(S/2\). For the padded smooth branch, the squared cost on \(13\mid d\) is at most
\[
\frac{61}{24A_5^2}+\frac{150}{A_5^4}<\frac4{A_5^2}.
\]
The full smooth Euler mass on that branch is at most \(T/13\). This preserves the payments \(\sqrt{2S}/A_5\) and \(\sqrt{4T/13}/A_5\), and both directed coefficients. The separate nonunit base-5 transient still uses the full \(\min(v_5(d),L_5)\) term and the base-3 bound \(1/24401+1/A_3\). The early scaler also continues to withdraw the old completed-cycle projection credit.  · 

At the new point, directed rationals give
\[
\frac{311209928168139}{1250000}\le A_5
 \le\frac{77802594287319}{312500}<2^{28}.
\]
The new phase guard alone passes at integer \(\log_2 X_0=393702158\) using the lower bound \(0.693147\) for \(\log 2\). The former directed check required \(629923392\). The remaining certified scale now comes from the **signed lattice period**. The existing bound \(\log_2(680Q_I)<292119629\), with a 325-bit margin for the signed error below \(2^{-300}\), gives a sufficient \(\log_2 X_0=584239908\) for that step. This is a bound on the present certificate’s requirement.

### Complex lattice transfer and the integer denominator

For each residue \(a\bmod q\), apply the lattice count to the two closed disks at \(X-\sigma\) and \(2X-\sigma\), and subtract. The resulting real error \(E_a\), after averaging the literal labels, satisfies
\[
|E_a|\le (11\sqrt X+4q)J_q(a),
\]
before division by \(\pi X\). For any complex periodic \(F\), \(\left|\sum_aF(a)E_a\right|\le\sum_a|F(a)||E_a|\). Thus, if \(q\le\sqrt X\),
\[
\left|\frac1X\sum_{X<n\le2X}Y_X(n)F(n)
        -\mathbb E_q[J_qF]\right|
 \le \frac{5q}{\sqrt X}\mathbb E_q[J_q|F|].
\]
The complex tests \(W(n)e(an/d)\) in the raw conductor split therefore incur the same constant. Their periodic main terms agree at full \(Q\) by exact projection of each Gaussian coset and each label. 

Put \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\). With \(X=\lfloor X\rfloor+\xi\), one has \(N_X-X=\lfloor2\xi\rfloor-\xi\), so \(|N_X-X|\le1/2\). Changing to \(N_X\) multiplies the error above by \(X/N_X\) and adds at most \(\mathbb E_q[J_q|F|]/(2N_X)\). Every integer shift preserves the exact difference of floors. The periodic square uses the separate residue-count error \(Q/X\).

At the new onset the four base-two error exponents for the raw low modes, raw high modes, periodic square and signed lattice are bounded by
\[
(-182094154,\ -4999927,\ -199311918,\ -346).
\]
These use the frozen \(D=2^{60000000}\), the same full \(Q\) and \(Q_I\), and all primitive denominators, including prime powers. The AP reserve is \(287290\). The transfers and normalization fit inside the old allowance. On the early interval the raw physical norm uses the same finite bound through \(X=2^{769856518}\). From that point the stronger 24400-cut bound applies. The signed payment uses the endpoint-valid band bounds, which can be frozen without requiring the actual prefix discrepancy to decrease.

As a finite complex control, I used \(X=443/4,\ q=8\) and the original \(4\times3\) exponent rectangle. The shift \(28\) occurs twice. With the complex test in the replay below, the physical and modular raw sums are respectively \(-8+988i\) and \(-16+176i\). Here \(N_X=111\), and the correction from \(X\) to \(N_X\) is nonzero.



Reproduce with `python3 -I -B a303656-stage-L20-ranked/replay_short_phase.py . full hex`, using the pinned #2623 modulus receipt and #2625 complete conductor split.
