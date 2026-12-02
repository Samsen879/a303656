Both strict scalers passed at **\(X\ge 2^{79\,000\,000}\)**. For every real \(X\) in that half-line, the A303656 exception fraction in \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Scaler | Ceiling | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **93.8166541670047639%** | `938166541670047639` |
| Safe moment | **93.8276768130129418%** | `938276768130129418` |

This advances the onset by \(19\,000\,000\) in \(\log_2 X\) relative to the 98-million candidate. The later candidate has the tighter ceiling. This extension uses its heat-kernel AP proof as an input. The full \(Q,Q_I\), complete tail `375913635795596043` at scale \(10^{-24}\), and all Gaussian prime powers are carried through.

### Endpoint envelope below \(c=Z\)

Let \(Z=2^{26}\) and \(c=.99\log X\). The inherited smooth-term monotonicity argument requires \(c>Z/2\). Its derivative bound at this \(Z\) follows from
\[
\frac{891}{1850}(2-18)+\frac{89}{375}\,18<0,\qquad \log Z>18.
\]
The repeated-label diagonal also remains valid at \(c\ge Z/2\). Evaluating its decreasing envelope at \(2^{25}\) gives
\[
\left(1+\frac{20\cdot37^2}{9\cdot2^{25}}\right)
\left(32+\frac{240}{2^{25}}\right)\frac{50}{27(157/50)^2}
<\frac{61}{10}<7.
\]
The separate mod-8 cyclic guard \(A_5=.621c>2^{25}+16\) still holds. At the new onset, the literal base-3 and base-5 lengths are **49,345,015** and **33,683,213**. (see pinned antecedents) · (see pinned antecedents)

For the new prefix payment, partition the actual odd conductors coprime to 30 at \(\tfrac12Z,\tfrac58Z,\tfrac34Z,\tfrac78Z,\tfrac{15}{16}Z,Z\). Each divides \(q_Z\), has weight 1, and is a unit conductor for both axes. Let \(A\) be a frozen directed lower length for an axis. For every later literal length \(L\ge A\), its squared discrepancy is bounded by
\[
\min\left\{\frac{d}{4A^2},
       \max\left((1/A-1/d)_+,\frac7{40A}\right)\right\}.
\]
The second bound uses \(D=1/L-1/k\) on the first cycle and \(LD\le7/40\) after a complete cycle. Thus, on a band \(d/Z\in[l,u]\), if \(A/Z\in[\alpha,\beta]\) and \(2\alpha>u\), the saving after weighting by \(2/d\) is at least
\[
\frac1{A^2}\max\left(0,\min\left\{\frac12,\,
       \frac{(2\alpha/u-1)^2}{2},\,\frac12-\frac{7\beta}{20l}\right\}\right).
\]
The exact band counts are `(2236961, 2236963, 2236962, 1118481, 1118481)`. With directed ratios \((147/200,92/125)\) for base 3 and \((501/1000,251/500)\) for base 5, the deduction inside \(\Phi\) is
\[
\frac{425307290921}{500000 A_3^2}
+\frac{42428424785203}{87500000 A_5^2}.
\]
The selected payments are frozen at these onset bounds. The high-conductor rank terms use their existing linear envelopes, which hold at every prefix length, and the mod-8 rebate is disjoint. The prime \(67108837\) gives a literal first-cycle control at the new onset. Its base-5 order is \(67108836\), and its discrepancy is \(33425623/2260441217170068\), larger than \(7/(40A_5)\).

### Signed products along residue progressions

The shorter window also needs a replacement for the earlier \(qDT\) bound on a periodic signed test times the low Gaussian profile. Let \(F\) have period \(q\mid Q\) and supremum \(B\), and let \(G_{\le D}\) be either Gaussian profile restricted to primitive denominators \(d\le D\). Each primitive coefficient is at most \(2/d\). On each residue progression modulo \(q\), a frequency \(a/d\) has reduced denominator \(b=d/(d,q)\).

If \(b=1\), the frequency is constant on each progression and the exact residue-count error is at most \(Bq/N_X\) per frequency. If \(b>1\), the modular mean vanishes. The geometric-sum bound is \(1/(2\|aq/d\|)\) per progression, and the map \(a\mapsto aq/d\bmod1\) has fibers of size at most \((d,q)\). Summing with the bound \(2/d\) therefore gives
\[
\boxed{\displaystyle
\left|\mathcal A_{N_X}(F G_{\le D})-\mathbb E_Q(F G_{\le D})\right|
 \le \frac{2Bq\,\tau(Q)}{N_X}(2+\log D).}
\]
The same inequality with \(D=Q\) holds for the full profile. The strict replay uses the low-profile version and pays the high norm separately, as before. With \(D=2^{15600000}\), the factor \(D\) in the previous bound is replaced by \(2+\log D<2^{24}\). (see pinned antecedents)

As an exact endpoint control, I used \(X=401/4\), \(q=21\), the literal \(4\times3\) label rectangle, and \(F(n)=\mathbf1_{21\mid n}\). For the Gaussian primitive blocks at \(7,49\), the modular and physical means were \((-1/196,-3/560)\) and \((0,-1/8400)\), respectively. The count is \(N_X=100\) and the two occurrences of shift \(28\) both contribute. This exercises both branches of the progression bound.

The signed replay uses degree and Bonferroni cutoff 260. The auxiliary period has log bound `63484000`, the modular remainder is below \(2^{-303}\), and the AP guard has 10,245 bits of reserve. Both shifted endpoints use the same integer \(\sigma\), so \(\lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor=N_X\) exactly. The once-rounded payments were `938052566545123008` safe and `937942340085041229` physical. The raw sum was `932782450269480194`, giving a mixed charge of `4933878068580176` ticks. The strict run exited zero.
