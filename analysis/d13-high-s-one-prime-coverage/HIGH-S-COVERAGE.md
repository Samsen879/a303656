# Original fixed-U j=9 high-s one-prime coverage

The final owner-29 tag-1 sector is excluded. The exact ledger
transition is from {(29,1)} to the empty set, closing the
twelve-sector one-prime complement at receiver tag 1694572635.
This conclusion assumes the original witness-to-quotient
implication, the inherited prime floor $B=296728550909$ and
the inherited pure-stock exclusion.

## Proof-level transition

1. In the fixed original $qp_3$ sector, the inherited one-prime
   normal form gives $s=\gcd(e,P)\mid P$, $e=Fsp$, $ek=N$ and
   prime $p\mid R_i$ for one of owners 29, 30, 31, 32, 33 and
   35. The high-$s$ range is
   $1588372<s\le471315330545295571$. The reduction and the
   witness-to-quotient interpretation are premises of this
   coverage transition.
2. The exact factorization of $P$ gives the frozen 3,260 bounded
   divisors. Pairwise coprimality of the reconstructed reduced
   stocks gives unique ownership of a true prime. The signed
   tags 1 and 17 modulo 96 are disjoint and exhaust the original
   supplied signs. For each $(s,i,\mathrm{tag})$ the phase and
   owner congruences give the frozen lane with step
   $\operatorname{lcm}(32\cdot3^{19},O_i)$ when compatible.
   Both original physical cuts give its inclusive endpoints.
   This accounts for every true prime in the one-prime normal
   form within the stated signed scope.
3. A true prime in a lane must pass every necessary residue
   mask from both original square equations. If it did, it
   would divide both its sector's complete filtered product
   and that sector's actual $R_i$. The twelve checked sector
   gcds are all 1. The coverage verifier matches every pinned
   receipt to the original sector label, raw lane inventory
   and stock, and verifies the preceding open state at each
   ledger step. Thus the union of the twelve certified
   exclusions exhausts this conditional one-prime complement.

The aggregate has 5,000 labeled raw lane occurrences,
34,870,562,341 labeled projected address occurrences, and
398,109 occurrences surviving all necessary local masks.
These counts are indexed by owner, sign and lane.
The theorem covers this one-prime complement. Broader
multiprime sectors and SourceCoverage are outside its scope.

## Final sector and independent arithmetic

Owner 29 tag 1 contributes 422 lanes and 8,884,312,020 projected
addresses. Its native order is $2448=144\cdot17$, fixing
$p=1\bmod17$ and giving a step of 632,270,238,048, a unit
modulo 19. The original $e$ endpoints, clipped neighbors,
tag 1, root $390121420\bmod3^{19}$ and lower radicand residue
$3^{18}$ are checked directly. The exact quotient $ek=N$ gives
the $k$ cut through $k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$.

For a selector prime $\ell<B$, let $a$ be the exact
$\ell$-part of $E=Fs$ and $d=(E/a)p\bmod\ell$. A genuine
candidate has $d$ a unit and $kd=N/a\bmod\ell$. The inverse
path reads the two original radicands. The independent
cleared path uses $w=g(N/a)-13H(Ep)d\bmod\ell$ and tests
$\sigma d^2-w^2$ and $(\sigma+52A)d^2-w^2$. Multiplication
by the unit square $d^2$ preserves the two necessary tests.
The independent CRT-idempotent wheel applies that read at
the actual origins of 635 disjoint half-open pieces. Every
piece is checked against the pinned lane length. Both paths
agree on each ordered surviving list.

The two paths visit 17,872,989 and 40,836,939 indices before
their tail masks. The 96,170 survivors all have individual
gcd 1 with the actual reduced 1,013-bit $R_{29}$. The direct
integer product and rolling modular fold agree and give gcd 1.

At the native $s=1886881$ lane, an actual neighboring pair
fails the two physical cuts beyond the corresponding endpoints.
Index 2 fails the moving mod-19 test at a unit address and index
35739 passes every local test. The latter projected address
fails actual stock membership and exact quotient. The verifier
catches a stale mod-19 mask in a later tile and a gap or overlap
at the real interior survivor. Omitting this survivor changes
the digest while its shortened product still has gcd 1.
Omitting the last singleton lane changes the raw-lane digest.
The archived exact quotient at phase $j=2$ still fails both
original integer-square tests.

## Pinned receipts and replay

The original archive comes from the
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and the original signed data from the
[pinned height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).
The receipt and verifier pin both byte hashes, the original
numerator, both physical $k$ endpoints, the source-derived
divisor inventory and ordered signed lanes. The exact
predecessor patches, archive dependencies and twelve
sector receipt bytes are authenticated.

Cold replay recomputes the complete final sector with both
arithmetic paths. The coverage stage reconstructs and checks
all original signed physical lanes and reruns the legacy
owner-35 tag-17 two-wheel transcript. For each of the eleven
JSON receipts it checks every raw lane row, totals, actual
stock identity, the gcd of the recorded numerical residue
and the exact open-state transition. This stage consumes the
prior pinned JSON arithmetic certificates. The terminal
arithmetic is independently regenerated in full during this
replay. Coverage semantic controls reject a dropped raw lane,
zero fold and wrong signed sector even when passed directly
to the checker beneath the file-hash gate.

Use Python 3.9 or newer and the standard library. In an empty
directory apply this final patch, assemble its exact predecessor
files, then run the two-stage replay. The predecessor patch
directory contains the twelve patches named in the hash list.

~~~sh
git apply /path/to/D13-high-s-owner29-tag1.patch
bash assemble-high-s-predecessors.sh /path/to/predecessor-patches
bash replay-final-high-s.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
