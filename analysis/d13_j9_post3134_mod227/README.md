# Original D13 j=9 signed follow-up to #3134

The paired scope is (193,1) and (17,1). Both keys use $e \equiv 1 \pmod{32}$
and $e \equiv 390121420 \pmod{3^{19}}$, with their own true original
denominators and height endpoints. The archived scope has 142,233,226,816,912
live addresses over 112 bands for (193,1). It has 273,933,425,807,570
live addresses over 19 bands for (17,1), plus 57,670,194,906,857
addresses covered by earlier certificates.

Both denominators are units at 97. At 17 the first is a unit and
the second has depth one. The original $N$ has depth two at 17.
For the second key the trace $T$ is divisible by 17, and the
upper square test uses the exact normalized radicand $U/17^2-(T/17)^2$.
When $u \equiv 3 \pmod{17}$ its residue is 14. The unscaled mod-17
calculation would give a square residue of zero at that address class.

## Exact stock outcome

Both signed keys are excluded. Two of the original 74 fixed-scope
keys remain open.

| Signed key | Live bands | Fully inherited bands | Through 173 | Through 227 | Active stock |
|---|---:|---:|---:|---:|---|
| (193,1) | 112 | 0 | 12,807 | 2,851 | 29 and 30 |
| (17,1) | 19 | 4 | 24,650 | 5,188 | 31 |

The existing gates leave 37,457 candidates. The only added prime
is 227. Both original denominators are units there. The native
constants $gN$, $13H$, the lower square constant and the upper
square constant are 110, 39, 161 and 150 modulo 227. The direct
trace and its denominator-cleared form agree on 48 unit $e$
classes. The exact band histograms give 8,039 stock tests.
A true (193,1) address in residue band 2 passes the old gates
and has radicands (174,163) at 227, so fails the new gate.

Every scalar stock gcd and both group-product gcds were 1.
The scalar receipt matches the separately accumulated modular
products. The combined local run took 295.3 seconds. The
independent short readback verifies both signed projections.

Both cover examples use actual allocated stock. In (193,1)
residue band 2, deleting 29 exposes edge (29,33), and deleting
30 exposes the oriented edge (32,30). In (17,1) residue band 1,
substituting the genuine block 29 for block 31 misses (31).
Both windows retain all prior-covered orientations of their
original bands. Any nonunit would enter the literal $N/e$
divisibility and the two original integer square tests.

## Replay

Use the immutable
[#3134 package](https://github.com/Samsen879/a303656/tree/0f81c20d82e22a3968e5248894e7a52bc52e26e3/analysis/d13_j9_post3129_nonunit97_mod173)
and the original inputs documented there. The replay checks the exact
older receipts and the ordered ledger at each transition. Pass the
prior options from #3134 and the new option `--prior-3134`. Set the
`--prior-3117`, `--prior-3124`, and `--prior-3129` folders to the
earlier authenticated packages, with each reconstructed `receipt.json`
present. The earlier `--local` option is unnecessary for this folder.

```sh
sha256sum -c SHA256SUMS
g++ -std=c++20 -O3 -Wall -Wextra census.cpp -o census
python3 -B verify_projections.py --inputs /path/to/native-inputs
python3 -B replay.py "$@" --prior-3134 /path/to/3134 --product-only --verify-dir .
```

The short verifier checks both original signed endpoint sets, the
live/inherited split, actual coverage, quotient ownership, group
unit folds, modular histograms and projection digests. The longer
product command regenerates all candidate receipts and products.
Omit the mode flag for scalar plus independently reduced products,
or use `--count-only` to leave all stock tests inactive.

The census only changes how an index is reduced modulo a small prime.
For $0\le i<2^{64}$, the high half of
$i\lfloor 2^{64}/p\rfloor$ underestimates $\lfloor i/p\rfloor$
by at most one. A single conditional subtraction gives the exact
remainder, and lookup gives the original translated $u$ residue.
The original opposite CRT traversals agree on each complete band.
The Python reference independently checks a complete short prefix
of each actual signature. The combined candidate count is checked
before the stock-test branch, which is capped at 30,000.

## Exact public receipt transport

Restore the canonical 1,513,085-byte JSON from 5 flat ASCII chunks before replay:

```sh
sha256sum -c TRANSPORT-SHA256SUMS.txt
python3 -I -B unpack_receipt.py
sha256sum -c SHA256SUMS
```
