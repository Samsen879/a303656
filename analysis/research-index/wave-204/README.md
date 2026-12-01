# A303656 independent audit · Wave 204

| PR | Verified result | Open boundary |
|---|---|---|
| [#1971](https://github.com/Samsen879/a303656/pull/1971) | Three genuine integer $D=1$ ordinary-height targets pass row 956353 and all six inert tests. One also passes 29. The published direction-interval sentence needs a reciprocal-orientation correction. | Existence of a six- or seven-row target remains open. The formal seven-row CRT class still needs an exact divisor in the height window. |
| [#1970](https://github.com/Samsen879/a303656/pull/1970) | No joint degree-seven ordinate with the required Kummer words has sextic odd-valuation support inside the eleven listed primes. The sole surviving class, 173, fails at 2 at every depth. | Larger supports, points on the individual twists, and original $T$. |
| [#1968](https://github.com/Samsen879/a303656/pull/1968) | Refinements give exactly $2^c$ assignments on any finite set with $c$ complete good-prime addresses. The frozen primes 3041 and 4561 share one address and admit opposite local signs. | The signs of a putative integer square and any inference beyond this Fourier family. |
| [#1967](https://github.com/Samsen879/a303656/pull/1967) | The eight-block Hermite carry works with $N=240$. A genuine anchored square requires $m_{\rm good}b^2>2^{n/40}$, where the mismatches cover the entire extended assignment. | Free assignments by prime ideal within an individual block, and larger exception budgets. |

## #1971 · Exact coordinate reconstruction

The independent replay reads the pinned stock construction, then uses explicit mixed-radix place weights to reconstruct both divisor addresses in each reciprocal pair. It checks $as=A$, $dt=S$, $x=(s-a)/2$, $y=(t-d)/2$, $U=B+2(x^2+y^2)$, and the two Gaussian products in the original exponent rows $184756$ and $45220$. It checks $B<U$, $U^2\le2B^2+25$, both heads, all 49 physical reads modulo the respective prime squares, and all 42 inert reads. SHA-256 fingerprints of the exact signed coordinates, norm coordinates and $U$ are in the receipt. Each $U$ has 146416 bits. All three share minus address 163183587.

| $U\bmod 2^{32}$ | Listed plus address | Reciprocal plus address | Physical rows |
|---:|---:|---:|---|
| 2839633499 | 4463031434 | 4427975541 | 29, 956353 |
| 2841152091 | 4606292282 | 4284714693 | 956353 |
| 3613405787 | 4498303778 | 4392703197 | 956353 |

The full original shelf replay produced 40 projected pairs for 956353, zero for 5301533, 28 in-height pairs and 14 distinct targets. Its rational log filter is outward. If $a^2+s^2+d^2+t^2\le2V$, each coordinate is at most `isqrt(2*V)`, giving the complementary lower bound used for each divisor. The positive atanh series and its geometric remainder enclose the logs, and floor/ceiling and branch pruning retain every feasible shelf address. These counts concern the fixed 23/18-block stocks. The original replay also checks the separate $D=13$ five-row endpoint.

**Direction-interval correction.** The source asserts a singleton upper-height interval using the first entry in each reciprocal pair. For each of the three **listed** plus addresses the integer interval from $U\le V$ is actually $\{1,2\}$. For each reciprocal address it is $\{1\}$. The calculation solves $L D^2-2VD+Q\le0$, where $L=a^2+d^2$ and $Q=s^2+t^2$. The no-lift conclusion follows with one additional step. For $D=2$, the equation $4U=4L+Q$ is impossible for integer $U$ because $s$ is even and $t$ is odd, hence $Q\equiv1\pmod4$. The first independent receipt preserves the assertion failure that located the orientation mismatch.

For the formal lift, $d=3^{4421}z$. Independent checks verify both heads, all seven physical rows and all six inert gates, plus equality of the genuine reads at 29 and 956353. Indeed $T_S(d')-T_S(d)$ factors into the two unit-denominator factors in the source. Simplicity makes the direct and reciprocal roots disjoint modulo $p$, so equality of $T_S$ modulo $p^j$ is exactly the four signed branches. The displayed CRT representative fails $d\mid S$. The condition on an actual representative is still open.

## #1970 · Joint local catalogue

The finite norm calculation runs against the literal $J,G$ and the exact norm factors. An odd $R_h$-valuation at a prime must be paired with one of $L_h,M_h$. Both of those factors are units at denominator primes, so the independent checker scans precisely the common **integral** residues as a second implementation of the polynomial gcd. It computes the off-linear residue characters by multiplication determinants rather than exponentiating in the extension field. It also enumerates the 173 lifts modulo $173^2$ and confirms a square local ordinate of odd sextic valuation at $k=20902$.

For the two-simple-root test, below the separation $d$, both distances have the same valuation and their normalized units agree. At and above even $d$, the requirement of odd valuation on the designated factor and even total valuation cannot hold. Below even $d\ge2$, choose depth one and the normalized product has the unit character. For odd $d$, choose odd depth strictly beyond $d$ near one root and choose the free unit character. This covers every depth of that disk under the stated unit assumptions.

At 13 in the exceptional disk $k\equiv1$, the off-linear characters of the normalized dominant $G$-term away from the tie are unchanged, since the extra factor is a rational unit or a sixth power in each quadratic residue field. At the tie $v_{13}(k-1)=2$, only slopes 3 and 9 pass. The linear $G$ then has valuation 2 and $J(X-t)$ valuation 1, with $t-X$ a unit, so the ordinate valuation is odd. The prior 7 disk and the 43 veto are pinned. The four-character filter on $\{2,3,5,173\}$ leaves 173. At 2, its class is 5. An even denominator gives the other factors' class 7. An odd denominator reduces to an integral $k$ with $M(k)\equiv1\pmod8$. Class 5 then requires even $v_2(w-k)$. Exact residue controls cover depths 0 and 2 by odd sextic valuation, depth 4 by unit 7, and all depths at least 6 by unit 3. At the last depths the input is already fixed modulo 32.

## #1968 / #1967 · Address and carry

The quadratic field has conductor 40. Reduction to the coprime residue characteristic preserves distinct cyclotomic factors, so the order and, when applicable, the orientation distinguish all blocks. The power map at any $N\mid 10n$ sends $r$ to $d=r/\gcd(r,10n/N)$. If $40\mid d$, the exponent on the old primitive 40th root is a unit modulo 40, so it induces a single permutation of orientations. Taking $N=10n$ realizes the complete partition. On the frozen pair, a separate scalar modular computation verifies exact order 760, the excluded $t$-classes, both opposite local signs at $t=0$, and equality of block labels for all 760 power residues. The least correction modulus on that pair is 3041.

For the carry, $J(\zeta)=N\epsilon$ and $D'(\zeta)\zeta=N$ imply $Q(\zeta)=N^2\epsilon$ and $Q'(\zeta)=0$. The independent check gets the six carries from exact-order subtraction for Ramanujan sums. At a good ideal with $e=v(D(u))$, the original square gives $(HY)^2\equiv G^2\bmod\mathfrak p^{2e}$. If $e>2v(H)$, one factor has valuation $2v(H)$ and the other at least $2e-2v(H)$. If $e\le2v(H)$, both terms already have valuation at least $e$. Multiplication by $H^2$ thus works in both cases. Count mismatches on the eight marked blocks **and** on the other blocks after extending the assignment, for example by $+1$.

The centered Laurent polynomial has coefficient mass at most $72N^3H^4m^2$ by submultiplicativity and $|A-B|\le H^2$, below the stated 128 allowance. Both embeddings bound the quotient by the square of the centered divisor. After squaring, the coefficient bound $2^{90}N^6m^4b^8$ follows using $H^2<2^{15}b^2$. The anchored polynomial has simple nonzero roots, so it cannot be a Laurent square. The nonzero integral norm of the leading coefficient supplies the reciprocal coefficient bound used in Cauchy's root bound. The bad norm part is bounded by $36000n^2$ using the initial valuations $1,1,0$ and the Pell binomial valuation increment at 2, 3 and 5. The resulting logarithmic comparison reduces to $n/120>181+12\cdot8+8\cdot16+16\log_2 n$, already strict at $2^{20}$ and increasing in margin thereafter.

## Bundle and replay

`source-map.json` records Git blob identities. `scope.json` keeps proof inputs, fixed inputs, comparison references and actual Git comparisons separate. The prior #367, #356, #693 and #765–774 scopes and #1529/#1629 records are carried forward. The frozen H91 9/47/e73 regression was rerun. Original C/T and the true global zero rate remain open.

Run `python3 -I -B check.py` for the seal, or `python3 -I -B check.py --full` for the six successful commands. Their raw streams, exit codes, exact commands and wall times are preserved. The first diagnostic assertion failure is hash-checked with its original raw streams. Stream comparisons require byte equality.
