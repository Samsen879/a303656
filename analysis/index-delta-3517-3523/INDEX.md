# A303656 theorem-index delta for #3517–#3523

Readback used the seven open draft heads and frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d`. All 73 changed paths
matched the GitHub tree by exact Git blob hash and byte length.
[READBACK.tsv](READBACK.tsv) also records the local SHA-256 of each
matched file. Arithmetic below comes from those byte-matched copies.
The named proof audits are the mathematical evidence for unbounded
claims. Each replay checks its stated finite inputs.

The [#3499 index](https://github.com/Samsen879/a303656/blob/6ddd48e449570dff799bc9de7d4e8dcd55cd0fa5/analysis/priority-index-3493-consolidated/INDEX.md)
is the unchanged priority antecedent for #367, #356, #693 and #765–774.
This delta does not reclassify or replay those historical proofs.

## Added entries

### #3517 · Gap-24 continuous band

**Head** `896cb0005bf29a26de1af2b73cefa206b06e67ac`.
For the full continuous contribution on the open real band
\(X^{1/6}<|t|<X^{3/8}\), the bound is
\(O_C(a_v X^{215/384}(1+\log X)^{30})=o(Ha_v)\), with
\(v=\lfloor X^{1/128}\rfloor\) and \(H=CX^{2/3}\). It is uniform for
every real start \(Z\in[X/3,X]\), separately for phases 73 and 181
modulo 216, with both literal radial endpoints, the original signed Brun
coefficients and the formerly unpaid continuous double-high support.

The source audit checks the local CM contraction, lower-level
normalization, opposite-prime primitive exclusion, and radial transfer
from #3448 and #3455. Fresh replay covered 60 HNFs, 16 conjugate-prime
transitions and 92,160 primitive-content checks. The adverse cases cover
the fixed-HNF shortcut, a missing opposite-prime factor, and a prime
dividing 24. The exponent computation independently gives a power
saving \(41/384\) relative to \(H\). The real discrete spectrum and the
original every-start Boolean lower bound remain open.
[Proof](https://github.com/Samsen879/a303656/blob/896cb0005bf29a26de1af2b73cefa206b06e67ac/analysis/r9-04-gap24-full-continuous-band/PROOF.md)

Replay in the pinned subtree with `python3 -I -B independent_lattice_descent.py`.

### #3518 · H91 outside-order coset gate

**Head** `1af02dcc4ade8139d208a819b53a20af6af2255e`.
With the original denominator locks and a fixed finite clock panel,
a row with outside order \(m_p>1\) reaches at most two compatible
classes modulo \(k_p=m_p/\gcd(m_p,b)\). The manual proof uses the
reciprocal quartic and the distinct inverse cosets. In the actual
\(p=66587\) row, \(k_p=13\), the root powers are 7446 and 21364, and
the locked clock power is 59868. The row reaches neither root.
The unlocked \(t=1725\) point really has valuation one.

Fresh replay passed the original nine identities, 47 negative gates,
\(e=73\), and all seven unit rows on
\(j\equiv131842838\pmod{332781301}\). Both embedded fixtures matched
their original immutable blobs. A tenth norm witness, a global
square/norm certificate, and exclusion over arbitrary original
integer cofactors remain open.
[Proof and fixture pins](https://github.com/Samsen879/a303656/blob/1af02dcc4ade8139d208a819b53a20af6af2255e/analysis/h91-frozen-clock-exterior-coset/README.md)

Replay in the pinned subtree with `python3 -I -B replay.py`.

### #3519 · D13 fixed-coefficient all-exponent exclusion

**Head** `b1658309a62627db4650789dbb80bcbfb09a2c01`.
For the complete fixed receiver tagged 1694572635, the original
signed mother chamber and both stock branches, the specific
\(W=F_{1103/1000}(\theta^n)W_*\), \(Z=\theta Z_*\) family has no
original integer lift for any nonzero integer \(n\). The mathematical
audit treats the primitive denominator growth, both signed derivative
tests, and native integrality separately. The prior full replay covers
126,132 signed exponents on 27 good characteristics, leaving only
\(-48271\) to the native integer gate. The infinite tail uses the
primitive denominator lower bound.

This delta freshly reconstructed the exact constants from the
authenticated parent, checked the unrounded power brackets, enumerated
the primitive denominators below 9 and applied both original trace
endpoints. The sole signed window phase \((3-4i)/5\) leaves numerator
residues \((3,1)\) modulo 5. The 126,132-entry table replay is inherited
from the pinned receipt. Rational emptiness at the exceptional
exponent and in the tail, arbitrary coefficients, and general
SourceCoverage remain open.
[Proof](https://github.com/Samsen879/a303656/blob/b1658309a62627db4650789dbb80bcbfb09a2c01/analysis/r9-01-d13-fixed-coefficient-all-exponents/coupling_descent/finite_exponent_coverage/FIXED_COEFFICIENT_ALL_EXPONENTS.md)

Shortest public chain, using the [immutable parent JSON](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json)
as the local file `parent.json`.

```sh
mkdir -p audit-output
python3 -B source_audit/verify_inputs.py --authenticated-parent parent.json --extract-to audit-output/inputs --constants audit-output/constants.json --receipt audit-output/sources.json &&
python3 -B replay_late.py --inputs audit-output/inputs --constants audit-output/constants.json --output-dir audit-output/late
```

The archive-root `replay.py` and historical `audit_r9_01.py` mentioned
in the notes are outside the published subtree. The two scripts above
are present and pins for the actual parent and the scripts are in
[DELTA.json](DELTA.json).

### #3520 · Eventual periodicity for fixed certificate cardinality

**Head** `1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8`.
For each fixed \(K\), the set of original \(n>1\) admitting a complete
failure certificate with Q4 and at most \(K\) inert primes is effectively
eventually periodic. Prime values and the actual palette can vary with
the same \(n\). The local proof chain is finite palette, reduced
conductor with the exact repeat period, then the forced-prime tree.
The audit covers the high-depth carries, Q4, base-3 preperiod, exact
repeat period and finite branching.

Fresh tree replay reproduced the empty \(K=2\) eventual union in six
nodes, with period 72 and generic threshold \(27+5^{3348203}\).
The generic theorem leaves a finite range below the threshold to
check. #3521 separately closes the \(K=2\) instance at every height.
[Proof](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/FIXED_CARDINALITY_THEOREM.md)

Replay in the pinned subtree with `python3 -B -O k2_tree_replay.py`.
It regenerates the adjacent JSON. This delta compared the generated
bytes without overwriting the source copy.

### #3521 · All-height failure-certificate bound at two inert primes

**Head** `dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b`.
For every original \(n>1\) and any chosen palette of at most two
inert primes, some actual active row escapes those primes and Q4.
For \(n\ge3126\), 864 CRT classes carry exact integer Bézout
certificates. For \(2\le n\le3125\), 3,124 exact representations close
the finite range. The proof is standalone relative to #3520.

Fresh replay verified every class and representation and rejected four
malformed certificates. A surviving row may still fail at a third
prime. The original pointwise conjecture and failure certificates of
arbitrary support cardinality remain open.
[Proof](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/UNIFORM_TWO_PRIME_CERTIFICATE.md)

Replay in the pinned subtree with
`python3 -I -B -O verify_two_prime_linear_certificate.py`.

### #3522 · Exact signed D13 phase bounds

**Head** `afc435d09a8298159a741ddc5a7795967ec367af`.
At the original receiver tagged 1694572635 and exact stock equation,
\(J=f_{34}\) implies \(\tau\le3515\) and \(J=f_{36}\) implies
\(\tau\ge19097\). The manual four-row descent uses the authentic
signed integer endpoints and sharp signed-constant interval on F3570.
Fresh replay reconstructed the receiver, endpoints, all four
coefficient vectors, strict valuation-vs-height margins and contiguous
coverage. It matched the published receipt byte for byte. This removes
57 additional phases per branch relative to #3456. The respective
phases \(\tau=0\) and \(\tau=22610\) remain allowed, with their
existence/exclusion and general coverage unresolved.
[Proof](https://github.com/Samsen879/a303656/blob/afc435d09a8298159a741ddc5a7795967ec367af/analysis/r9-02-d13-native-phase-bounds/PROOF.md)

Replay in the pinned subtree with
`sha256sum -c SHA256SUMS && python3 -I -B verify.py`.

### #3523 · A-sharp finite whole-window bound

**Head** `f95b4c80d87dbfcd6bf4465fce33d6fda55d812f`.
Let \(\mathcal E\) be the integers \(n>1\) without a representation
\(n=a^2+b^2+3^u+5^v\) in nonnegative integers.
For every real \(X\ge2^{71682264820174295}\),
\(\#(\mathcal E\cap(X,2X])/(\lfloor2X\rfloor-\lfloor X\rfloor)
<224254626443762/10^{18}\). The independent analytic audit checks
the frozen all-real onset, the original duplicated labels and both
shifted endpoints, and the signed floor correction with continuous
length \(X\) and integer count \(N_X\). The physical head, low-history
moments, raw/diagonal, weighted AP and original test-tail inputs remain
inherited at the explicit pins.

Fresh public replay matched EXPECTED.txt. The original cold histogram
replay uses identical published bytes. The full ledger retains 62
bands, 63 tails and the terminal band. The one ceiling is
53,133,165,302 ticks, with two separate reserve ticks. The two real
floor branches have opposite normalization corrections.
[Proof](https://github.com/Samsen879/a303656/blob/f95b4c80d87dbfcd6bf4465fce33d6fda55d812f/analysis/r9-06-complete-window-a-sharp/PROOF.md)

Replay in the pinned subtree with `python3 -I -B replay.py`.

## A and B tradeoff

| Point | Exact binary onset exponent | Strict numerator at \(10^{18}\) |
|---|---:|---:|
| Old A | \((2487/2500)2^{56}\) | 224254633187828 |
| A-sharp #3523 | \(71682264820174295\) | 224254626443762 |
| B #3457 | \((7/30)2^{77}\) | 224201500981391 |

A-sharp strictly dominates old A. A-sharp and B are non-dominated
within this comparison. Both have the same exact integer-window
denominator. #367 remains the separate historical limiting statement
with its scope pinned through #3499.
[Pinned B](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md)
