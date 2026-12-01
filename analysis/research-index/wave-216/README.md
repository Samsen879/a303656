# A303656 independent audit · Wave 216

[Source map](source-map.json) · [Scope and dependency graph](scope.json) · [Receipt index](receipt-index.json)

| PR | Audit result | Exact scope |
|---|---|---|
| #2042 | Full pinned lifted-lock replay, independent coset count, endpoint check, and one literal unlocked control | The fixed \(5301533^2\) minus-trace anchor and the stated 29-block/49-factor family. The broader unlocked joins remain upstream evidence. |
| #2043 | Five-prime progression criterion, quadratic escape, and rational square-coordinate obstruction | The progression answer is for the five named parity gates. The coordinate obstruction concerns two fixed rational functions on a stated fast-growing sequence. |
| #2044 | Independent mod-4 census and exact dyadic rational-place checks | Necessity for the genuine signed septic, with cross-prime restrictions inherited from the scopes at 7 and 47. |
| #2045 | Constant-extension classification, quadratic-cover criterion, nonsplit frozen cover and Gaussian gcd descent | The cover identity is over a function field. It does not provide rational coordinates at a frozen index. |

## Lifted row lock and unlocked control

At the existing five-row positive 465571739 the minus trace is \(L=24911995484622\bmod 5301533^2\), hence \(1791561\bmod 5301533\). With \(w=d^2\), the base test is \(w^2+(L-\sigma)w+S^2=0\bmod p\) for \(\sigma=\pm2\). Direct enumeration of all nonzero squares leaves \(963945,2546025\), both for \(\sigma=-2\). The subgroup of powers of 9 has order 38, so \((z^2)^{38}=w^{38}\) is sufficient and necessary for a body \(z\) to reach \(w\); the quotient fixes the phase modulo 38. Independent multiplicity histograms for the two half-catalogs of 49,152 and 16,384 entries give **23,640** matches. Applying the exact height window gives 90 divisors and 45 reciprocal pairs. Admitting both endpoint exponents \(k=0,22610\) leaves those counts unchanged.

For the minus trace, \(v_p(A)=1\) makes exactly one of the two squared factors vanish modulo \(p^2\). In each of the four placements the remaining unit term fixes the residue of the squared active product. The compiled pinned join gives the two allocations \((0,21723777,2897952),(1,9049849,20992191)\). The complete lock replay matches the upstream receipt byte-for-byte. Among 90 combined entries, 63 have ordinary height and 38 pass both heads and row \(5301533\). The physical row-count histogram is \(28,7,2,0,1,0,0\) for one through seven, and the inert-passing histogram is \(8,2,1,0,1,0,0\). The only inert-passing five-row point is the source 465571739.

Independently decoded the unlocked tag **822513563** from chamber 1, half-addresses 4510143 and 8938777, mask 229 and phase 20559. Its true profile is \(73,29,5501,5301533\), with the two original norms, both heads, all 42 inert gates and height \([1.3857,1.3858)\). The two broader unlocked join counts 904 and 8 and their exhaustions are inherited from the upstream run.

## H91 progression and rational coordinate barrier

In #2043, if the step is coprime to a listed period, every offset visits both roots. If the prime is absent from the step, the second digit ranges freely over either root, giving exact valuation one along a recurring congruence. If the prime divides the step, its locked residue can match at most one of the two distinct lifted projections, so the other root gives recurring failures. Conversely, for offset zero sharing any prime divisor of a row's period avoids both roots, since each projection onto each period factor is nonzero. The resulting alternatives are
\[
2741,32633\mid L,\qquad
(5483\mid L\ \mathrm{or}\ 617\cdot1327\mid L),\qquad
(157\mid L\ \mathrm{or}\ 65267\mid L).
\]
Enumerating the admissible subsets of period factors gives the minimum **76,998,796,081,043**. Direct square tables verify that \(t=489+n^2\) avoids every base root for all five primes. The actual \(n=160\) gives \(t=26089\) with \(W\equiv145\cdot1439\bmod1439^2\), an obstruction outside that panel.

The substitution \(Z=(T-T^{-1})/(2\sqrt{250})\) yields \(10000T^4W=P_8(T)\). At the literal 5483 address the embedding \(\sqrt{250}\mapsto1335\) gives \(T\equiv1932\) and \(P_8'(T)\equiv3084\), so Hensel gives a simple root in \(\mathbb Q_{5483}\). Its minimal factor over \(K\) has a residue field embedding there and hence no \(i\). Adjoining \(N\) preserves this obstruction because the ground field is algebraically closed in its purely transcendental extension. At the associated divisor, cancellation between equally valued squares would require \(i\) in the residue field. The valuation of \(W\) or \(5W\) is odd there, ruling out both rational identities. After clearing denominators, the highest \(T\)-term of any nonzero polynomial in \((N,T)\) eventually dominates at \(T_n\) whenever \(t(n)/\log n\to\infty\). Therefore infinitely many rational-coordinate equalities would force the forbidden identity. This covers the specified fixed formulas, with isolated points and constructions with extra arithmetic parameters still open.

## Literal dyadic denominator and sextic sign

The \(G\)-field is unramified at 2 and its power basis represents integral square roots there. Modulo 2, squaring is a bijection in the squarefree quotient. A separate binary linear inversion of that squaring map reproduces all eight admissible primitive mod-4 residues of degree at most seven: \(X^7-1\) and the seven negatives of squares of nonzero binary polynomials of degree at most three with even coefficient sum. Squaring a lift modulo 4 depends only on its binary reduction. In every residue, \(P(t)\equiv0\bmod4\). The lower-degree residues force \(4\mid D,P'(t)\). For odd \(D\) the monic support would be \(X^7-1\bmod4\), where the two distinct cubic lifts fail the literal ordinate modulo 4. Thus \(4\mid D\).

The two simple dyadic sextic places independently lift from \(16\beta_\infty\equiv-1\bmod8\) and \(\beta_0-t\equiv108\bmod128\). At valuation-three \(D\), the leading term at \(\beta_\infty\) uniquely has valuation \(-25\). At valuation-two \(D\), the scaled odd unit is \(-(D/4+4P_6)\bmod8\). The global denominator norm implies \(D/4\equiv1\bmod4\), leaving only the negative square and \(D/4+4P_6\equiv1\bmod8\). At \(\beta_0\), \(4\mid P'(t)\) and the distance has depth 2, so \(P(\beta_0)\equiv s^2\bmod16\). If \(v_2(s)=1\) the unit after division by 4 would be \(1\bmod4\), incompatible with the negative sign. Hence the #2044 necessity is \(v_2(D)=2\) or \(v_2(D)\ge4\), with the depth-two denominator forcing negative sextic sign and \(16\mid P(t)\).

On the inherited degree-five integral branch at 7, #2015 associates the negative sextic sign with depth 8 at the root near \(t\). On the inherited six-outer-root branch at 47, #2025 forces a positive sign from the linear integral factor, excluding that branch when \(v_2(D)=2\). These intersections preserve their branch hypotheses. A subsequent draft #2046 appeared during this audit and is queued separately.

## Quadratic extensions and fibers

#2045 establishes the root field \(L=K(\sqrt{-11},\sqrt{-44+10\sqrt{-11}},\sqrt{-45+10\sqrt{-11}})\). The three relative norms \(3036,3125,9487500\) are nonsquares in \(K\): none is a rational square or ten times a rational square. They give independent square classes over \(K(\sqrt{-11})\). Any constant class from \(K\) that became one of the three nontrivial classes over that quadratic field would have square norm, a contradiction. Thus \(K(\sqrt{-11})\) is the sole quadratic subfield over \(K\), and \(i\notin L\). For a real quadratic constant extension \(K(\sqrt d)\), the factor valuation can permit a norm only if \(i\in L(\sqrt d)\). This forces the squareclass \(d=11\), and the written identity provides sufficiency. The argument transfers to \(5W\) by the Gaussian norm of \(1+2i\). The specialization-dominance argument also descends any fixed algebraic-coefficient formula producing rational outputs infinitely often to \(K(N,T)\): subtract each conjugate over \(K\) and apply the same eventual nonvanishing.

For a quadratic extension with radicand \(\delta\), expanding each square shows that the cross term requires \((a,b)=u(-d,c)\) when \((c,d)\ne(0,0)\). The constant term gives \(\delta=H/(c^2+d^2)-u^2\), which also proves sufficiency for the nontrivial squareclass represented. Norm descent through any odd-degree extension would imply that the original \(H\) is already a Gaussian norm, since the norm exponent is odd. At a regular fiber with a nonzero radical coefficient, rational coordinates require that the fiber split over \(K\).

For \(Y^2=4Z^2+1\), the identity and squarefree numerator \(T^4+248T^2+1\) check exactly. The value at \(Z=0\) gives an off-orbit control. On the actual frozen orbit \(Z\equiv3\bmod5\), so the radicand is a unit \(2\bmod5\). A rational square is impossible and ten times a rational square has odd 5-adic valuation. Thus no frozen fiber of this cover splits over \(K\). If rational coordinates were obtained from another cover, the Gaussian gcd with \(H\) gives integral coordinates: a split prime dividing the primitive denominator has only one Gaussian side, while inert primes and 2 cannot divide that denominator. The ideal exponents of the gcd therefore give norm \(H\). A separate Euclidean implementation verifies this on 1,166 primitive rational controls. No frozen rational or integer witness is supplied by the cover.

## Replay and retained records

Run `python3 -B check.py` for the seal, pins and receipts and `python3 -B check.py --full` for all eight commands. The full lifted lock uses a C++17 compiler and allocates the compiled join in a temporary directory. SymPy is required for the dyadic source and cover checks.

The historical #367, #356, #693 and #765–774 scopes remain inherited. The #1529 asymptotic caps remain 224.202027299178 ppm overall and 226.886965867679 ppm per fixed mod-216 slice. The #1629 effective overall cap remains 224.202377299180 ppm at \(2^{2^{328}}\). H91 remains at protected 9/47/e73. The true zero rate and literal \(C,T\) remain open.
