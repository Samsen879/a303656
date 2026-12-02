# A303656 independent audit · Wave 206

| PR | Verified result | Scope |
|---|---|---|
| [#1981](https://github.com/Samsen879/a303656/pull/1981) | For anchor \((172,181,24244)\), 216 Pell representatives give zero integer crossings in 432 orientation sums. | Inclusive frozen interval \(0\le t\le10^{100}\), for this anchor only. |
| [#1979](https://github.com/Samsen879/a303656/pull/1979) | \(O(B^{55/194})\) distinct reduced \(k\) of projective height at most \(B\) can satisfy the full ordinate test. | Growing good-prime panel in the degree-seven chart. No finite exclusion cutoff or global Kummer decision. |
| [#1982](https://github.com/Samsen879/a303656/pull/1982) | Full words force denominator divisor \(12{,}658{,}413{,}841\), with the two stated unit alternatives at 73 and 97. | Eight supplied primes and the designated target word in the original degree-seven binomial chart. The simultaneous panel control fails at 11. |
| [#1978](https://github.com/Samsen879/a303656/pull/1978) | Scoped exact-residue exchanges add none of the five third rows. The refined 21-block catalogue contains only the original reciprocal pair. | Fixed \(D=1\) minus divisor, both exact \(p^2\) reads, order and size conditions for the general exchange, and a separately enumerated finite catalogue. |

## #1981 · Complete finite certificate

Taking the scalar norm gives an integer root \(\nu\) of the literal quadratic in \(T=\lambda^n+\lambda^{-n}\). Completing the square yields \(X^2-D\nu^2=N\) with \(D=294454900555\) and \(N=61631268920033516934134736384\). The enumerated Pell unit has norm one and real part of bit length 41,079. Any positive solution has content \(g\) with \(g^2\mid N\). A unit translation and, when necessary, conjugation put the primitive representative in \([\sqrt m,\sqrt{m\epsilon}]\) for \(m=N/g^2\). The coarse denominator bound in the source covers this interval. A zero second coordinate would make \(N\) a square. Primitivity and \(x^2-Dy^2=m\) make \(y\) a unit modulo \(m\); the reconstructed numerator \((x-zy)/m\) is coprime to \(y\). Its distance to the quadratic irrational is \(1/[y(x+y\sqrt D)]<1/(2y^2)\) for the literal \(D\), so Legendre's convergent criterion applies.

The independent script builds the modular roots with prime-power square roots and CRT idempotents. It maintains the actual numerators and checks the Pell identity for every candidate. It gives all 432 roots and the same 216 representatives, with digest:

    a5973bf2e8ee833c8e17d41fe1e87232e6ce2770220319590d283317e719f79c

The source's \(n=0\) positive norm control is outside the frozen orbit. It belongs to the representative cover. For \(n>40\), the bounded difference of \(\alpha_n\) from \(16D\lambda^n\), together with \(\lambda>2^{50}\), makes the log error smaller than \(10^{-400}\). The independent enclosure uses integer square roots and positive atanh series with directed integer arithmetic, avoiding the source's Decimal path. Range reduction keeps the atanh argument at most \(1/3\) and the final geometric remainder fits inside five working-grid units. The slope and the intercept are rounded outwards on the \(10^{240}\) grid; \(t\ge0\) preserves those directions. The lower floor offset \(-1\) keeps equality at an integer endpoint. The independent count swaps the roles of integers and heights by summing staircase thresholds, and agrees with explicit sums on signed small inputs. Both orientations of every representative return zero, including both endpoint heights \(0\) and \(10^{100}\). No inference is made about larger \(t\) or a different anchor.

## #1979 · Projective sieve and error

For good primes, \(P(x^7)\) is squarefree because \(p\nmid7\), \(P\) is squarefree modulo \(p\) and \(P(0)\ne0\). Products from disjoint Frobenius blocks are therefore squarefree and every nonempty product is nonconstant. The residue-field norm transfers square characters, so the full component tests admit indicator expansion followed by the Weil bound. The degrees are bounded by 238 independently of \(p\). At \(p\equiv1\bmod7\), subtraction of the seventh-power character sum from the complete sum leaves \(O(\sqrt p)\) on non-seventh powers, where the algebra is a single degree-seven field. This verifies each \(\nu_c\), including \(55/128\) at \(c=1\). Adding \(0,\infty\) and at most 34 norm zeros preserves the same uniform error. The exact resultant-based fixtures also checked 37, where \(P(0)=0\bmod37\). That prime illustrates the local distinction and is excluded from the asymptotic.

Two reduced distinct fractions give a nonzero determinant bounded by \(2B^2\). Counting ordered collisions gives \(n(n-1)L\ge n^2 S(Q)-n\Theta(Q)\) for \(L=\log(2B^2)\). The reciprocal-count error is \(O(p^{-3/2})\) for sufficiently large good \(p\), and its log-weighted sum converges. Fixed-modulus prime Mertens gives \(S(Q)=(388/55)\log Q+O(1)\). Choosing a sufficiently large fixed prefactor in \(Q=c_0 B^{55/194}\) makes \(S(Q)-L\ge1\), hence the stated upper count. This is a bound on *distinct rational parameters*. A finite set of nonempty local disks still allows infinitely many rational parameters by weak approximation. A fresh valuation-one condition makes the polynomial Eisenstein without constraining those disks. The proof supplies neither a height cutoff nor an ordinate for these CRT parameters.

## #1982 · Exact words and the prime distinction

The designated word is the branch-coordinate class from #1944. The reversed Laurent substitution \(d=A_0/z\) yields the monic degree-33 odd model. Its degree and squarefreeness were checked at all eight primes, including 37, which fails the different sieve-good condition of #1979. The independent replay uses resultants to obtain residue-field characters, keeping multiplicity at \(k=0\); seven coincident points have the same word as one. A degree drop contributes a point at the odd model's infinity, the base point of the divisor class. At a finite branch factor the removed factor is replaced at its own coordinate by \(h/q\) in the square class; the derivative expression differs by a square or inverse, with the same character. The nonzero square-unit conditions at the two matched residues give lifting throughout their disks.

| Prime | Integral residues surviving the ordinate residue screen | Integral residues also matching the word |
|---:|---:|---|
| 29 | 14 | none |
| 37 | 5 | none |
| 41 | 8 | none |
| 53 | 7 | none |
| 61 | 16 | none |
| 73 | 13 | 1 |
| 89 | 22 | none |
| 97 | 13 | 48 |

For a denominator phase all roots have negative valuation. After extracting \(X^{34}\), the leading factor \(-J_6\) is a square unit at each of the eight primes by the independent test, and the remaining principal unit is square. The support specializes sevenfold at \(z=0\), preserving the designated odd-multiplicity word. The exact forced divisor is \(29\cdot37\cdot41\cdot53\cdot61\cdot89\). The supplied simultaneous control is Eisenstein at 2 and fails the ordinate test at 11, where \(H(2)\equiv6\bmod11\). The panel characterizes these eight local tests. The global class remains open.

## #1978 · Exact reciprocal exchange

Both preserved primes have four signed reciprocal roots for the full read modulo \(p^2\), giving 16 CRT addresses modulo \(K\). The third row forces \(U\equiv\pm1\bmod p\), since at least one of its prescribed exponents has \(3^e\equiv1\bmod p\). Solving for \(d\) therefore amounts to the two square-root tests on \(d\pm S/d\) used for the finite menus. Each moved prime belongs to its prime-to-index cyclotomic order block, with the repeated prime 17 checked separately at order 16. The possible gcd values \(g\) of the orders are all among the indexed divisors of 139536 with 2-adic valuation four. The individual moved primes are \(1\bmod g\), which gives \(u,v\equiv1\bmod g\).

Orient \(u/v>1\). For the combined modulus \(M=Kp\), write \((u-v)/g=c\), and let \(R\) denote \(c/v\bmod M\). Then \((Rv-c)/(Mv)\) is reduced with denominator \(v\), and its distance from \(R/M\) is \(c/(Mv)<1/(2v^2)\) by the size hypothesis. This makes the relevant convergent enumeration exhaustive. Reflection handles the opposite orientation. The upper-height quadratic supplies the exact divisor interval, and the odd original head cuts the admissible powers of 3. Each projected count is over the branches in order \(73,1181,5501,53,5301533\): \(579,1164,1248,606,625\). The full pinned replay also checks the 606,168 entries in the 21-block projected shelf. Independently, the CRT roots give all 16 exact reads, the proposed numerator shares only the genuine order-816 factor 6529 with the receiving side, and the formal 53 control fails exact divisibility. Larger exchanges outside the enumerated catalogue and altered exact reads are open. The separate \(D=13\) endpoint remains accepted.

## Sealed replay

Run:

    python3 -I -B check.py --full

The scripts for the full-word and independent resultant checks require SymPy. The recorded runtime used version 1.14.0. Source-map SHA identities and raw streams are sealed, and all seven replay comparisons use byte equality. The source map records the predecessor blobs. The scope index separately records mathematical proof inputs, byte inputs, comparisons, and actual Git ancestry. The earlier #1966 uniform gap tail and both endpoint estimates remain pending from Wave 205.

The historical #367, #356, #693, #765–774 scopes, #1529/#1629 records, and the protected H91 9/47/e73 are unchanged. Original \(C/T\) and the true global zero rate remain open.
