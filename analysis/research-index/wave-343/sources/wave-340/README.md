# A303656 independent theorem-index audit, Wave 340

| Exact draft head | Audited result | Scope |
| --- | --- | --- |
| [#2731](https://github.com/Samsen879/a303656/tree/33dc1a6a421b50aa3298c1a5dc0db30b1ccc1549) | Paired full fixed-U D=13 low-s qp3 j=15 replay | 74 signed windows, including five inherited empty windows. 69 newly closed. 966 intervals remain in the inherited ledger. |
| [#2732](https://github.com/Samsen879/a303656/tree/add1ab4ca63213c4be5663031ad4aecd1a2631d5) | Ordinary labeled second moment of order \(X(\log X)^4\), with an explicit positive support bound | The convergent limit is for the weighted divisor mean. Natural density, density one, and pointwise positivity remain open here. |
| [#2729](https://github.com/Samsen879/a303656/tree/d9f43a3e98cc2c739b57e07470c77275b783e2c7) | Fresh-gate predictor residual has squared norm \(<54/10^9\) and payment \(<1/9500\) before doubling | Frozen finite range \(2^{290000000}\le X\le2^{293000000}\). Predictor pairing, low-history pairing and the complete signed ledger are open. |

Frozen research main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Wave 339 publication on #787 was reported at CAS head `aeca3037ea72059c066ad4f220f6ca4acf5082ff`, tree `5701babc02389b0f07e7cdfba555eb28ffe77fdf`, with 913 paths read back by the maintainer. This audit separately byte-checked the published README Git blob `13f20de5aecc003eff01e25d91c569ad3c883cbd`. The preceding portable local seal is `f5aaea20b96c6c0498b6ba14168de1ae913bc1d1`. Index priority chains #367, #356, #693 and #765–774 and the existing onset frontier are retained.

## #2731 · Native finite closure and portable replay

The box is the original positive-R, negative-L, high-t branch with fixed U, receiver 1694572635 and blocks 34 and 36 outside k. Set \(F=qp_3\). Every legal \(s\) is drawn from the finite known inventory, with \(s\le1588372\). Because \(Fs<E_L\) and \(F B^3>E_U\), the remaining nontrivial factor \(u\) has one or two residual prime factors with multiplicity, using the previously certified lower bound \(B=296728550909\). Thus singleton orders and pairwise gcd orders give necessary conditions. Tight height floors remain part of each rule. The six-rule candidate union covers the 27 necessary rules, and both implementations use the same literal membership test at the terminal points.

I rebuilt both C++17 programs, including the GMP-linked reference engine, and ran the full signed evaluator from the nested immutable archives. The two implementations compare actual integer lists and products before hashing. The reference uses forward CRT and direct products, and the compressed path uses the six-rule height-band receipt, disjoint mask segments, reverse CRT and packed scans. For each exact-mask atom the intersection product multiplies every superset atom. The union is the disjoint sum of least-selected-bit categories, and multiplying their factors uses no modular division. Nonunits are therefore legal input to this algebra.

All 74 closed endpoint progressions and the sieve and ledger quantities were checked in the paired run. The separate Python audit derives both physical endpoints and the neighboring excluded progression addresses for every window, rechecks the inherited 17/19 counts and computes terminal totals from the exact masks. The original panel includes the valuation-stripped 17 condition and both nonzero unit lifts at 41 squared. The paired checker reruns the positive 1694572635 and 337744603 anchors, including the original norms, orientation, ordinary height, 49 marked valuations and 42 inert reads.

| Stage | Paired result |
| --- | ---: |
| Original signed windows | 74 |
| Inherited empty windows rechecked | 5 |
| After 17/19 | 9,293,707,339 |
| After 7/11/13 | 2,673,913,830 |
| Distinct terminal signed addresses | 119,222 |
| Terminal six-rule memberships | 121,487 |
| Nonunit window products / actual residual divisors | 0 / 0 |

The actual overlap control gives gcd \(55432752090077377\) against \(R_{\rm stock}/q\), with both original signed radicands positive nonsquares. I reconstructed that divisor and evaluated the intersection independently by direct multiplication. A unit gcd of the whole window product with the literal stock precludes an actual \(u>1\) dividing the stock in that window. There are \(1035-69=966\) unresolved intervals in the preceding qp3 ledger. The deterministic paired receipt SHA-256 is `e33733037f95633f0af3f04b532d2ad1d9ff7bc9bac681ff2aa5a2c5cf013f62`. The timing and memory measurements describe this executor, with the early setup time and each evaluation kept separate. [Proof](sources/2731/PROOF.md) · [Replay](receipts/2731.txt)

## #2732 · Ordinary second moment

Let \(N_X\) count original exponent labels \(s=3^c+5^d\le X\), \(Q_m\) count ordered pairs congruent modulo \(m\), and \(E\) count ordered pairs with equal numerical shifts. The exact distinct-shift divisor mean has numerator \(\sum_{m\le X}(Q_m-E)/m\). The shift 28 has two labels, both retained. Writing \(m=3^jq\), fixing the other full label and one exponent \(d\) leaves a single class modulo \(\operatorname{ord}_q3\) or none. This gives \(Q_m\le N_X^2/\operatorname{ord}_q3+N_X(\lfloor\log_5X\rfloor+1)\), including \(q=1\). The proof never separates the order clocks of \(q\) into independent target probabilities.

For a finite order cutoff \(U\), the eligible \(q\) divide \(\prod_{i\le U}(3^i-1)\). The Euler product split at \(y=\max(2,\log P_U)\), the zeta integral for small primes and the product-size count of large divisors give reciprocal mass at most \(e^6(1+2\log(U+1))^3\). Dyadic order integration gives \(1118e^6\) for \(\sum1/(q\operatorname{ord}_q3)\). Summing through the \(3\)-powers and charging the prefix errors gives \(1{,}300{,}000N_X^2\) for the divisor-factor numerator.

For the limit, below \(\sqrt{\log X}\) the eventual cycles give total variation \(O(m/\log X)\). Between that cutoff and \(\exp(6\log X/\log\log X)\), the convergent order sum and the explicit harmonic prefix error pay the tail. The remaining divisors are controlled uniformly by \(\tau(h)\le\exp(3\log X/\log\log X)\) for \(1\le h\le X\) and large \(X\). The fixed-modulus masses are exact joint sums, with \(\kappa_3=1/2,\ \kappa_7=31/216,\ \kappa_{21}=2/27\), so even the smallest example rejects the primewise product.

For the witness correlation, writing the vector difference as \(g(a,b)\) with primitive direction gives a sum-vector line of integer step \((-b,a)\). The \(8q_0\) directions on max-coordinate shell \(q_0\) and at most \(3\sqrt X/q_0\) choices on each line give the distinct-shift bound \(24X\sigma_{-1}(|s-t|)\). For equal shifts the harmonic sum over \(q_0\) gives \(X(28+12\log X)\), with every repeated shift paid. Including both gives \(\sum_{n\le X}a(n)^2\le32{,}000{,}000 XN_X^2\). The interior exponent rectangle gives \(\sum_{n\le X}a(n)\ge(7/240)XN_X\). Hence for each real \(X\ge5\), at least \(49X/1{,}843{,}200{,}000{,}000\) positive integers up to \(X\) are represented. The same inequalities give the lower second-moment order. The standard-library replay, separate enumeration and exact finite controls were run. #2717 is an antecedent for the ordinary witness convention. This proof derives the weaker first-moment inequality it needs directly. [Proof](sources/2732/PROOF.md) · [Replay](receipts/2732.txt)

## #2729 · Orthogonal residual under frozen allowances

After fixing the original low target history and the chosen phase, the fresh target residues are uniform product CRT coordinates. Conditional expectation of the full modular Gaussian test integrates the unused prime-power digits. In the product orthogonal expansion each test component supported on a gate set \(D\) is charged \(|D|\) times by summing the single-anchor centerings. Ordering the fresh primes and taking martingale increments assigns it once to its final gate.

The predictor leaves the actual future total survivor mass inside the hinge and only replaces the mass in the current anchor residue by its conditional mean. The centered difference is a martingale increment. Conditional Jensen and the hinge Lipschitz constant bound its square by \(\gamma^2/p\) times the sum of future anchor-residue variances. The ordered-label expansion includes repeated shifts. For the surviving pair kernel, dropping noncolliding factors in \(K/c^2\) gives \(K-c^2\le c\sum_{r:\,\mathrm{collision}}1/r\). Every pair of distinct fresh primes is then charged once. The unmasked actual-phase atom bound uses the larger of the two shared-order LCMs. #2725 derives the frozen \(300/(49H)\) bound by applying the real masks before averaging and using the inherited inverse moment. The resulting \(H\) reads actual orders of 9 and \(5^{18}\).

With \(Z=2^{26}\), the frozen reciprocal mass is \(<1/50\). Inert \(9\)-orders are odd. The group of order \(a\) has reciprocal mass at most \(11a/(90Z)\) by the product of primes dividing \(9^a-1\). At an odd prime-power LCM \(\ell^e\), the ordered divisor-pair mass of \(ab\) is \(\ell^{2e}+2\ell^e\sum_{h<e}\ell^h\). The resulting odd Euler expansion is \(<3t^3\). Layer integration with the total unordered mass ceiling gives the asserted squared residual bound. I checked the cubed comparison with \(54/10^9\) and its product with the frozen \(0.204\) norm-square bound. The latter is an inherited modular transfer and raw allowance from #2646, with the \(2^{-1200}\) reserve. It is used on its original real interval.

The separate residue-counter reconstruction at \(X=457/4\) gives mixed anchor overcount \(-2074/322382025\), predictor error square \(29768/975106125\), and variance proxy \(3721/3491250\). Both copies of 28 and the shifted endpoints are present, with original integer denominator 114. The physical transfer still uses both endpoints \(X-\sigma,2X-\sigma\) and \(\lfloor2X\rfloor-\lfloor X\rfloor\). This audit supplies the residual only. The existing best-onset table remains unchanged. [Proof](sources/2729/PROOF.md) · [Antecedent](sources/2725/PROOF.md) · [Independent replay](receipts/independent.txt)

## Portable verification

Run `python3 -IB verify_bundle.py` for the manifest, Git blobs, dependency edges, archives, certificate scopes and preserved frontier. Add `--run` for the Python checkers and `--d13` for the paired native replay. The latter uses Linux, C++17 and GMP development headers and writes only to temporary storage. Its deterministic receipt must match byte for byte. The pinned antecedents are context and proof inputs to this audit. No GitHub changes were made.
