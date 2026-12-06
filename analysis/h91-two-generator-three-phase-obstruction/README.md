# Joint two-generator H91 multiplier phases can pass every pair and fail jointly

The two-generator family \(r=5^m37^n\) gives a genuine three-prime obstruction on the frozen H91 orbit. For **\(h=53\), every pair** of protected primes among \(7,19,31\) admits a common exponent pair, even with the 4259 scalar test imposed. **No exponent pair passes all three.** Thus the entire slice
\[
D=106\cdot25^m37^{2n},\qquad m,n\ge0,
\]
is excluded at every frozen index. No \(+25\) integer witness was found.

### Exact phase intersection

For \(D=2hr^2\) and \(C=2c\), the scalar square test is
\[
c^2=11x^2+(100Z^2+18)x-4,\qquad x=hr^2.
\]
The frozen progression has \(Z\equiv0\bmod p^2\) for \(p=7,19,31\). In each field, use 25 as the phase generator. The phase of \(r^2=25^m37^{2n}\) is given by
\[
m+n\bmod3,\qquad m\bmod9,\qquad m+2n\bmod3
\]
respectively. The common phase group has 27 elements indexed by \((m\bmod9,n\bmod3)\). The generators have individual orders 9 and 3, so the second generator adds an independent phase.

For \(h=53\), the allowed phases at \(7,19,31\) are respectively \(\{2\},\{0,4,7\},\{2\}\), with zero counted as a square. The first and third conditions give \(n=0\) and \(m=2\bmod3\). Every phase allowed at 19 has \(m=0\) or \(1\bmod3\). The following controls verify that each pair really can pass:

| Primes passed, in addition to 4259 | \((m,n)\) | Scalar residues at \(7,19,31,4259\) |
|---|---:|---|
| \(7,19\) | \((0,2)\) | \(4,5,29,1354\) |
| \(7,31\) | \((2,0)\) | \(4,8,9,3206\) |
| \(19,31\) | \((0,4)\) | \(6,5,9,3668\) |

All passing residues in this table are unit squares, so their scalar roots lift to every depth for the native \(Z\). A simultaneous local control with **both generators present** is \(h=5,(m,n)=(1,1)\), giving \(r=185\) and \(D=342250\). Its residues \(2,5,20,3210\) are unit squares at the four primes. It remains an integer-search candidate.

For variable \(h\), I checked all \(6\cdot18\cdot30=3240\) unit residue triples. **Every triple passes each pair, 3078 pass all three, and 162 are pairwise-only.** These are counts of \(h\)-residue classes for this multiplier family.

### Reusable algorithm and lift check

For any finite protected panel, generate the subgroup of the product of local unit groups using the two vectors of squared generators. Traverse each distinct subgroup element once, storing an exponent-pair representative. Intersect the scalar square masks on this common subgroup. This keeps the shared exponent constraints even when the individual orders overlap. For a finite prime-power test, use the same algorithm in the product of the prime-power unit groups.

For this panel, a common phase modulo \(7,19,31\) also suffices for a simultaneous all-depth scalar pass. Hold \(n\) fixed and vary \(m\) by \(9u\). At each of the three primes, \(25^9-1\) has valuation one. A unit square lifts directly. At a zero of the scalar polynomial, its discriminant \(500\) is a unit, so one can choose a lift of \(x\) giving right-hand side \(p^2\bmod p^3\). The choice is uniform in the frozen \(Z\), since \(Z^2\equiv0\bmod p^4\). Those three lift choices are independent by CRT. The 4259 phase can be imposed independently as well: 25 has order 2129, coprime to \(9\cdot7\cdot19\cdot31\), and the protected scalar polynomial has a unit square on each square coset, at \(x=1\) and \(x=8\).

I reran the original verifier and obtained `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 verifier passed, and the actual \(e=73\) check remained \(2t+73\equiv4259\cdot4017\bmod4259^2\). [Pinned 9+47 verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

This short checker uses the pinned first-48 file as `verify.py`.


Run `python -I -B phase_triple.py` beside the byte-pinned #1436 `verify.py`. Root replay matched all 3,240 unit triples, protected congruences and native pass controls. No tenth witness or unconditional elimination of other squareclasses.
