# Fixed-U D13 (1260097,17) across j=1 through j=8

All eight original signed keys (j,1260097,17) are excluded for
receiver 1694572635 in the fixed-U low-s qp3 positive-R, negative-L,
high-t branch. Frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d.
The sign-1 sibling stays open throughout this receipt.

## Signed reconstruction

The original denominator E is 55705430163756871994560053346241089.
The inclusive u=e/E endpoints are
[108649029292223318141256,110985674161514470452034].
For each phase and each original state, the replay reconstructs
the literal phase modulo 3^(2*j+1), the original e=17 mod 32,
the exact inclusive physical endpoints and the original archived
allocation counts. It authenticates the native projection, prime
floor, stock ownership, two seven-row receiver anchors and N.
The previously proved phase-to-factor implication is applied
separately at each native phase.

The shallow allocation table is read at j=1 and the deep table
at each j>=2. For this signed key their labels agree in all eight
states. Their numerical factor classes differ: u=11 mod 27 at j=1
and u=20 mod 27 at every larger j. The live states are
77, 96, 210 and 229, with both physical orientations (31,33)
and (33,31) at each. No singleton or additional owner allocation
survives. The signed e, band, endpoint and factor owner data stay
in the per-phase plans.

The native state-77 shallow nondivisor uses
(p,q)=(296728725233,366156302689), owners (31,33), and nonzero
literal N mod e. It has e=17 mod 32 and is outside the deep
mod-27 class. The actual sign-1 control uses
(p,q)=(296728575361,366156302689). Its e=1 mod 32 and its own
shallow u=16 mod 27 are checked, with a different nonzero
N mod e. The sign-1 projection is a separate count-only record.

## Owner-preserving inheritance and exact new intervals

The replay checks the source receipt SHA, the complete source
arithmetic progression, its unit product against the authentic
stock, and the source tile endpoints before certification.
A target term can use a source term only when the owner agrees,
the source stride divides the target stride, the starting
residues agree at the source stride, and the term lies between
the inclusive source endpoints. In each target lane those
conditions determine exact integer index intervals.
A unit stock product implies that every individual source
term has unit gcd with that stock.

The two inherited block-33 prefixes each contain 126,728
addresses. Each target phase inherits 253,456 terms. The j=1
projection has 399,001 uncovered terms and each j=2 through j=8
has 399,000. To avoid repeated stock arithmetic, the checker
unites only overlapping or adjacent target gaps with identical
owner and numeric class. It verifies that the following jobs
are exactly the arithmetic union of the gaps before computation.

| Job | Owner | Residue modulo 279072 | Terms |
| ---: | ---: | ---: | ---: |
| 0 | 31 | 118865 | 130,491 |
| 1 | 31 | 211889 | 130,491 |
| 2 | 33 | 32833 | 3,764 |
| 3 | 33 | 65665 | 3,764 |
| 4 | 33 | 164161 | 130,491 |
| 5 | 33 | 213409 | 130,491 |
| Total | | | 529,492 |

Ten exact tile products agree across forward reduction, parity
retiling and independent Python multiplication and inventory
tests. All gcds are 1. Folding the products into each native
signed plan leaves no gap. No physical factor pair reaches
original divisibility. On a nonunit the verifier retains the
actual owner and band, evaluates N mod e, and records literal
k=N/e and both original signed square radicands when e divides N.

Every added interval has a final-tile omission witness. Removing
the last tile of job 0 reopens only j=1. Removing the last tile
of job 1 reopens exactly j=2 through j=8. Removing the last
tile of any block-33 job reopens all eight. The job-3 omission
also distinguishes the true endpoints: the j=1 phase loses
indices [126728,130492) in its lane 2 and each deep phase
loses [126728,130491). The receipt explicitly sets each reopened
phase to null. The fresh-build cold replay matched the complete
receipt byte for byte in 1.936 seconds, with a 40-second
wall guard and 384 MiB virtual address-space cap.

The fixed 592-window ledger for j=1 through j=8 now has
131 nonempty exclusions, 40 empty windows and 421 open.
This is an eight-key change from the pinned preceding ledger.

## Portable replay

Place this directory beside the [#3175 exact proof folder](https://github.com/Samsen879/a303656/tree/2cb6ce779785bf0f99807fb88be72e2071fcf343/analysis/d13-1268081-cross-phase-unit-transfer), named D13_qp3_1268081_phase_transfer,
D13_qp3_j8_one_key, D13_qp3_j8_55777_stream and
D13_qp3_lower_phase_transfer. The native input manifest is in
the earlier transfer directory and all input bytes are pinned
by the replay. Use Python 3.11+ and C++17/GMP.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
g++ -std=c++17 -Wall -Wextra -O3 ../D13_qp3_j8_55777_stream/products.cpp -lgmpxx -lgmp -o products
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./products --compare receipt.json >/dev/null
```

The first Python invocation constructs the arithmetic proof
and signed controls without evaluating any new stock product.
The cold comparison requires the complete signed receipt.
