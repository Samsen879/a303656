# Close the exact 53-depth-four gap on D13 phase 1964

This is a finite stock exclusion for original j=1, signed key
(443713,17), state 1, owner-31 singleton, T²=1964 mod 4297, with
both radicands square units at 47. The new condition is exact
53-depth four in the upper radicand, with square leading unit.
No phase in the active pending list is evaluated.

The public scope comes from [#3460 at 4e2f20b0b88bbecf54458cc301bf259aa5001522](https://github.com/Samsen879/a303656/tree/4e2f20b0b88bbecf54458cc301bf259aa5001522/analysis/d13-grouped-t24-stock-coset). Depth six and higher is the independent [#3434 result at afa974bf78666b959036d80aee039fa6e7c161f6](https://github.com/Samsen879/a303656/blob/afa974bf78666b959036d80aee039fa6e7c161f6/analysis/d13-state1-stock-depth53/README.md). The new checker reuses the pinned receiver, exact owner stock, and original signed physical endpoints.

## Exact cover

Let p=53, q=4297, ell=47, S=sigma, C=sigma+52A, E the original
scale for this signed key, Q=N/E, V=gQ and K=13HE. For an actual
candidate e=E*u and ek=N give u*k=Q and T=g*k-K*u. Thus

    P_C(u) = C*u²-(V-K*u²)² = u²*(C-T²).

A literal singleton has u dividing the stock M31, so u is a unit at
53, 47 and 4297. The upper 53-adic valuation and leading quadratic
character can therefore be read from P_C. The four verified simple
roots modulo 53 exhaust the quartic and lift uniquely modulo 53^4.
In their original order the lifted roots are
3820083, 3713299, 4177182, 4070398. The lower radicand is a square unit
at 53 on these four roots. The exterior equation
(V-K*u²)²-1964*u²=0 modulo 4297 is quartic with nonzero leading coefficient.
Its four distinct verified roots are 1141, 2107, 2190 and 3156, so they
exhaust this phase without testing any other phase.

For each pair of roots the signed original step D=279072, the p^4
root and the q root give one CRT progression. Clip it to the original
inclusive [L,U] and write u=b+i*s. Its step is s=D*p^4*q. For the
chosen p^4 root r, write

    A = (P_C(r) mod p^5)/p^4,
    B = P_C'(r) mod p.

Taylor expansion gives the leading digit of P_C(b+i*s) as

    A + B*((b-r)/p^4 + (s/p^4)*i)  mod p.

Exact depth four with square leading unit means this digit is a
nonzero square. This is a condition of period p in i. The both-unit
square tests at 47 have period 47. The two periods are coprime,
and both affine maps have unit step. Thus each of the 16 disjoint
CRT progressions has 26*8=208 allowed indices per period 2491.
The checker compares this mask with direct polynomial residues
over one complete local period.

Each masked progression splits into complete periods and its
original shortened final period. There are 936,943 addresses:

| Root modulo 53^4 | Count over the four phase residues |
|---:|---:|
| 3820083 | 234235 |
| 3713299 | 234239 |
| 4177182 | 234235 |
| 4070398 | 234234 |

## Independent arithmetic and controls

One path folds the complete periods via the existing division-free
forward-difference state, and folds a literal shortened tail. At
three actual complete-period indices per row, the monic multipoint
checker with audited quotient identities agrees with a signed
binomial jump and with scalar multiplication. Signed jumps also agree
with the streamed terminal checkpoint in both directions. A second
full path computes ordinary integer products on the disjoint
residue-class progressions rather than complete periods. It returns
the same count and the exact same residue on all 16 rows. Every
row product and the combined product have gcd 1 with M31.
The combined residue's lowercase-hex digest is
c485793c5fb1cca5adb48ffaa860ee20abc3bd74b9c51c11fc2b2856e679e816.

Omitting the real last admitted address 315187293678668052476561
from the first CRT row removes exactly one factor and changes its
residue. A passing projection u=308551683186119031758513 has lead 49.
The adverse u=308551522331321533254545 retains the original signed
cuts, phase and both 47-unit tests, and still satisfies p^4|P_C.
Its leading digit is 27, nonsquare modulo 53, so it fails the new mask.
Both have gcd 1 with M31 and a nonzero N mod (E*u), independently
computed from the original archive. They are projected controls.

## Scope of the completed edge

For an original two-square witness on this specified phase with upper
radicand divisible by 53² and both radicands square units at 47,
the possibilities are depth 2, depth 4, or divisibility by 53^6.
The odd depths 3 and 5 are impossible for an integer square, and a
zero upper radicand fits the last divisibility condition. Depth 2
is the phase-1964 part of #3460. Depth 4 is the new receipt, and
the last case is #3434. Thus these receipts together exclude this
specified nonunit upper-53 subset. Upper-53-unit cases and other
phases are outside the result.

## Replay

Use Python 3.10 or later, tested on Python 3.12.16. This bundle
contains the exact forward-difference and binomial-skip sources
from D13BinomialBlockSkip3453.zip, and the monic source from
D13CompositeMultipoint3453.zip, byte-for-byte. The proof and replay
compile no C++, GMP, or Lean.

    sha256sum -c SHA256SUMS
    python3 -B check_gap.py --plan
    python3 -B check_gap.py --expect expected.json

To regenerate the native fixture, stage the first five immutable
inputs by basename from [#3460 INPUTS.txt](https://github.com/Samsen879/a303656/blob/4e2f20b0b88bbecf54458cc301bf259aa5001522/analysis/d13-grouped-t24-stock-coset/INPUTS.txt)
and pass --inputs INPUT_DIR. The byte hashes are embedded in the checker.
This recomputes the quotient, original physical controls, and modular
selector inputs from the pinned archive. The nested archive is not bundled.
