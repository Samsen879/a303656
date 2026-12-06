# Fixed-squareclass small-multiplier obstruction for the even H91 descent

For each fixed remaining squareclass \(D=2hr^2\), I obtained an exclusion for small multipliers \(r\) on the actual Pell orbit. The bound improves when \(r\) is supported on a fixed set of primes. I also derived an exact \(e=73\) filter on \(r\) and verified that every passing residue lifts locally to all depths. No tenth integer witness was found.

### Small multipliers in a fixed squareclass

Write \(D=2hr^2\), where \(h\) is squarefree, \(h\) and \(r\) are odd, and all their prime factors are \(1\bmod4\). Put \(C=2c\). The integer descent and actual Pell equation give
\[
c^2=100hr^2 Z^2+11h^2r^4+18hr^2-4,\qquad
Y^2-250Z^2=1.
\]

For \(h=1\), ordinary integer factor pairs give the effective bound
\[
(c-10rZ)(c+10rZ)=11r^4+18r^2-4,\qquad
20rZ+1\le 11r^4+18r^2-4.
\]
For any prescribed \(r\), one can factor the right-hand side, recover all candidate \(Z\)'s, and apply the Pell test and Gaussian reconstruction. No search up to \(O(Z^2)\) is required for this slice.

For every fixed \(h>1\) and \(\varepsilon>0\), **all sufficiently large native \(Z\) with a witness in this squareclass satisfy**
\[
\boxed{r>Z^{1/5-\varepsilon}.}
\]
If the part of \(r\) supported on a fixed finite set of primes \(S\) is at least \(r^\theta\), the exponent improves to \(1/(5-2\theta)-\varepsilon\). In particular, for \(S\)-smooth \(r\) it is \(1/3-\varepsilon\). These bounds have no effective starting height here.

For the proof, use the integer vector \((rZ,rY,|c|)\). The three independent linear forms
\[
rZ,\qquad rY-\sqrt{250}\,rZ,\qquad |c|-10\sqrt h\,rZ
\]
have absolute product \(O_h(r^5/Z)\), by rationalizing the last two differences. At each finite place in \(S\), take the three coordinate forms. Their product contributes at most \(r_S^{-2}\), since the first two coordinates are divisible by \(r\). A violation of the asserted bound therefore gives a product smaller than a negative power of the vector height. The Subspace Theorem puts those vectors in finitely many proper rational subspaces. Along any unbounded subsequence in one subspace, division by \(rZ\) would give a rational relation among \(1,\sqrt{250},10\sqrt h\). These are independent because \(h>1\) is odd and squarefree and its quadratic field differs from \(\mathbb Q(\sqrt{10})\). [Schmidt’s Subspace Theorem](https://annals.math.princeton.edu/1972/96-3/p06) · [Schlickewei’s \(p\)-adic extension](https://www.degruyterbrill.com/document/doi/10.1515/crll.1976.288.86/html)

### Exact \(e=73\) multiplier filter

At \(p=4259\), the original progression fixes
\[
Z^2\equiv12312006\bmod p^2,\qquad
2t+73\equiv p\cdot4017\bmod p^2.
\]
For \(x=hr^2\), the required \(c^2\bmod p\) is \(11x^2+380x-4\). Its discriminant is \(100W\bmod p\), where \(W=(t+25)/5\) is the nonsquare \(2979\bmod p\). Thus the expression never vanishes. Every passing \(r\bmod p\) has a unit \(c\)-root, which lifts to every power of \(p\) for the actual native \(Z\). Higher powers of 4259 give no additional restriction for this scalar test.

| \(h\) | Passing \(r\bmod4259\) | Rejected \(r\) | Passing \(r\) | Checked \(c\bmod4259^2\) |
|---:|---:|---:|---:|---:|
| 1 | 2114 | 5 | 1 | 11254051 |
| 5 | 2114 | 3 | 1 | 2535745 |
| 13 | 2144 | 1 | 3 | 4482001 |

These are exact residue counts on the original protected progression. The \(h=5,r=1\) row is a native local control. Its separate small **integer** reconstruction is off the frozen orbit: at \(Z=12\), \(D=10,C=538\) gives \(+25\) coordinates \((3163,624)\).

I reran the pinned verifier and obtained `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 verifier and the actual \(e=73\) equality also passed. This incremental checker reproduces the multiplier table with the pinned #1436 file as `verify.py`. [Pinned 9+47 verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)


Run `python -I -B multiplier.py` beside byte-pinned #1436 `verify.py`. Root verified all three e73 residue counts and lift units. The fixed h>1 Subspace Theorem conclusion is ineffective and leaves all variable h/larger r open. No tenth witness.
