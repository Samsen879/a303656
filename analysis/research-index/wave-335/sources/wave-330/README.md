# A303656 independent theorem audit, Wave 330

Frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d. The observed #787 head was 2bbf4f456a25165dd5c7fa79d5304d77eff38d85. Its prior exact release tree 9cdbdf930bdae8e87f2bdae2be351c25c0fe95a2 is the root's readback receipt. The dependency map uses proof inputs and immutable data bytes.

| Draft | Immutable head | Verified scope |
|---|---|---|
| #2560 | f325c17cc9fb90c74a129c3ffc346245afd73f85 | Weighted hexagon and common shift, complete exact \(1.818\) window replay and separate \(1.967\) Jensen control. |
| #2558 | ee2d3836eb073a375bb071ed6b11903d15fc1183 | Monomial normalization and \(2.008\) rectangle capacity, its nine rebates, and the stronger Jensen analytic envelope. |
| #2556 | cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c | Actual maximum-order layers and lcm gaps, six directed credits, and the same physical window. |
| #2559 | 6b9f787a0537df6aead63e260c3a18f112a36e0a | Six complete progression GCD lanes, exact weighted counts, and the four fixed-known-part lanes, only in the specified native complement sector. |

## #2560. Weighted collisions and the common grid

Write \(A=\log u,\ B=\log v,\ r=\sqrt{sAB}\), with \(u,v>1\) multiplicatively independent and \(s\ge1\). The log-coordinate hexagon \(\{|x|,|y|,|x+y|\le r\}\) has area \(3r^2\). For any translated \(A\times B\) rectangular grid put weight \(w_i\) on a cell equal to its intersected hexagon area divided by \(AB\). Its total is \(W=3s\), and each weight lies in \([0,1]\). Translating the integer indices into a nonnegative quadrant preserves their differences and multiplies all monomials by one common unit at each prime under consideration.

For a prime \(p\nmid uv\) at joint order \(\le s\), all evaluated monomials use at most \(s\) classes. If \(W_c\) is the total weight in a class, the sum over distinct ordered pairs that collide is
\[
\sum_c W_c^2-\sum_i w_i^2\ \ge\ W^2/s-W=6s.
\]
The first bound is Cauchy and \(\sum_iw_i^2\le W\). Each colliding pair contributes its weight product at least once to the prime valuation of its difference. The weighted expression can be read as a finite sum of ordinary integer valuations with nonnegative real coefficients. No product with fractional exponents need be assigned an arithmetic meaning. Removing the common monomial keeps every relevant \(p\)-valuation. The normalized difference is nonzero by multiplicative independence. Its logarithm is bounded by
\[
\Psi(x,y)=\max(x_++y_+,(-x)_++(-y)_+)
        =\frac{|x|+|y|+|x+y|}{2},
\]
where \(x,y\) are the log-coordinate differences. Diagonal cell pairs contribute zero in the upper estimate. Averaging independent uniform points conditioned on the grid gives cell pair weights \(w_iw_j/W^2\). Dividing the logarithmic upper estimate by the weighted collision lower bound therefore costs precisely \(W^2/(6s)=3s/2\). The independent rational polygon clipping reproduces the mass and verifies the weighted valuation inequality on three translated grids.

For an axial grid of step \(A\), use \(Q_\xi(x)=A\lfloor(x+\xi)/A\rfloor\) with \(\xi\) uniform on \([0,A)\). Translated grid origins cancel from differences. The same \(\xi\) is used on both endpoints. The mean of the rounded difference equals \(x-x'\), the difference has its sign with zero allowed by monotonicity, and the rounding error has absolute value below \(A\). Thus the expected absolute difference is exactly \(|x-x'|\). The identical argument on the other axis costs zero. Independent shifts for the two endpoints would lose this sign property even at \(x=x'\).

In the sum coordinate \(z=(x+y)-(x'+y')\), the conditional error has mean zero and magnitude at most \(D=A+B\). The secant line of the absolute value on \([z-D,z+D]\), evaluated at mean \(z\), gives
\[
\mathbb E|z+\mathrm{error}|-|z|\le (D-|z|)_+ .
\]
The three one-coordinate marginals of a uniform point in the hexagon are equal, by the area-preserving transformations \(x\leftrightarrow y\) and \((x,y)\mapsto(x+y,-y)\). Their density is \(f(z)=(2r-|z|)/(3r^2)\) for \(|z|\le r\). Its difference density is bounded by \(\|f\|_\infty=2/(3r)\), by convolution with the reflected probability density. The integral of the triangular secant loss is \(D^2\). Multiplying by \(1/2\) in \(\Psi\) gives at most \(D^2/(3r)\). At \(r=1\), exact integration of \(2F(z)(1-F(z))\) gives the mean absolute pair difference \(82/135\), hence \(41r/45\) for the continuous mean of \(\Psi\). Combining the two terms with \(3s/2\) gives
\[
\sum_{p\nmid uv,\,|\langle u,v\rangle\bmod p|\le s}\log p
\le \frac{41}{30}\sqrt{AB}\,s^{3/2}
 +\frac{(A+B)^2}{2\sqrt{AB}}\,s^{1/2}.
\]
Independent interval logs and a directed square comparison certify \(1.818\,s^{3/2}\) for \(u=3,v=5,\ s\ge27225\). The \(s^{1/2}\) term comes only from the coupled sum coordinate.

## #2558 and #2556. Rectangle constants and actual order credits

In the normalized rectangle use \(R=\sqrt{3sAB}\), \(I=\lceil R/A\rceil,\ J=\lceil R/B\rceil\). The exact cardinality \(N=IJ\ge3s\) makes the ordinary collision ratio \(Ns/(N-s)\le3s/2\). On an equal-side continuous square the conditional same-sign mean of \(\Psi\) is \(2R/3\). The opposite signs give the maximum of two independent triangular absolute differences, with mean \(7R/15\) by integrating one minus the square of their distribution function. Each sign case has probability one half, giving \(17R/30\). Coupling a coordinate to \(R\) directly costs at most one cell at each endpoint, so the original lattice average adds at most \(2(A+B)\). This gives the coefficient \(2.008\) used by #2558. Alternatively add independent uniform single-cell perturbations to both lattice endpoints before taking their difference. Conditional means then recover the lattice difference, so convexity gives an upper bound by the continuous rectangle \(IA\times JB\). Shrinking each side to \(R\) costs at most \((A+B)/3\) in the average because the mean single-axis uniform absolute difference on \([0,1]\) is \(1/3\). This proves \(1.967\) in the same domain. #2560 pays it in its separate Jensen replay.

For #2556 let \(a,b\) be the actual base-3 and base-5 orders, \(m=\max(a,b)\), \(h=\operatorname{lcm}(a,b)\), \(H=27225\). Then \(G(m)=(\log m+3)m^{-2/3}\) bounds the factor \((\log a+3)m^{-2/3}\). Layer cake writes \(G(m)=\int_{m}^{\infty}-G'(M)\,dM\). On the true layer \(\{m\le M\}\) and with \(m\ge H\), \(h/m\) is an integer, so \(h\) is in the union of intervals \([jH,jM]\). Its \(a\)-capacity gives mass at most \((17/50)M^2\) in the same original \(\log p\) measure. Use the joint-order and prime lower quantiles in that layer. Exchanging the two integrals without the gap reproduces the frozen integral since the order \(M\) starts at \(A(t)\). When \(x=J(t)\in[jH,(j+1)H)\) and \(A(t)\le M<x/j\), the first \(j\) admissible intervals end below \(x\). The joint bound jumps to at least \((j+1)H\). Integrating the positive improvement over this exact \(M\)-interval gives the gap contribution
\[
\big[G(A(t))-G(x/j)\big]_+
\big[x^{-2/3}-((j+1)H)^{-2/3}\big].
\]
The same joint capacity \(B\) is used for both the base bound and the credits. A positive credit requires \(x>A(t)\), so there \(t=Bx^{3/2}\); the initial flat \(x=H\) earns no credit. Necessarily \(j^4(B/(17/50))^2<(j+1)H\). The monotone cutoff verifies that the \(2.008\) and \(1.967\) runs cover every potentially positive band with nine, and the \(1.818\) run with ten. #2556 claims the six independently paid bands. The actual primes demonstrate both \(h=m\) and \(h=2m\), and the two-atom example only rejects an overly permissive marginal model.

The independent rational quadrature reproduces all four gross ceilings and every individual credit in the written ledgers. For the positive upper integral, the decreasing order kernel uses left endpoints, downward roots and upward logs; the cubic alternating bound on the log ratio of endpoints is an upper bound. The infinite end uses \(t^{-7/9}\) with the inherited directed power and log remainder. In each lower-credit cell the increasing \(A(t)\) is bounded at the right endpoint, the decreasing \(G(x/j)\) at the left, the improvement in \(x^{-2/3}\) at the right and the mass width downward. The common \(\log Z\) uses opposite rounding directions in upper and lower sums. Each receipt deducts only certified lower credit from an upper gross amount.

## Full tail and fixed-window numerical receipts

The other three tail invoices remain \(2801378708131500,\ 6874886269932490,\ 22402026693381137\) at scale \(10^{-24}\), plus one reserve tick after the nonzero-displacement refund. The complete tail still includes the diagonal, \(3/p\) companion, missing high powers at retained primes, and the original coprime and mixed cofactors with all relevant powers. All four ledger runs use the same conditional cofactor multiplier, true \(Q,Q_I\), the original signed terminal and retained-prefix payment, and the actual AP guards. Each label and its multiplicity are fixed at the original real \(X\) and used at both shifted evaluations \(X-\sigma,2X-\sigma\). The exact denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\). All rows apply to every real \(X\ge2^{2^{30}}\). The physical column uses the separate frozen \(K_{42}<277/1000\); the safe column uses \(K_{42}<2/3\).

| Draft and capacity | Complete tail numerator at \(10^{-24}\) | Strict safe percent | Strict physical-moment percent |
|---|---:|---:|---:|
| #2556, 3.91 | 700506688793933886 | 9.8454079827354866 | 9.8421962104715835 |
| #2558, 2.008 | 552601118616553143 | 8.8882893306175443 | 8.8850775583536412 |
| #2560, Jensen 1.967 | 548462800278157636 | 8.8612466018040787 | 8.8580348295401756 |
| #2560, hexagon 1.818 | **532904971692723412** | **8.7594332245356281** | **8.7562214522717250** |

The earliest onset is unchanged, and only its row is replaced in the frontier. These are density estimates.

## #2559. Actual fixed-\(U\) complement

The two original anchors replay in the pinned nested archive. The scope is the original tag 1694572635, positive \(R\), negative \(L\), high \(t=gk\), and absent blocks 34 and 36 in \(k\). For \(e=N/k=s r\) and the true known prime-power stock \(P\), \(s=\gcd(e,P)\); the predecessor closes \(r=1\). The six residual blocks have common exact prime orders \(2448,2736,5168,7344,8208,46512\) after removal of the five authenticated known factors. The cyclotomic index is coprime to each stock block, ensuring exact prime order from simple roots. Every residual prime occurs in its full progression \(1\bmod M_i\). Independent balanced products in batches of 2,048 established unit GCDs for all six progressions up to \(4,230,241,392\). The six term counts are \(1728039,1546140,818545,576013,515380,90949\). The result forces \(s<2^{160}\): a nontrivial residual would otherwise make \(sr>E_1\). The next progression lower bounds also force block 25 into \(k\) and leave at most one of blocks 22 through 24 in \(s\).

For every failed projected square test at modulus 9, 27, 17 or 19, some active residual block must lack that modulus in its exact order. If every block's order contains the modulus, \(r\equiv1\) and substituting \(r=1\) leaves the reading unchanged, including the depth-one division by \(17^2\) in the second square. Independently deriving the support masks from the six order divisibilities gives \(\{31\},\{29,30,31,35\},\{30,33\},\{29,32\}\). Every possible nonempty support meeting the masks costs at least the product of its least progression values, so an address with \(s B(s)>E_1\) is impossible. A different split-product join reproduces the address and rejection counts \((8301,3239),(8279,3172),(7582,2886)\). These are 24,162 known-stock addresses, of which 9,297 are fully rejected in the stated scope. The survivors still require an actual residual factor and both squares.

For the fixed \(s=17 f[21]f[23]\), the actual residual interval is below \((4,230,241,393)^2\), so the residual can use only one prime from the uniquely required block 31. Intersecting its order condition, the original mod-96 support and the actual mod-27 square test forms four lanes modulo 279072, with residues 31009, 56849, 124033, 242897. Independent GCD batches test all 5,185 terms of each lane and find no divisor. The original positive extraction and shallow negative controls also replayed. Larger residual factors, surviving stock addresses, and other channels remain open.

## Portable replay

Python 3.10 or newer and the standard library suffice. Run verify_bundle.py for byte pins, archive chain, receipt and index checks. Use --run for all four full window modes and both versions of the fixed-U arithmetic checks or --run-fast for the window scalar modes. The nested archives are reconstructed by the pinned JSON and also checked by SHA-256. Historical #356, #367, #693 and #765–774 retain their scopes.

