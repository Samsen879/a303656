# A303656 independent audit · Wave 207

| PR | Verified result | Scope |
|---|---|---|
| [#1983](https://github.com/Samsen879/a303656/pull/1983) | Four exact three-row witnesses across three physical profiles, plus two positive two-row controls. | Original-height \(D=1\) chart. Each row belongs to its own literal target. |
| [#1984](https://github.com/Samsen879/a303656/pull/1984) | The split full word forces a square sextic norm. The literal 7-adic ordinate test forbids that square norm. | Every rational \(k\) in the irreducible original degree-seven binomial chart for the designated class. |
| [#1987](https://github.com/Samsen879/a303656/pull/1987) | The same obstruction excludes both freely varying 7-integral deformations. The general odd-support norm rule has an explicit coprimality hypothesis. | Irreducible \(X^7+7a(X-t)+7b(X-t)^2-k\) with \(a,b\in\mathbb Q\cap\mathbb Z_7\), \(k\in\mathbb Q\). |
| [#1989](https://github.com/Samsen879/a303656/pull/1989) | Every anchored square requires \(2^{78}b^4(\log n)^3>n\). Both the fixed \(10^{49}\) and growing \(n^{43/200}\) exclusion cutoffs passed. | Frozen H91 orbit, reduced anchored slopes. The unanchored problem remains open. |

## #1983 · Literal three-row witnesses

A separate decoder uses mixed-radix place weights on the pinned factor stock. It constructs the actual \(a,d\), verifies \(a\mid A\) and \(d\mid S\), and derives \(U\) from the four squares before checking the norm identities in both coordinates. It independently checks \(25+B^2<25+U^2\le2(25+B^2)\), heads \(U\bmod64=27\), \(U\bmod3=2\), all 49 physical reads modulo prime squares and all 42 inert reads. All six integers are distinct. The receipt includes digest fingerprints of the full target, divisors and norm coordinates.

| \(U\bmod 2^{32}\) | Exact physical rows |
|---:|---|
| 480404379 | 73, 53, 5301533 |
| 1038762907 | 29, 53, 5301533 |
| 4291840475 | 29, 53, 956353 |
| 4155156891 | 29, 53, 956353 |

The two-row controls have tags 3882827227 and 2839633499. The latter matches the **full** integer fingerprint from Wave 204. The source and independent audit certify the supplied factor addresses. Discovery-join completeness, a four-row witness, a unified six-row witness and any implication for fixed Xi lie outside this certificate.

## #1984 and #1987 · Split word, exact norm, and all depths at 7

For a monic squarefree rational support \(S\) of degree \(r\) coprime to \(H\), the monic transformed support is \(z^r S(t+A_0/z)/S(t)\). At a sextic branch root its ratio to the target coordinate is \(z_\beta^{r-1}S(\beta)/S(t)\). A nonsquare ratio in \(K(i)\) would give a sign-changing automorphism fixing \(K(i)\), then a Frobenius class in its normal closure. At a place with that Frobenius, the prime in \(K\) has residue degree one, the rational prime splits in \(\mathbb Q(i)\), and the relevant word coordinate is nonsquare. Chebotarev retains positive density after excluding the finite bad set for that **fixed support**. [Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=7)

A square in \(K(i)\) that lies in \(K\) is a square or its negative in \(K\), and both have square norms since \([K:\mathbb Q]=6\). The norm of \(z_\beta\) is \(A_0^6J_6/J(0)\); \(J_6\) is a square, the sign in interchanging the polynomials in the resultant is even, and \(S(t)^6\) is a square. Thus the resultant squareclass is \([J(0)]^{r-1}\). The argument uses the full word at all good split primes. The finite eight-prime screen in #1982 does not furnish that conclusion by itself.

**Coprimality bridge for both chart statements.** State explicitly that \(G\) is irreducible over \(\mathbb Q\): its factor degrees are \(8,19\) modulo 2 and \(10,17\) modulo 5, so the possible degrees of proper rational monic factors are disjoint. The sextic \(J\) is irreducible modulo 73. These facts make each irreducible septic support coprime to all factors of \(H\). The factor degrees were already tested by #1987; a separate Frobenius-gcd calculation verifies them here. The general norm rule keeps the coprimality hypothesis.

For negative \(v_7(k)\), the monic local support has only negative-valuation roots, including in the deformed chart. The leading unit \(-J_6\) is nonsquare in at least one odd-residue-degree component, which exists because the total degree is odd. For integral \(k\), the reductions of all roots are \(k\bmod7\). At 0, 5 and 6 the ordinate is a nonsquare unit in an odd-degree component. At 1, 3 and 4 the sextic residues are 6, 5 and 5, so an exact rational square norm is impossible. At the collision residue 2 the binomial support has the totally ramified degree-seven branch at depth one, or a degree-six cyclotomic component once the \(7^2\) congruence holds. In the latter case the normalized seventh-power map on \(1+7\mathbb Z_7\) has unit derivative after dividing the output increment by 49, so the required seventh root exists at every deeper depth.

For the deformations, the shifted cubic coefficient is \(35t^4\), of valuation one. The first index of valuation one, counting the constant when applicable, is \(j\in\{0,1,2,3\}\). That index is the unique minimizer of \(v_7(c_j)/(7-j)\); the rightmost Newton segment has length \(7-j\) and slope \(-1/(7-j)\). Any component containing such a root has ramification index divisible by \(7-j\), and there are exactly \(7-j\) roots on that segment. They therefore occupy one totally ramified component with residue field \(\mathbb F_7\). The independent fixture covers all 49 deformation coefficient pairs modulo 7 under three constant classes, giving the exact 147 controls.

The literal translated constant of \(G\) has valuation **2**, its derivative reduces to 5, and \(J\) has coefficient valuations \((16,8,8,5,0,0,0)\) with fourth coefficient reducing to 5. These certify strict dominance of the indicated terms, leaving \(H(t+d)/d^6=-25\bmod7\) on every ramified branch. Both exclusions close their stated charts. The original class \(T\) and integer \(C\) remain open in general.

## #1989 · Effective growing anchored denominator

The scalar norm equation gives \(\alpha=X+2c|\nu|\sqrt D\) of norm \(N=J^2-4PQ\). The discriminant identity gives \(N\ne0\): \(A>B\) and the rational root condition for \(C^2-4P=0\) would make the stated integer discriminant a square. The exact approximation \(\alpha-4Pw=4P/w+2J-N/\alpha\) gives the upper error claimed in the source. Under the hypothesized small denominator, \(b\le n^{1/4}\), the cases \(D=1\) and \(D=10\) are directly excluded by the two integer factors of \(N\) or by the nonzero norm of \(\alpha-4Pw\). In the latter case the trace difference is \(2J\), and the product of the two conjugate error bounds is \(<2^{106}b^{16}/w<1\).

For other \(D\), the class number formula and the trivial one-period character-sum bound give \(R\le\sqrt D(\log(4D)+2)\). For the latter bound, sum the first period harmonically, then use partial summation and absolute tail partial sums at most the period. Taking a power of exponent at most three puts the unit in \(1+2\mathcal O_D\), and an additional square if needed guarantees norm one in \(\mathbb Z[\sqrt D]\). The resulting unit satisfies \(\log\epsilon<2^{15}b^2(1+\log b)\). [Real quadratic class number formula, equation (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

With \(1\le\beta<\epsilon\), the reduction \(\alpha=\beta\epsilon^k\) preserves integrality and the norm. The conjugate \(\bar\beta=N/\beta\) bounds the absolute logarithmic height without an \(n\) term. In the distinct real quadratic compositum, the modified heights are covered by \(100,2^{16}b^2(1+\log b),2^{17}b^2(1+\log b)\); the exponent bound is \(k<100n\). Equality of the two real factors in \(\Lambda+1\) would force \(4P\lambda^n\) to lie in the intersection of two distinct quadratic fields, so \(\Lambda\ne0\). The independent integer comparison bounds the Matveev coefficient by \(2^{84}\). Since \(1+\log b\le(\log n)/3\) and \(1+\log(100n)\le2\log n\), the proposed small denominator would give \(\log|\Lambda|>-16n\), against the direct \(\log|\Lambda|<-24n\). [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

The exact cutoff comparisons at \(n=E\) and decreasing ratios \((\log n)^3/n\), \((\log n)^3/n^{7/50}\) extend both denominator exclusions to every later frozen height. The independent finite replay recomputes both split 79-adic controls directly. Those controls check the anchored input and its local admissibility; the effective bound follows from the proof.

## Sealed replay

    python3 -I -B check.py --full

SymPy 1.14.0 was used for the two native polynomial replays and the independent Frobenius checks. The manifest pins every input and raw receipt; genuine Git comparisons, proof edges and comparison references are stored separately. The protected H91 9/47/e73 regression was run. Historical #367, #356, #693 and #765–774 scopes and #1529/#1629 records carry forward. The prior #1966 gap-tail and endpoint estimates are still pending.
