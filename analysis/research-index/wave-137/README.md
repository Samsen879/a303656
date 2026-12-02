# A303656 independent audit · Wave 137

## #1661 · Original-exponent five-row witness

**Verified.** Independent Möbius products reconstruct the actual divisors and complementary quotients. For the positive fixture the integer exchange removes \(7\) from the minus divisor and takes \(97\) from the plus complement. Both divisions are exact before any modular test. Using the primitive direction \((3,-2)\), exact Gaussian arithmetic gives integral vertices, the two increments \(A,B\), and the two original Gaussian norms \(n-H,n-h_2\). The target satisfies strict \(H<n<2H\), \(U\equiv2\bmod3\), and \(U\equiv27\bmod64\).

The witness \(U\bmod2^{32}=174009051\) passes the five complete Fano rows \(73,1181,29,5501,53\). Its residues \(U\bmod p^2\) in that order are \(4965,183054,523,20243681,531\). All 42 actual inert checks pass at \(7,11,19,23,31,101399\). The full seven-prime witness remains open, with rows \(956353,5301533\) absent here.

The separately reconstructed countercontrol \(U\bmod2^{32}=2682968731\) has the same two true norms, strict height and five complete Fano rows. The third label residual is \(460\bmod23^2\), giving exact \(v_{23}=1\); its other five inert tests pass on all labels. The positive and negative modular panels are logged in full. [Pinned #1661 proof and checker](https://github.com/Samsen879/a303656/tree/5c78cde0401c96f1b3f6fa46f32fbff97b11752b/analysis/analysis/native-gaussian-five-fano-rows)

### Fixed #1654 minus divisor and all primitive directions

The independent replay reconstructs the old \(U\bmod2^{32}=608661275\) assignment with its non-axis direction \((3,2)\), two norms and four rows. For arbitrary primitive \(\gamma\) of norm \(D\) in the fixed-side family, use \(2DU=s^2+D^2u^2+t^2+D^2v^2\), \(tv=B\). In particular,
\[
U\ge B+\frac{s^2+D^2u^2}{2D}.
\]
The exact inequalities \(u>b/4,\ s>1.99b,\ B>b^2/2,\ U<1.417b^2\) give \(D\le29\) and exclude \(D=1\). Integrality and odd \(B\) force odd \(D\). The primitive odd norms \(5\le D\le29\) are \(5,13,17,25,29\), independently enumerated.

The individual plus terms imply \(0.055<v/b<0.753\) before any mod-3 restriction. The normalized whole-block product has factor in \((0.99,100/99)\), as justified in Wave 135 by pairing the Möbius factors of \(\Phi_{2k}(3^8)\). Its removed 2-part is of size at most 2. Thus the union of possible degree offsets is \(-2,-1,0\). All block degrees are multiples of eight, so those offsets exclude \(h=0,22610\) and make \(v,t\) multiples of 3. The fixed data also give \(3\mid s\) and \(3\nmid u\). With \(U=2\bmod3\) and \(3\nmid D\), reduction of the identity gives \(D=1\bmod3\). The only remaining norms are 13 and 25.

For these two norms, the exact inequalities \(1/(4\cdot0.059^2)>50\cdot1.417\) and \(13\cdot0.467^2>2\cdot1.417\) give \(0.059<v/b<0.467\). The integer degree offsets are then \(-2,-1\) when no two is removed, and \(-1\) when one is removed. The checker traverses all masks and evaluates the necessary signatures with the actual chosen assignment and its complement. Computing modulo \(2D\prod p^2\), where the product is over the five rows, preserves all tested residues when dividing an exact multiple of \(2D\). This norm-only filter is necessary for every orientation of the given norm, including both primitive Gaussian orientations up to units.

| \(D\) | Height envelope | Divisibility by \(2D\) | Four shallow gates | Four exact rows | Also row 5501 |
|---:|---:|---:|---:|---:|---:|
| 13 | 11748 | 1476 | 2 | 1 | 0 |
| 25 | 11748 | 1564 | 0 | 0 | 0 |

The four-row match at 13 is the single pinned old assignment. The zero in the last column applies to the fixed minus divisor and the specified whole-block plus family. Transfers like the new positive fixture lie outside that family. [Pinned #1654 predecessor](https://github.com/Samsen879/a303656/tree/e07430aeef06eb63971046e06a72bae35cd52b08/analysis/analysis/native-gaussian-four-fano-rows)

## #1660 · Weighted true Boolean second moment

**Verified within the stated fixed-modulus range.** For distinct label values \(s,t\), take \(n_0\) to be the first point of the fixed \(Q\)-subcell with both residuals positive and write \(n=n_0+Q(j-1)\). Nowak's two forms have positive common slope \(Q\), integral intercepts and determinant \(Q(s-t)\) up to sign. The actual valid segment can be expanded to \(N\), the full subcell size, by nonnegativity. For the two odd slices the residuals are never zero. With \(N\sim X/Q\) and fixed \(Q\), \(\log N\sim\log X\), and all the moving coefficient dependence goes into the inert factor \(\gamma=\prod_{p\mid Q(s-t),\ p\equiv3(4)}(1+2/p)\).

Specifically, in Nowak's proof with sieve parameter \(Y=\sqrt N\), the numerator is at most \(2N\), while (4.5) bounds \(V_Y\) from below by the squarefree inert-prime sum below \(N^{1/4}\) after removing exceptional primes. Multiplication by \(\gamma\) recovers a lower bound by the full sum because each squarefree integer factors uniquely into exceptional and nonexceptional parts. This argument is uniform even when the exceptional set moves. A concrete admissible leading constant in the displayed \((C_{\rm N}+o(1))\gamma/\log X\) bound is \(8/a_0\), where
\[
a_0=\frac{1}{2 L(1,\chi_4)}\prod_{p\equiv3(4)}
  \frac{(1+2/p)(1-1/p)}{1+1/p}>0 .
\]
Indeed the Dirichlet series of the full squarefree sum is \(\prod_{p\equiv3(4)}(1+2p^{-s})\); dividing by \(\zeta(s)/L(s,\chi_4)\) leaves the absolutely convergent product above and the factor at 2. Nowak's Tauberian step gives \(a_0\log x+o(\log x)\) for the sum up to \(x\). The normalization here uses \(N\) before converting to \(X\). The bound is an upper constant for the actual second moment, with no exact asymptotic claim and no assertion for growing \(Q\). [Nowak, Theorem and equations (4.3)–(4.8)](https://arxiv.org/pdf/math/0410010)

Equal-valued pairs, including distinct labels with the same sum, use a separate argument. Orient a nonidentical equality as \(A^{c'}(A^u-1)=B^d(B^v-1)\), \(u,v>0\). Since \(A,B\) are distinct primes, the \(A\)-valuation gives \(c'=v_A(B^v-1)\) and the \(B\)-valuation gives \(d=v_B(A^u-1)\). This yields at most one pair per gap pair in each orientation, hence \(O(\log^2 X)\) ordered equal-value pairs including the diagonal. The genuine one-form Landau bound and \(M_X\asymp\log^2 X\) make their normalized second-moment contribution \(O((\log X)^{-3/2})\). The finite 29-slice control indeed has more equal-value mass than identical-label mass.

For the distinct pairs, put \(C=\log X\). At fixed squarefree \(d\), the simultaneous phase collision uses the full joint exponent period with denominator all addresses. The physical boundary \(s>X\) and changing entry weights affect only \(O(C)\) labels for this fixed-\(d\) limit. Holding three exponents fixed leaves at most one class modulo \(k(d)=\operatorname{ord}_{d/A^{v_A(d)}}A\) on the last axis, with order 1 at modulus 1. This gives the uniform normalized bound \(O(1/k(d)+1/C)\), also when the base prime divides \(d\) by dropping that factor. There is no product of marginal phase laws.

- For moduli supported on primes at most \(C^2\), the \(1/C\) errors cost \(O((\log C)^2/C)\) by Euler products. A nonzero difference has at most \(\log(2X)/(2\log C)\) distinct prime divisors above \(C^2\). Their product factor therefore differs from 1 by \(O(1/(C\log C))\) uniformly in the pair. The smaller-prime product is at most \(O((\log C)^2)\) pointwise, so even their product error tends to zero.
- All unit prime parts of moduli of order at most \(z\) divide \(\prod_{j\le z}(A^j-1)\). The logarithm of this product is \(O_A(z^2)\). Split its prime divisors at \(z^2\): Mertens bounds the small-prime mass by \(O((1+\log z)^2)\), and the large-prime logarithmic contribution is bounded by \(O_A(1/\log z)\) for large \(z\). The possible base-prime factor is finite. Partial summation gives an \(O_A((1+\log z)^2/z)\) weighted tail in order, and finiteness also gives convergence when the squared-residue collision sum is kept. Constants are for the fixed bases and fixed \(Q\).

The independent exact valuation sieve reproduces all five finite second-moment triples, including both raw equal-value and diagonal masses. It also reproduces the mod-11 relative variance \(18/15125\). The positive lower limit for the proportion follows from the checked #1657 first moment and Cauchy–Schwarz with the upper second-moment bound. The mod-11 conditional mean yields a positive variance floor. Finer centered covariance and zero-event density remain open. [Pinned #1660 proof and checker](https://github.com/Samsen879/a303656/tree/8477f54b86d493e0a1b0ecfd24885f23443b15e5/analysis/analysis/native-weighted-boolean-second-moment)

## Reproduction and retained records

Run **python3 -I -B check.py --full** in this directory. It checks the pinned blobs and all three replay streams. #1662 was outside this audit. The original priority scopes #367, #356, #693 and #765–774, #1529 asymptotic record, and #1629 effective caps carry forward.
