# A303656 independent audit · Wave 220

[Scope and dependency graph](scope.json) · [Source map](source-map.json) · [Receipts](receipt-index.json)

**#2052** now has a published pin and its selected-control replay passed. It is the fixed-cell true-label theorem independently audited in Wave 219. Its exact diagonal and positive fraction concern actual two-square labels within the stated fixed cells. It supplies no moment on the original exceptional residual set.

**#2053** passes in its different scope: actual integers, with labels screened only for inert valuation one and with a size budget on CRT certificates. The conditional \(L^2\) statement is uniform in the growing small-prime cells built over a fixed refined physical modulus \(M\). Relative concentration requires the stated lower bound on the pre-existing survivor count \(K\).

## Conditional moments

For one shift, \(g_p=(p-1)/p^2\) is the excluded residue fraction. The union of two bad sets has \(2(p-1)\) residues when their base fibers are different, \(p\) when the base fiber coincides but the omitted point differs, and \(p-1\) when the shifts are equal modulo \(p^2\). The corresponding pair factor divided by \((1-g_p)^2\) is bounded by \(1+b_p\mathbf 1_{p\mid s-t}\), with \(b_p=g_p/(1-g_p)\). The standalone scan checks every gap modulo \(p^2\) at five inert primes.

On an actual progression of modulus \(Q\), products of fresh primes \(d\) are coprime to \(Q\). Exactly \(\rho(d)\) index classes modulo \(d^2\) cause the chosen bad events. The endpoint discrepancy is at most \(\rho(d)\), uniformly in the cell and shifts. For the consecutive Bonferroni cuts \(k,k+1\), \(k=\lfloor T/(10\log Z)\rfloor\), all products are below \(X^{1/8}\) eventually. Since \(\rho(d)\le d\tau(d)\) and \(Q=X^{o(1)}\), the normalized interval error is \(X^{-3/4+o(1)}\). The model truncation gap is at most \(S^{k+1}/(k+1)!\), with \(S=O(\log\log Z)\); Stirling makes this \(O(T^{-100})\). Consequently the single- and pair-product approximations have the claimed uniform absolute error. No residue independence of the finite integer interval is assumed.

For an off-diagonal pair and a product \(m\) of high primes, fixing one shift and the other \(d\)-exponent gives at most one \(c\)-class modulo \(\operatorname{ord}_m(3)\). The bound \(N^2(1/\operatorname{ord}_m(3)+1/H)\) remains valid on any retained subset. With \(B=Y^{2/5}\), short-order primes divide \(\prod_{j\le B}(3^j-1)\), whose log size is \(O(B^2)\); their total weight is \(O(B^2/(Y\log Y))\). Other products have order \(>B\) and at least \(\log_3(m+1)\). Bounding \(b_m\)-mass up to \(R\) by \(O(\sqrt{\log R/\log Y})\), then summing on geometric bands in \(\log m\), gives \(O(1/\sqrt{B\log Y})\) for the remaining order-weighted sum. The \(1/H\) part is paid by the full product through \(Z\). The inert Mertens estimate applies with fixed modulus 4; removing finitely many primes dividing \(M\) and replacing \(1-1/p\) by \(1-g_p\) affect only constant factors. [Williams, Mertens' theorem for arithmetic progressions](https://www.sciencedirect.com/science/article/pii/0022314X74900328)

The diagonal is \(O(KP_Z/P_Y)\), and the mean's uniform error permits centering at \(KP_Z/P_Y\). After dividing by \((NP_Z)^2\), the four terms are bounded by
\[
O\!\left(\frac{\sqrt{\log Y\log Z}}N+
Y^{-1/5}\sqrt{\log Y}+
\frac{\sqrt{\log Y\log Z}}H+T^{-90}\right)=o(1).
\]
For an unconditioned interval or a fixed cell retaining a fixed positive fraction at its forced rows, the corresponding fixed-lower-cutoff moment argument gives positive mass at \(N/\sqrt{\log Z}\). Prime 3 can be treated by a fixed multiplier in that argument, as its order is outside the multiplicative collision sum.

## High rows and height budget

In a width-\(w\) box, three hits on a prime row have a determinant divisible by \(p\), with integer magnitude below \(2\cdot15^{w-1}\). For \(p>3\cdot15^{w-1}\) it is zero. Distinct hits have distinct coordinates because each corresponding power difference is also smaller than \(p\). Three decreasing hits are impossible by the successive-difference ratios. For increasing hits, equality of ratios and the \(3\)- and \(5\)-adic valuations force the next gaps \(b'\ge2\cdot3^{a-1}\), \(a'\ge4\cdot5^{b-1}\). Thus the smaller gap grows at least by the map \(g\mapsto2^g\) and the box has at most \(h(w)\) hits. The independent checker exhausts integer-line shapes through width seven, checks sampled large-prime phase histograms, and verifies local and finite-cell Bonferroni controls.

For the precise analytic cutoff \(Z\), take \(w=1+\lfloor(\log Z-\log3)/\log15\rfloor\), so the determinant threshold is at most \(Z\). The remaining budget allows \(O(T/\log Z)\) high rows. Their total deletion, divided by \(N/\sqrt{\log Z}\), is \(O(T h(w)/(\log Z)^{5/2})=O(h(w)/(\log T)^{1/4})=o(1)\). This is enough to rule out covers **consistent with those integers** on the positive-mass set, and uniformly on a \(1-o(1)\) proportion in each conditioned cell with \(K\ge\kappa NP_Y\). The \(O(A^{-3})\) statement at the earlier cutoff follows from \(O(T h(w)/w^3)\) for \(w\asymp A(T\log^* T)^{1/3}\).

The selected-menu construction has different quantifiers. Unit norm targets at a fresh inert \(p\) have \(p(p+1)\) coordinate lifts modulo \(p^2\), giving removal probability \((p^2-1)/p^3\) for nonzero anchor differences modulo \(p\). The pinned zero and singleton actual-integer controls pass on their eleven distinct active shifts. The pooled-repair size bounds use fixed-modulus prime distribution and the stated height/anchor conditions. [Bennett–Martin–O'Bryant–Rechnitzer](https://arxiv.org/abs/1802.00085)

The budgeted cover uses fresh prime-square rows and \(L=M\prod p^2\le X\). A survivor of its valuation-one tests may still fail at a larger odd valuation or elsewhere, and an actual exception can occur outside the budgeted construction. The low-cell lower tail near \(K/(NP_Y)=0\), the unrestricted Boolean lower tail, and any ppm improvement remain open.

## Replay and inherited scope

Run `python3 -B check.py --full` for the two pinned drafts' four control commands and the independent checker. The #367, #356, #693 and #765–774 priority scopes, protected H91 9/47/e73, and #1529/#1629 records remain unchanged. Literal rank-7 \(C,T\) remain UNKNOWN.
