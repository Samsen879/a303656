Both strict scalers passed at **\(X\ge 2^{125\,000\,000}\)**, below the former \(A_5=.621c>Z\) threshold. The proof uses the actual first-cycle and completed-cycle bounds and includes a certified refund on \(1\,118\,481\) retained conductors.

| Scaler | Strict exception ceiling in \((X,2X]\) | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **51.6073153102527455%** | `516073153102527455` |
| Safe moment | **51.6158409832937872%** | `516158409832937872` |

These bounds hold for every real \(X\) in the half-line, with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). This moves the onset earlier by \(33\,000\,000\) in \(\log_2X\). The stronger physical and safe ceilings of **39.0162281443674266%** and **39.0237074019459976%** still apply from \(2^{158\,000\,000}\). (see the pinned predecessor replay)

### First-cycle estimate and exact refund

For a cyclic prefix of length \(L\) on an orbit of size \(k\), write \(L=mk+r\), \(0\le r<k\). Its squared discrepancy from the uniform orbit law is
\[
D(L,k)=\frac{r(k-r)}{kL^2}.
\]
The bound \(D\le k/(4L^2)\) holds from the very first cycle. It also holds for a padded cyclic prefix, with \(L\) in the denominator replaced by the full padded length. Thus the original short-conductor linear bound and the rank rebates apply without a completion hypothesis. The earlier-path scorer already sets the completion-specific projection credits to zero. (see the pinned predecessor replay)

The two actual cycle states give a sharper bound. Suppose \(k\le d\) and \(L\ge B_0\). On a first cycle, \(D=1/L-1/k\le1/B_0-1/d\). After a completed cycle, with \(u=r/k\),
\[
L D=\frac{u(1-u)}{m+u}\le\frac7{40},
\]
since \(40u^2-33u+7>0\). At the tested onset \(3Z/4<B_0<4Z/5\), where \(B_0\) is the directed lower bound on \(A_5\). Thus either cycle state has \(D\le1/(4B_0)\) for \(d\le Z\).

Choose \(15Z/16\le d\le Z\) with \((d,30)=1\). All \(1\,118\,481\) of these conductors divide \(q_Z\), have weight one, and have no base-5 preperiod. Their old contribution inside \(\Phi\) was \(2d^{-1}\cdot d/(4B_0^2)\) per conductor. Replacing that bound saves at least
\[
\frac{1-B_0/d}{2B_0^2}\ge\frac{11}{150 B_0^2}
\]
per conductor. The replay therefore subtracts \(12303291/(150B_0^2)\) inside \(\Phi\), before the outer operations. The other positive prefix budgets can be frozen at the onset, and the selected bound holds for every larger literal length. This reduced the outward raw prefix row by `8415062816309` ticks at scale \(10^{-18}\).

There is a native first-cycle control in that very band. Directed logarithms give \((L_3,L_5)=(78077556,53296224)\) at \(X_0\). The prime \(p=67108837\) has \(\operatorname{ord}_p5=67108836>L_5\), and its exact base-5 discrepancy is \(1151051/298053962986272\). The mod-\(8\) phase bound needs only \(A_5>2^{25}+16\), since the retained preperiod is at most 16. The mod-\(13\) and mod-\(533\) row bounds use literal phase imbalance on either cycle state. (see the pinned predecessor replay)

### Whole-window payment

I used polynomial degree and Bonferroni depth 900. The original mod-\(p\) survivor factors are unchanged. The auxiliary period logarithm is below \(91\,644\,000\), and the primitive Gaussian cutoff is \(D=2^{17000000}\). The coefficient-weighted denominator-pair estimate gives physical high norm below \(2^{-884998}\). The near-linear Gaussian transfer, the low periodic products, and the positive Bonferroni remainder all fit their reserves. The AP reserve is \(265\). (see the pinned predecessor replay) · (see the pinned predecessor replay)

Both scalers gave outward raw sum \(r=514612001129119706\) at scale \(10^{-18}\). Degree 900 gives mixed-test approximation error at most \(1/2703\), so each ledger paid
\[
\left\lfloor\sqrt{\frac{16r\,10^{18}}{2703^2}}\right\rfloor+2
=1061582866683901
\]
in its signed row. The once-rounded payments were `515934208247931462` safe and `515848951517521045` physical. The full omitted tail stayed `375913635795596043` on the \(10^{-24}\) scale. Both Gaussian endpoints are \(X-\sigma,2X-\sigma\) for the same literal integer shift \(\sigma\), so their floor difference is exactly the original denominator. The earlier transfer covers through \(2^{158\,000\,000}\), where the stronger bounds take over. The inherited AP guard is now the active sufficient condition and requires \(\log_2X_0>124576000\).

### Uniform use of the onset refund

Freeze the directed lower bound B0 at the tested onset. Do not subtract a moving refund from a moving upper envelope. For every later literal length L >= B0, each selected d <= Z has discrepancy at most 1/(4B0): a first-cycle contribution satisfies 1/L - 1/k <= 1/B0 - 1/d < 1/(4B0) because B0 > 3Z/4, and a completed cycle or padded prefix satisfies the independent 7/(40L) bound (padding only reduces the discrepancy). This pointwise constant majorant replaces the selected old constant contribution 1/(2B0^2) after the 2/d weight. Every other prefix term retains its original nonnegative majorant frozen at the onset; the later decreasing inverse-length and transfer terms remain bounded by their onset values. Thus the strictly positive reduction is uniform even when the later ratio B(X)/Z no longer lies between 3/4 and 4/5.
