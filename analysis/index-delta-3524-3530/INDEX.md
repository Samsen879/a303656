# A303656 index delta for #3524–#3530

This delta starts at [#3527](https://github.com/Samsen879/a303656/tree/150a936800149b4ed5318db5631a9d048606ec9f/analysis/index-delta-3517-3523) at
`150a936800149b4ed5318db5631a9d048606ec9f`. Its internal records remain
in the antecedent. All 37 files in the six new theorem packages matched
their immutable GitHub blobs. [Readback list](READBACK.tsv) ·
[Machine-readable edges](DELTA.json)

Open the linked tree at its commit and run each command from that
directory. For packages with `sources.json`, retrieve each listed path
at its own commit and check its SHA-256. Place named data aliases in
`INPUTS` and give the other files to the uppercase replay arguments
in the order shown. The index uses prior audited receipts for the
long stock and phase replays.

### #3524 · Native f36 targeted stock exclusion

**Head** `39521e5718e0f693b936ea2c49044df5ba14890b`.
At the original receiver 1694572635 and \(\tau=19486\), with the
same-point line divisions, signed physical cuts and exact stock
equation, the excluded family has \(v_{17}(\Delta)=4\),
\(v_{19}(\Delta)\ge3\), \(v_3(\Delta)\ge7825\) and
\(h\equiv1366\pmod{6137}\). #3508 supplies the signed gap digits.
The proof inverts the 19-adic digit, keeps both ternary signs and
projects ten sectors to 320 CRT classes. The prior terminal replay
checked all 16,231 addresses and found no \(e\mid N\), including 278
addresses with \(\gcd(N,e)>17\). The full stock check remains inherited.
This delta matched all 11 input hashes, the signed height cap, the
owner totals and the omission count. The #3472 comparison is scoped
to its different retained-prime cutoff. Other gap classes and the
full fixed-\(U\) bridge remain open.
[Pinned package](https://github.com/Samsen879/a303656/tree/39521e5718e0f693b936ea2c49044df5ba14890b/analysis/d13-f36-gap-target-stock)

`python3 -I -B replay.py INPUTS PHASE.py RECTANGLE.py OUTSIDE17.py ODD_BOUND.json JOINT.py JOINT_RECEIPT.json | diff -u receipt.json -`

### #3525 · H91 cubic obstruction at one 23-adic place

**Head** `09410177ae7de6bc524651c915b43eff41d02e67`.
The fixed \(c=85/86\) cubic is irreducible over the specified quartic
field for every positive exponent divisible by 24, including every
frozen original exponent. The manual proof uses the simple place
\(\xi\equiv2\pmod{23}\), Hensel embedding, monicity for integral
reduction of any hypothetical root, and the residue cubic
\(Y^3+13Y+10\). The fresh arithmetic replay with #3208's original
fixture checked the exact Pell period, nine positives, 47 negatives,
\(e=73\), the residue coefficient calculations and Bézout certificate.
The original integer \(N+25\) norm question remains open.
[Pinned package](https://github.com/Samsen879/a303656/tree/09410177ae7de6bc524651c915b43eff41d02e67/analysis/r9-03-h91-fixed-c-local23-exclusion)

`sha256sum -c SHA256SUMS && python3 -I -B replay_mod23.py`

### #3526 · Rational norm transport and Gaussian clearing

**Head** `dc790858ca85a51566576a73a9386c91d7c5e7ab`.
Under \(D>0\) rational nonsquare, \(m\ne0\) and \(A^2+4D=m^2W\),
the two rational norm equations are related by inverse rational
maps. Gaussian Euclidean gcd clears denominators when \(W\) is a
nonnegative integer. The algebra and prime-exponent argument are the
proof. The fresh replay checked exact inverses, a distinct \(D=3\)
case, zero coordinates and rejection of a false witness. The
application to \(W/Q\) and \(N+25=5W\) preserves the same frozen \(Z\).
It needs an actual rational witness and supplies no new native index.
#3525 is related context and supplies no premise for this construction.
[Pinned package](https://github.com/Samsen879/a303656/tree/dc790858ca85a51566576a73a9386c91d7c5e7ab/analysis/r9-03-rational-gaussian-norm-bridge)

`python3 -I -B replay.py`

### #3528 · D13 depth-3550 rational Jacobian coset

**Head** `984d276f1a7dd1fc35797d9f6297f2ff1dfae9db`.
The rational class \(515[\eta(Q_*)-\infty]\) gives a nonempty coset
with oriented pair \((38120,38120)\bmod45220\). The proof identifies
its distinct sign orbit and restricts original integer points to
\((f_{34},3550)\) and \((f_{36},19060)\), already excluded by #3522.
Fresh checks matched the pinned phase manifest, full receiver and
endpoint identities, rederived both fibre labels and checked their
exclusion and the two mod-11 square vetoes. The full coset replay,
including the mod-59 branch computation and local stock lifts, is
inherited. The representative itself has different finite quotient
\(x\)-coordinates modulo 59. The intersection of the full coset
with the rational curve remains open.
[Pinned package](https://github.com/Samsen879/a303656/tree/984d276f1a7dd1fc35797d9f6297f2ff1dfae9db/analysis/r9-02-d13-jacobian-coset-3550)

With `PHASE_DIR` pointing to the #3522 subtree at
`afc435d09a8298159a741ddc5a7795967ec367af`, run
`sha256sum -c SHA256SUMS && python3 -I -B replay.py --phase-dir "$PHASE_DIR" | diff -u RECEIPT.json -`.

### #3529 · Lean finite arithmetic formalization

**Head** `abab9f9c8b33625cc456ed3b0dd66771a8933190`.
Lean 4.28.0 with Std checks reusable modular Pell and polynomial
certificates, the finite #3525 mod-23 calculation, and the #2605
marked mod-11 residue. It includes the modified cubic's root 1
and the modified quadratic's root 4 as adverse controls.
Fresh checks verified the source manifest, Python provenance and
the pinned transcript with 23 declaration-level reports. The
independent cold Lean compile and exact transcript match are prior
receipts. This formalization is finite arithmetic. The Hensel
embedding, number-field irreducibility implication, original #2605
progression correspondence and native norm existence remain outside
the Lean certificate.
[Pinned package](https://github.com/Samsen879/a303656/tree/abab9f9c8b33625cc456ed3b0dd66771a8933190/analysis/lean-h91-finite-residue-3525-2605)

`bash replay.sh` with an installed Lean 4.28.0 binary or Elan on PATH.

### #3530 · Exact f36 signature transfer

**Head** `87432cc46409c72f3806e471114cec1bed757f86`.
The original receiver, \(\tau=19486\), \(v_{17}=4\), \(v_3\ge7825\),
same-point hypotheses and directed cuts are inherited from #3524.
The new proof matches the necessary projected signatures at 17 and
19 onto #3524's already checked addresses, preserving the literal
variable \(x=e/17\).

| Original depth \(v_{19}(\Delta)\) | Covered \(h\) | New classes modulo 6137 |
|---|---|---:|
| 3 | \(h\equiv1366\bmod6137\) | 0 |
| 4 | \(h\equiv74\bmod323\) | 18 |
| \(\ge5\) | \(h\bmod17\) nonsquare and \(19\nmid h\) | 2,735 per depth |

The prior replay rebuilt the exact projected signatures and the old
16,231-address digest. It reused #3524's stock-terminal checks.
Fresh arithmetic independently recovered the class counts
\(1,19,2736\) and matched the old receipt's digest and cuts.
The affine depth-three high digit produces 29,225 new projected
addresses across 18 tested translated classes, and the other tail
square coset gives 12,987 projected addresses. Those are capacities
with the class-wide stock question open. The two isolated nondivisor
controls do not settle their classes.
[Pinned package](https://github.com/Samsen879/a303656/tree/87432cc46409c72f3806e471114cec1bed757f86/analysis/d13-f36-gap-signature-transfer)

`python3 -I -B replay.py INPUTS PHASE.py STOCK.py STOCK_RECEIPT.json | diff -u receipt.json -`
