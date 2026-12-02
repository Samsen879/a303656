# A303656 independent theorem index Wave 359

Wave 359 pins frozen main at `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The release predecessor is #787 at head `dc9c8cea699497ac265854badf39c458c999e623`, root tree `221bc9210d512320ecec114b00d8e8e3aba6665e` and Wave 358 subtree `bd3b3b5a65a845f44b8f75491903dc0c24e77966`. All 127 predecessor subtree blobs were matched. This compact delta retains 23 of those bytes with exact Git blob pins. [Release source map](indices/release-readback.json)

| Draft and immutable head | Independently audited scope | Remaining obligation |
|---|---|---|
| #2833 `e54cac82a2d6351d7e933fe1a0df3d6f8673f710` | Explicit pinned modular inverse rectangle error, including singular and zero multipliers, completion and real endpoint rounding | The full unequal-shift error still needs other analytic costs |
| #2836 `a4f42760b491e5c8d1f4ae4b941833bd139808fa` | Effective curved wedge covers, per-cut area and box counts, and bounded variation for positive unique-maximal pivots | Summatory totient progressions and global tied/exceptional chart costs |
| #2838 `2e1c387f32d2e14e6563ab41f9e64ba61837dcc6` | Exact offline refold of the original D=13 fixed-\(U\), \(j=10\), signed \((1,1)\) prefix and omission | Missing clips \([8472,16001)\) and the separate open sign \((1,17)\) |

## Explicit determinant rectangle

Unit reduction gives exactly \(G=\varphi(Q)/\varphi(e)\) graph residues, even for \(k=0\). At prime modulus the fourth moment reduces to equality of the two sums and the two reciprocal sums. A nonzero common sum fixes the product, giving at most two ordered second pairs per first pair. The zero-sum contribution is \((p-1)^2\). The unit-frequency orbit has size \(p-1\) outside \((0,0)\). At \(p^j\), strip the common power of \(p\) first. In the primitive case with \(j\ge2\), linearize the inverse at \(\lceil j/2\rceil\) and sum the resulting linear character. This leaves \(az^2=b\bmod p^{\lfloor j/2\rfloor}\). There are at most two unit roots modulo odd powers and four at powers of two. Since \(\lceil j/2\rceil\le 3j/4\), the local factors combine by CRT to \(c_QQ^{3/4}\gcd(a,b,Q)^{1/4}\), where \(c_Q=2^{\omega(Q)+[2\mid Q]}\).

The pin shift can increase the frequency gcd by a factor \(e\). Reducing first modulo \(Q/e\) proves the valuation bound \(e\gcd(k,Q)\gcd(a,b,Q)\) on the shifted gcd. The unit-step geometric series yields separately the two-variable \(D_2\) term and the two one-variable \(D_1\) terms. The graph mean is the exact joint zero mode. Real endpoint replacement adds \((G/Q^2)(\lambda_1+\lambda_2+1)\), valid for each combination of endpoint flags including a closed singleton. Using \(A\le Q\le60A\), \(e\le60\), and \(\gcd(k,Q)\le(Q/A)\gcd(A,\delta)\), the rectangle bound is
\[
5g+3240\,g\,\tau(Q)^2(1+\log Q)^2 A^{3/4}\gcd(A,\delta)^{1/4}.
\]
Here the factor \(3240\) comes from \(60^{5/4}<180\), \(c_Q\le2\tau(Q)\) and the \(9g\tau(Q)(1+\log Q)^2\) completion bracket. Applying \(\tau(Q)\le(2j)^{2^j}Q^{1/j}\) and \(1+\log Q\le(1+4/\epsilon)Q^{\epsilon/4}\), with \(j=\lceil4/\epsilon\rceil\), gives the stated \(5+194400(1+4/\epsilon)^2(2j)^{2^{j+1}}\) uniform rectangle constant. Expanding the pivot gcd into divisors gives the displayed sum over pivot classes in the pinned proof, conditional on the supplied number of rectangles and classes. The independent code checked 1,620 exact small graph boxes, prime energies, local root counts, the sharp pin-gcd increase \(15\to60\), and the literal endpoint atoms. [Pinned rectangle proof](sources/2833/PROOF.md) · [Independent mathematics log](receipts/math.log)

## Curved cells and exact physical cuts

Each fixed horizontal-coordinate fiber is an interval. The square contributes at most \(4K\) marks. Each of the at most six bilinear zero sets contributes at most \(12K+8\), counting the nonconstant grid-line roots, one exceptional vertical line, and one whole horizontal grid line. The norm contributes at most \(24K+16\). Its grid restrictions are quadratics with at most two roots each, and its discriminant as a polynomial in the horizontal coordinate has degree four, with each real root touching at most two columns. In an unmarked closed column the relevant root branches are continuous, so any interior zero reaches a marked grid edge unless it is caught by the exceptional-line or discriminant marks.

This gives \(B_K=\min(K^2,100K+64)\), at most \(K\) inner rectangles and \(K+B_K\) outer rectangles, with area gap at most \(4B_K/K^2\). For any fixed horizontal coordinate all points between the accepted blocks lie in its interval fiber. The covers are disjoint on the exact half-open grid partition, and the count at \(U\) minus the count at \(L\) retains the physical interval \((L,U]\). A negative affine slope interchanges the endpoint flags. The area term per cut is bounded by \(\kappa\,4B_K/K^2\) and the summed box errors by \((K+B_K)E_{\rm rect}\). The density bound \(\kappa\le gA\) gives \(G_KT^2\sum_{g\mid J_0}1/g\) for the area-gap sum per chosen class and sector. At a fixed normalized point all wedge conditions define intervals in the squared pivot, and the unnormalized norm is convex in that variable. The indicator therefore has variation at most two. Integrating over the square gives area variation at most \(8\), and the pivot-weighted area has variation at most \(12T\).

The independent checker derives both signed matrices directly from the Gaussian vectors. At shifts \((4,14)\) and \(n=248\) it obtains \(M=(20,-7,-5,2)\), \((A,Q,e,k)=(20,400,20,35)\), and at \(K=12\) it obtains inner/outer counts \(0,126\) and area gap \(7/2\). At shifts \((2,652)\) and \(n=2828\) it obtains \(M=(65,-26,10,1)\), \((A,Q,e,k)=(5,25,5,-5)\), and at \(K=15\) it obtains counts \(1,171\) and area gap \(136/45\). Both multipliers have gcd five with their actual full modulus. The checker independently tests each cell for any bilinear or norm boundary hit by exact extrema and enumerates the graph to test pointwise coverage at both cuts. It also confirms the native \(n=3548\) interior norm component has no grid-line crossings and is detected in the middle cell. These are explicit geometric and completed-sum components. The entire \(C_\epsilon\) of the analytic pair estimate has yet to be priced. [Pinned covering proof](sources/2836/PROOF.md) · [Independent mathematics log](receipts/math.log)

## Signed native prefix

Each raw ZIP and its complete member checksum list was checked. A second offline fold rebuilt the certificates from original clip order, exact adjacency and signed coordinates, and multiplied the numerical residues by clip and by mask separately against the actual 3,635-bit block-31 stock. The fifth archive adds \([6888,8328)\) and \([8328,8472)\). The first 32 calibration receipts are byte-identical copies and are counted once. Both projections and the clock charge from the original startup and sample were checked, along with 18 optional batches and all four new packed endpoint commitments.

| Fold | Verified clips | Terminal count | Covered gcd | Whole gcd | Missing clips |
|---|---:|---:|---:|---|---|
| Cumulative | 8472 | 1481455069 | 1 | null | \([8472,16001)\) |
| Omit clip 6888 | 8471 | 1481280819 | 1 | null | \([6888,6889)\), \([8472,16001)\) |

Both reconstructed certificates matched the published exact bytes, and the published offline comparator reproduced the same two outputs. This is a receipt audit with no native-engine regeneration. The scoped \(j=10\) ledger still has 67 nonempty exclusions, five empty windows and two nonempty open signs \((1,1)\), \((1,17)\). No new full window was claimed. [Native refold](receipts/native.log) · [Published comparator](receipts/native-reference.log) · [8,472 external receipt pins](indices/external-receipts.json)

The dependency graph preserves the original priority chains #367, #356, #693 and #765–774, the historical \(s=65\) scope and both moment columns of the explicit-onset frontier. [Dependency graph](index/followup-dependencies-359.json) · [Certificate map](index/certificates.json) · [Onset frontier](index/best-onsets.md)

## Cold replay

`python -IB verify_bundle.py` checks the manifest, index and exact source bytes. For the full offline regression, supply a directory holding the five ZIPs in the external receipt map.

```sh
python -IB verify_bundle.py --run --archives /path/to/raw-zips --reference
```

[Regression output](receipts/full-regression.log)
