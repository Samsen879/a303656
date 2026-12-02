# A303656 theorem index Wave 75

Anchor #787 at 473ee6116de5a6f738705f4bf840788e89ad7e40. Fixed heads, paths and Git blob IDs are in [source-map.json](source-map.json). Theorem scope and Git comparisons are in [scope.json](scope.json).

## #1315 Conditional means, local kernels and actual variance

**Normalization.** On an actual fixed child of mod 216 cell 11, choose the two even-exponent families so that the label avoids the fixed target residue modulo 7. The positive quotient \(m=(n-s)/9\) is a unit modulo 168, with \(m\equiv5\bmod24\). The fixed-modulus asymptotic per unit residue allowed by mod 4 gives a quotient-cell multiplier \((4,168)/(2,168)\cdot(1+1/3)(1+1/7)=64/21\) on the Landau–Ramanujan constant \(K\). Quotient window length \(X/9\), progression step \(168\), and the actual target count \(X/1512+O(1)\) agree. The finite shifts \(s=O(\sqrt X)\) do not change the asymptotic at either endpoint. With two families of \(J=\lfloor\log X/(12\log3)\rfloor\) labels, \(T_X/\sqrt{\log X}\) has mean tending to \(\mu=32K/(63\log3)\). The #1309 nonunit peeling justifies each further *fixed* quotient class. [Gorodetsky, §1A and (2.5)](https://arxiv.org/pdf/2111.12662)

**Kernels and tower.** Put \(a_p=1+1/p\) and \(\beta_p(z)=a_p\,1_{v_p(z)\text{ even}}\). Its Haar mean is 1. When \(h\) is a unit the two odd-valuation failure events are disjoint, each of probability \(1/(p+1)\). For \(p\mid h\), in the class \(p\mid z\) dividing by \(p\) turns both \(\beta\) values into their complements relative to \(a_p\). Thus \(K_p(h)=(1-p^{-2})+K_p(h/p)/p\), giving \((1-p^{-2})\sum_{r\le v_p(h)}p^{-r}\), with the geometric sum at \(h=0\). At depth \(e\), the local factor on the zero residue is 1 for even \(e\) and \(1/p\) for odd \(e\). Averaging the infinite kernel on the difference fibre adds the last term \(p^{-e-2}1_{p^e\mid h}\) to the sum truncated at \(r=e\). The same averaging is the convolution of the two local conditional factors. Increasing depth uses the tower identity and adjoining a prime uses Haar mean 1. The full label has a single common exponent \(i\) across primes. The pair uses two independent copies of that whole label.

**All prime powers.** For \(b\) supported on inert \(p\ge11\), fixing one full label and the other family's \(d\) gives at most one class modulo \(\operatorname{ord}_b(3^6)\) for the other exponent. If the order is at most \(2^u\), then \(b\) divides \(\prod_{r\le2^u}(3^{6r}-1)\) with its actual multiplicities. The log of this integer is \(O(4^u)\). To bound the product of inert reciprocal factors on its prime divisors, split those primes at the log of the integer. Fixed mod 4 Mertens gives the small-prime part \(O(\sqrt{u+1})\); the total reciprocals above the split are bounded by the log budget. Allowing the entire geometric series at each prime still gives the same upper bound. Dyadic order summation with \(2^{-u}\) is finite. [Languasco–Zaccagnini](https://www.sciencedirect.com/science/article/pii/S0022314X07000443)

Consequently the bounded-in-\(L^2\) conditional-mean martingale converges almost surely and in \(L^2\), with terminal energy
\[
 \mathbb EF_\infty^2
 =\mu^2\prod_{p\in\mathcal P}(1-p^{-2})
       \sum_{b:\,p\mid b\Rightarrow p\in\mathcal P}\frac{\Pr(b\mid s-s')}{b}.
\]
Dominated convergence for the finite prime energies follows from the order majorant. An omitted prime bigger than \(Y\) forces order \(\gg\log Y\), giving omitted-prime energy at most \(O(\sqrt{\log\log Y}/\log Y)\). For the fixed set \(p\le Y\), each finite-depth kernel differs from the infinite kernel by \(O(p^{-e})\). Telescoping the product, using \(0\le K_{p,e},K_p\le1+1/p\), yields the stated \(O(\sqrt{\log Y}\sum_{p\le Y}p^{-e})\) bound. The squared martingale error equals the difference of energies. Exact finite replays cover the published shared-order depth-one gap \(1/168021\) and an additional strict increase \(8792/12012275\) after raising the 11-adic cutoff from one to two with the 19-adic cutoff one. Prime powers can change the joint energy.

**Actual count.** In a compatible fixed refinement \(\mathcal C\) with \(\mu_\mathcal C>0\), use a prime \(p\nmid Q_\mathcal C\) with \(p\equiv11,19\bmod20\). Both summands of every label are nonzero squares modulo this inert prime, so the label is nonzero. The true limiting mean on \(n=0\bmod p\) is therefore \((1+1/p)\mu_\mathcal C\). The actual test \(p1_{n\equiv0}-1\) has limiting norm squared \(p-1\) and inner product \(\mu_\mathcal C/p\); a finite set of distinct such tests becomes orthogonal by real CRT. Projection and then a supremum give the stated positive liminf bound on actual variance. The corresponding cylinder means of \(F_\infty\) grow unboundedly by imposing zero at finitely many such primes, so the conditional limit is nondegenerate and essentially unbounded.

For each fixed \(j\), actual-window projection subtracts the energy of the conditional mean, which tends to \(\mathbb EF_j^2\). Therefore the iterated residual is \(\limsup_X\mathbb E U_X^2-\mathbb E F_\infty^2\), with \(U_X=T_X/\sqrt{\log X}\). The true pair correlation has not been evaluated. The fixed-class positive variance and conditional martingale convergence give neither vanishing residual nor convergence of the actual count.

## #1312 Eleven designated charts

Fixed index 14, \(j=9\), K5(7), twist 1, \(x_0=1\), \(\alpha=(1,47,9,0)\). The atlas maps original roots modulo \(11^{16}\) to the physical key \(v\bmod11^4\). The independent atlas entry rebuilt all eleven distinct mod-121 classes, so cross-chart duplicates cannot contribute. The first and second ordinary constituents come from #1257 and #1278, respectively; #1258 fixes the first zero address and #1293 fixes the eleven zero images. Frozen receipt/manifest checks cover the nine later ordinary charts and the previous source pipeline.

| Scope | Ordinary keys | Zero keys | Reached | Ambient |
| --- | ---: | ---: | ---: | ---: |
| Ten complete charts | 133,100 | 13,310 | 146,410 | 146,410 |
| Seventh chart (index 6) | 13,288 | 1,241 | 14,529 | 14,641 |
| Eleven charts | 146,388 | 14,551 | 160,939 | 161,051 |

The seventh chart's 22 ordinary and 90 zero holes are disjoint as literal five-coordinate keys. They all reduce to the seventh mod-121 class. The zero set was reconstructed independently from the five bounded digit columns and the frozen zero center, and it agrees exactly with the #1293 digest. The combined digest is bb7a8da6be490f481cce2a35a993d751506edd61577394788094b8af35766cf9. The original-root tally \(341\cdot11^{39}\) is a separate quantity. Each chart has 20 ordinary addresses with weight \(11^{16}\) and one zero address with weight \(11^{17}\), then the same \(11^{23}\) factor for each.

The live merged replay selected charts 0, 1 and 6 and passed in 331.91 seconds. The live eleven-chart index passed separately in 52.58 seconds. Its original-evaluator checks are per address (21 representatives per chart); its CLI logs two sentinel representatives per chart. Other eight merged key lists were not regenerated in Wave 75. Their coverage is supported by frozen constituent evidence, the full atlas index and the published merged ledger. Representative raw evaluations and parameter-image proofs have distinct roles. This scope gives no all-chart \(11^{17}\) conclusion, no classification of the entire \(j=9\) parent, and no integer Gram decision.

## Local replay and inherited bounds

Run `python3 -I -S -B check.py` for the offline checks. Add `--rerun-charts` to rerun the full index and the selected original chart commands. The offline checker and [receipt-index.json](receipt-index.json) distinguish executed CLI runs, frozen constituents and analytical derivations. No earlier artifacts were edited. Original priority evidence for #367, #356, #693 and #765–774 is inherited. Current #1185 upper bounds remain \(224883775765992/10^{18}\) overall and \(227576280560369/10^{18}\) on every fixed mod-216 slice.
