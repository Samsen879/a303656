# Closed full-modulus window family for every s=57,...,77

The analytic tail bound and both rational gate implementations give an explicit whole-window bound for each of 21 onsets X≥2^(2^s). The earliest member is strictly below **224.250412942824 ppm** at s=57. This trades a modest widening of the numeric cap for the earlier threshold. It does not match the sharper s=63 or s=64 caps at early starts, change the finite original event, or resolve the pointwise conjecture. At later onsets different family entries are tighter. The full machine-readable table is window-family-receipt.txt.

### Parameter and tail theorem

For \(57\le s\le77\), set
\[
Z=2^{s-2},\qquad
H_3=\lfloor Z^{1/4}\rfloor^2,\qquad
H_5=\lfloor(9Z/100)^{1/4}\rfloor^2.
\]
Keep the full \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) and its original signed projection \(Q_I\). Then
\[
\boxed{\displaystyle B_Q<\frac{21}{10}Z^{-7/9}+\frac{11}{Z}.}
\]

The shape and Euler guards follow uniformly. In this range \(38<\log Z<52\), \(H_3\ge.999\sqrt Z\), \(H_5\ge.299\sqrt Z\), and
\[
K=(167/500)H_3^2+(49/100)H_5^2\le .3781Z.
\]
Thus \(\log Q+230\log2<1.3791Z+230\log2<(\log2)2^{s-1}\). The Euler inflation is below \(.3781Z/[38(Z-1)]<.01\). For the lower log domain, the explicit theta and prime-power bounds apply using \(1/(420\cdot38)+2^{-55}<10^{-4}\) and
\[
1.0001+\frac{51}{50}\bigl(2^{-27}+76\cdot2^{-36}\bigr)<1.001.
\]
The other frozen guards use the actual lower limits \(\log Z\ge32\) for the split and inert Euler coefficients and \(Z\ge3^{31}\) for the low deep-power term. The signed calendar, both preperiod charges and weighted AP reserve all fit. At 5 and 17 the first omitted depth is exactly the first \(j\) with \(p^j>Z\). Its lifted order exceeds \((4/5)Z>\sqrt Z\), so the order LCMs cannot add that missing depth. [Frozen physical-window inputs](https://github.com/Samsen879/a303656/tree/44805280456228a4caa32824da7bd8452514b7ab) · [Explicit theta estimates](https://arxiv.org/pdf/1802.00085)

Two analytic changes make that parameter choice usable.

1. **The \(12/5\) intersection bound already holds at subgroup size \(10^6\).** In the frozen sparse-polynomial proof, write \(m\) for the larger subgroup size, \(m\le h\le m^2\), and \(z=(mh)^{1/3}\). Keep the original floors for \(A=\lfloor.8z\rfloor\), \(M=\lfloor1.6z\rfloor\), and \(B=\lfloor h/A\rfloor\). For \(m\ge10^6\), one has \(z\ge10^4\), \(A\ge.7999z\), \(M\ge1.5999z\), and \(A/h\le.008\). The sparse block still has degree below \(4z^2/3<p\) in the Stepanov range. The degree-per-multiplicity bound divided by \(z\) is at most
   \[
   \frac1{.7999\cdot1.5999}
   +\frac{.8}{1.5999\cdot10^4}
   +\frac{1.6}{.992}<2.4.
   \]
   The complementary Jacobi bound is unchanged. This removes the \(10^9\) subgroup guard without weakening the prime kernel.

2. **The unmarked conditional clock gives an integrable closed bound.** For the actual base-3 clock \(a=\operatorname{ord}_p3\), its full cofactor coefficient is bounded by \(\alpha\log a+\beta\), where
   \[
   \alpha=\frac{891}{3700},\qquad \beta=\frac{21}{10}\alpha+\frac{133}{7400}.
   \]
   To see this, the cofactor layer at \(n\) divides the adjoined LCM \(P_0\operatorname{lcm}_{j\le n}(3^{aj}-1)\). Its log is below \(1.1aS_\varphi(n)\) since \(\log P_0<37000\) and \(a>H_3\). Apply monotonicity of the whole Rosser–Schoenfeld totient expression before using \(2.51/19<.133\). The discrete clock sum uses \(S_\varphi(n)\le n^2\) and \(\sum_{n\ge1}\log n/[n(n+1)]\le1\). This retains the complete mixed cofactor, including powers of 5. [Pinned conditional-clock proof](https://github.com/Samsen879/a303656/tree/75c52451f57643be7a2be85b3c7004308b422262/analysis/r6_s65_whole_window_marked_exponent_clock) · [Rosser–Schoenfeld totient bound](https://doi.org/10.1215/ijm/1255631807)

For the integral, put \(q=.9999Z\,t\). The non-diagonal kernel uses the two actual order quantiles \(m\ge\sqrt{q/A_3}\) and \(h\ge(q/3.91)^{2/3}\), with \(m\ge H_3\) paying the small-\(t\) logarithm. Its integrated rational coefficient is below \(2.082\) at scale \(Z^{-7/9}\). Here \(\int_0^\infty t^{-7/9}/(1+t)\,dt<275/56\), and the extra positive log term uses \(\int_1^\infty t^{-1-7/9}\log t\,dt=81/49\). For the diagonal, split at \(t=1\), using \(H_3H_5\) on the first interval and the two square-root quantiles on the second. Its coefficient is below \(.369\) at scale \(1/Z\). The complete retained-power term contributes less than \(1.317/Z\). Adding the inherited \(9/Z\) baseline gives the stated tail. These bounds are upper estimates for the original joint clock and order measure.



### Universal lower-log guards

Write \(Z=2^{s-2}\), \(L=\log Z\), and \(c=(99/100)\log X\). Then \(38<L<52\), \(Z\ge2^{55}>3^{31}\), and \(c>2Z\). The two theorem inputs with apparent higher log cutoffs reduce as follows.

- **Prime and modulus bounds.** For either reduced class mod 4, the theta error is bounded by \(x/(840\log x)\) throughout \(x\ge Z\). Adding the two classes and prime 2 gives \((1\pm10^{-4})x\) for ordinary theta, using \(1/(420\cdot38)+2^{-55}<10^{-4}\). The prime-power excess at \(Z\) is bounded relative to \(Z\) by \((51/50)(2^{-27}+76\cdot2^{-36})\). This gives \(\psi(Z)<1.001Z\). With \(K=(167/500)H_3^2+(49/100)H_5^2\le.3781Z\), it follows that
  \[
  \log Q+230\log2<1.3791Z+230\log2<\tfrac12\log X.
  \]
  This pays the literal full LCM. The Euler loss \(K/((Z-1)L)\) is below \(1/100\). The inherited split and inert coefficients \(301/500\) and \(761/100\) apply from \(L\ge32\). [Explicit theta theorem](https://arxiv.org/pdf/1802.00085) · [Frozen full-\(Q\) transfer](https://github.com/Samsen879/a303656/tree/44805280456228a4caa32824da7bd8452514b7ab)

- **Complete tail.** For the \(3/p\) component the old Abel endpoint calculation works with \(38\) in place of \(40\). The coefficient for \(1/p\) is bounded by
  \[
  \frac{15}{37}\frac{2^{55}}{2^{55}-1}
  \left(\frac{297}{250}+\frac{86}{125\cdot38}\right)\frac{10003}{10000}<\frac12.
  \]
  The replay retains the larger \(9/Z\) charge. The retained-power estimate uses \(\sqrt Z>40000\) and the explicit \(53/10\) bound on the prime-power sum. The conditional clock uses \(\log P_0<37000\) and \(\log H_3+.1>19\), which suffice for \(1.1aS_\varphi(n)\) and reciprocal-log allowance \(.133\). With \(\alpha=891/3700\) and \(\beta=(21/10)\alpha+133/7400\), the diagonal, retained-power and non-diagonal coefficients are respectively below \(.369,\ 1.317,\ 2.082\). The first two scale as \(1/Z\), and the third as \(Z^{-7/9}\). This proves the exact input \(B_Q<(21/10)Z^{-7/9}+11/Z\). The closed bound only needs the **upper** order-count LCM estimates and the hard order cutoffs \(H_3,H_5\). [Frozen cofactor and order framework](https://github.com/Samsen879/a303656/tree/75c52451f57643be7a2be85b3c7004308b422262/analysis/r6_s65_whole_window_marked_exponent_clock)

- **All residue coordinates.** Since \(q_Z\) contains every integer through 40000, all 216 physical head slices and their frozen chooser inputs are present. On an eligible phase, the norm row mod 8 is \((1,2,2,0,1,2,0,0)\), and the fixed mod-27 valuation is zero or two. On each inert prime power \(p\ge7\), the phase clocks \(9\) and \(5^{18}\) have odd order. Conditioning on those coordinates leaves the full dyadic lift. The exact mod-64 and mod-5 table checks the 7,200 eligible rows from the 36 phases and all target reads mod \(64\) and \(5\). Each row checks every target mod 17. It gives \(\max\tau=1/4\), \(\max\sum_y\tau_y^2=133/1152\), mean \(81/85\), variance allowance \(1109/520200\), and raw contraction \(3788911/4647375\). Its SHA-256 is `a9292e7e587dc620344e9a2554ea4179efb8c42eeb510fa7f2af89a7256f8838`. The output cap is the whole-window aggregate over the original slices. [Frozen phase and marked projection proofs](https://github.com/Samsen879/a303656/tree/2977099a04aeffd9f1fb813377af2a198cb18408/analysis/research-index/wave-286)

- **Finite lengths, errors and endpoints.** Both arguments of the AP theorem are exactly \(X-\sigma,2X-\sigma\), with integer \(\sigma\le X^{.99}/2\). They lie between \(X/2\) and \(2X\); their span is \(X\), and the difference of their floors is exactly \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\). The prefix lengths are \(\lfloor(c-\log4)/\log j\rfloor+1\). At every onset they exceed \(.91c+4\) and \(.621c+4\), respectively. This pays both cycling losses, gives \(b/(a-3)<137/200\), and preserves \((a-3)/b>35/24\). The weighted AP period is \(680m_0\), with \(\operatorname{bitlen}(2\cdot680m_0)=25820\) and \(2^{s-13}>4\cdot60011+400\). The terminal normalization uses the complete \(W_I\). The replay checks \(\Phi<1/16\) and charges \(10(1+10^{-18})2^{-220}(t^{-2}+t^{-1})\). For larger \(X\) the fixed signed band upper bounds can be retained. The raw inequalities extend because \(M_H>(891/1850-89/375)\log Z>9\), \(cM_H'<891/1850\), and the other positive \(c^{-1},c^{-2}\) terms decrease. This preserves both endpoint charges and the original integer denominator.



## Independent reproduction

Run `python3 constants.py` and `python3 window_family.py`. The independent rational constants use explicit power checks and upper allowances, and both scalar ledgers reproduce all 21 cap entries without using the producer's integrated clock grid. For the diagonal t≥1 log term one may use the elementary upper integral `∫(log t)/t² dt=1`; for the non-diagonal full beta integral use π/sin(2π/9) < 275/56 as checked by the rational sine bound. Both actual shifted endpoints and the floor denominator are retained through the existing verified marked transport in [Wave 290](https://github.com/Samsen879/a303656/tree/bc486b9d620781115ccc39e96f6920cae086ff28/analysis/research-index/wave-290).
