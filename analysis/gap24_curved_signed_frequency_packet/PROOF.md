# A curved cutoff for the original signed gap-24 packet

Use the hypotheses of #3006. In particular, \(H=CX^{2/3}\), \(v=X^\beta\) with fixed \(0<\beta<1/87\), \(L=1+\log X\), and the two native phases are treated separately for every real \(X/3\le Z\le X\). For \(1<T\le X^{1/12}\), keep the reduced frequencies \(k/(bD)\), with \(b\mid108\), eligible squarefree split \(D\ge1\), \(k\ne0\), and
\[
k^2D\le T^2,\qquad k^4\le T^2D.
\]
Then the sum of the absolute values of the individual original signed complex coefficients in this packet, over both signs and all twelve \(b\), is
\[
O_C\!\left(X^{7/12}T L^{30}+X^{1/3}T L^4\right).
\]
The estimate holds for the sharp and original smoothed endpoint differences in each phase, with \(X^\eta\le B\le H\) and fixed \(0<\eta<2/3\) when smoothing.

## Proof

For fixed \(D\) the exact integer cutoff is
\[
K_D=\left\lfloor\min(T/\sqrt D,\sqrt T\,D^{1/4})\right\rfloor.
\]
An empty numerator set contributes zero. Every nonempty set has \(D\le T^2\), and the original divisor support also forces \(D\le v^{29}\). In particular all logarithms of the supported denominators are \(O(L)\). At \(D=1\) the upper limit is \(\lfloor\sqrt T\rfloor\). All selected frequencies satisfy \(0<|k|/(bD)\le T\le X^{1/12}\).

Apply the per-mode bounds in #3006, §3, and the average \(\sum_{1\le k\le K_D}G(k)\ll K_D\) from #3000, eq. (6). With the actual frequency bounded by \(|k|/D\), this gives the same upper sum as #3000, eq. (11), now for every fixed \(b\) and including \(D=1\):
\[
X^{7/12}L^{14}\sum_D\tau_{16}(D)\left(\frac{K_D}{\sqrt D}+\frac{K_D^2}{D^{3/2}}\right)
+ L^4\sum_D\tau_4(D)\left(X^{1/6}\frac{K_D}{D}+X^{1/3}\frac{K_D^2}{D^2}\right)
\]
up to a constant. Here \(\tau_r\) is the \(r\)-fold divisor function. On squarefree \(D\) the weights are \(16^{\omega(D)}\) and \(4^{\omega(D)}\), with weight one at \(D=1\). The per-mode bound is applied only to reduced frequencies. Once applied, dropping reducedness in the positive \(G(k)\) and unweighted sums is valid. Both signs add a constant factor. Section 3 of #3006 has uniform constants in \(b\mid108\), so taking the finite union adds at most another factor twelve.

The first curved condition gives \(K_D/\sqrt D\le T/D\), and the second gives \(K_D^2/D^{3/2}\le T/D\). They likewise give \(K_D/D\le T/D^{3/2}\) and \(K_D^2/D^2\le T/D^{3/2}\), respectively. Now
\[
\sum_{D\le Y}\tau_{16}(D)/D\le (1+\log Y)^{16},\qquad
\sum_{D\ge1}\tau_4(D)/D^{3/2}=\zeta(3/2)^4.
\]
The first inequality follows by dropping the product constraint in the harmonic tuple sum. Taking \(Y=\min(T^2,v^{29})\) proves the claimed bound, since \(X^{1/6}\le X^{1/3}\).

At \(T=X^{1/12}/L^{32}\), the two terms are \(X^{2/3}L^{-2}\) and \(X^{5/12}L^{-28}\). Their ratios to \(H/\log v\) are \(O_C(L^{-1})\) and \(O_C(X^{-1/4}L^{-27})\), respectively. This is a strict logarithmic saving for every fixed permitted \(\beta\). The physical window is still the closed upper disk minus the closed lower disk. Any literal endpoint atom remains a single full-sum charge under #3006. The unselected signed remainder and the pointwise Boolean lower bound remain open here.

## Comparison of the cutoffs

For \(D\asymp X^d\) and \(|k|\asymp X^u\), strict inequalities \(d+2u<1/6\) and \(4u-d<1/6\) imply membership in the chosen log-shrunk curve for all sufficiently large \(X\), subject to genuine support.

| \((d,u)\) | \(d+2u\) | \(4u-d\) | Excluded by the advertised numerator rectangle | Excluded by the advertised frequency rectangle |
|---|---:|---:|---|---|
| \((1/8,1/80)\) | \(3/20\) | \(-3/40\) | \(D>X^{1/12}\) | \(D>X^{1/20}\) |
| \((1/40,1/25)\) | \(21/200\) | \(27/200\) | \(|k|>X^{1/30}\) | \(|k|/(bD)\to\infty\) for any fixed \(b\) |

These are realizable exponent pairs for permitted parameters. For example take \(\beta=1/90\). For the first choose 12 distinct split primes in \([X^{1/96}/2,X^{1/96}]\), and for the second choose three in \([X^{1/120}/2,X^{1/120}]\). All lie in the original first bin \((v^{1/2},v]\), and their products occur with nonzero divisor coefficient in the even truncation of #2276. For the respective \(u\), take \(k=7^{\lfloor u\log X/\log 7\rfloor}\), coprime to every \(bD\). Fixed-size prime choices in these intervals follow from the fixed-modulus prime number theorem. [Theorem 5.10](https://kskedlaya.org/ant/chapter-5.html) The realizations use this permitted \(\beta\). The estimate itself holds for every permitted \(\beta\) with its own support.

The two specific advertised rectangles of #3000 and #3006 are eventually contained, including integer floors. For \(|k|\le X^{1/30},D\le X^{1/12}\), the two constrained quantities \(k^2D\) and \(k^4/D\) are at most \(X^{3/20}\) and \(X^{2/15}\). For \(|k|\le bD,D\le X^{1/20}\), both are at most \(108^4 X^{3/20}\). These power margins absorb \(L^{64}\).

For \(b=1,|k|=1\) the new cutoff is exactly \(D\le X^{1/6}/L^{64}\), with the same support as the advertised special packet of #2995. Its dedicated estimate at that cutoff is sharper by a log on the dominant bound, \(O_C(X^{2/3}L^{-3})\). Moreover #2995's general bound already pays \(D\le X^{1/6}/L^{62}\) for these numerators, with dominant bound \(O_C(X^{2/3}L^{-2})\). This logs-only edge reaches beyond the chosen curve. For an actual supported example at \(\beta=1/90\), use 12 primes in \([X^{11/1000}/2,X^{11/1000}]\) and seven in \([R/2,R]\) with \(R=X^{13/2625}/L^{62/7}\). The two groups lie in the first and second Brun bins respectively and within their even truncation counts. The product is comparable to \(X^{1/6}/L^{62}\) from below and eventually exceeds \(X^{1/6}/L^{64}\).

There is also a prior frequency packet extending outside the curve. In #3006 (B), take \(\Lambda=1\), \(Y=X^{1/18}/L^{21}\). The dominant bound is \(O_C(X^{2/3}L^{-5/2})\). For \(b=1\), an eligible \(D\asymp Y\) from below and \(k=D-1\) satisfy that packet. They eventually violate \(k^2D\le T^2\), since \(D^3\asymp X^{1/6}/L^{63}\). For the same \(\beta=1/90\) one can take six distinct primes in \([S/2,S]\), \(S=X^{1/108}/L^{21/6}\), all in the first bin. Thus the curved packet enlarges the two advertised power rectangles while earlier log-edge estimates retain other modes.

## Immutable inputs

- [#3000, eqs. (6), (9)–(11)](https://github.com/Samsen879/a303656/blob/a3983935d4ea6410f339b8fdf30ee6ced1f5c912/analysis/gap24_varying_reduced_numerator_packet/PROOF.md), proof SHA-256 `77264227c9329a4e74d894a15e4d10297cccd49471730bacaa29b321fa80d1ab`.
- [#3006, §3](https://github.com/Samsen879/a303656/blob/931c412fc923108e1ea9810c5c46a1b39ee40d56/analysis/gap24_fixed_base_conductor_packets/PROOF.md), proof SHA-256 `1a758f165e1f303b96a1fc613026b8a3480cfb136b2e85a2a891c8251b783bfa`.
- [#2995, bound (A)](https://github.com/Samsen879/a303656/blob/662d5ef29cc97e7508f94fc05f5f4d2734faf74a/analysis/gap24_squarefree_denominator_packet/PROOF.md), proof SHA-256 `87c41f9f5ef0e8611a46dc84d09ff1f529984b7da45557e25a4872fe48d7c7a8`.
- [#2276, original Brun bins and divisor support](https://github.com/Samsen879/a303656/tree/e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb), staged O4_round4_proof.md SHA-256 `826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775`.

The accompanying standard-library verifier checks the exact floors and the exponent and bin arithmetic. The analytic estimate follows from the proof above.

