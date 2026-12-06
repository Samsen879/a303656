# Fixed-U j=9 high-s owner 32, signed tag 17

This exact audit excludes owner 32 with original $e\bmod96=17$
in the fixed-$U$, $j=9$, high-$s$ one-prime complement at receiver
tag 1694572635. It uses the inherited witness-to-quotient
implication, pure-stock exclusion and prime floor $B=296728550909$.
It regenerates the same 3,260 known divisors and pins their digest
and the full twelve-sector lane digest. It also pins the same
reduced owner-32 stock and the exact predecessor tag-1 receipt.

## Actual heights and selector periods

The known-divisor cut is $1588372<s\le471315330545295571$.
Write $E=Fs$, $e=Ep$. A true candidate has $ek=N$ and $p$ prime
with $p\mid R_{32}$. All 108 pinned lanes and 2,808,305,974 projected
addresses are covered. The least and greatest lane addresses are
checked against the original $e$ bounds, including the predecessor
and successor clipping tests. The $k$ cut is checked via
$k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$, which implies both
quotient bounds at every lane address. The step preserves the
original sign, depth-nine residue and owner order.

The order is $7344=432\cdot17$ and the phase modulus is $32\cdot3^{19}$.
The lane is fixed at $p=1\bmod17$. The verifier checks directly that
the step is coprime to 19 and that the actual first nineteen
index residues of $p$ form a permutation modulo 19. It reads the
allowed mod-19 residues by evaluating every one. Seventeen lanes
fail the fixed mod-17 mask and the other 91 have nonempty masks
at every selector.

For native $s=1893137=17\cdot193\cdot577$, index 1 fails the mod-19
condition at a unit address, while index 223453 passes all masks.
That latter point, $p=72318370689451414186849$, passes the two
height tests and signed congruences, and fails the exact quotient
and stock tests. The original archived exact quotient at phase
$j=2$ fails both integer-square tests.

## Independent wheel and stock checks

For a selector prime $\ell<B$, let $a$ be the exact $\ell$-part of
$E$. The equality $ek=N$ for a genuine candidate gives
$k d=N/a\bmod\ell$ with $d=(E/a)p\bmod\ell$ a unit. The first
path solves this congruence by inversion and reads the two
original square residues $\sigma-T^2$ and $\sigma+52A-T^2$ with
$T=gk-13He$. The independent path forms
$w=g(N/a)-13H(Ep)d$ and reads $\sigma d^2-w^2$ and
$(\sigma+52A)d^2-w^2$. The two reads differ by multiplication by
a unit square in their respective residue tests. The justification
uses only the actual small selector primes, and the stock fold
uses integer gcd against the composite stock.

The primary incremental CRT wheel walks the full lanes. The
independent CRT-idempotent wheel includes the moving selector 19
and reads the masks at the actual origins of 195 half-open pieces.
Each non-singleton lane is split at its midpoint. The cursor test
requires each piece to begin at the previous end, starting at
zero and ending at the exact lane length. The second path directly
recomputes cleared masks at each piece origin and checks agreement
with translated primary masks. At $s=1893137$ the second piece
starts at index 1229934294. Its local index 1 passes mod 19
and an unshifted copy of the first mask would reject it.

The two wheels visit 6,879,146 and 20,319,321 indices before their
tail tests. They agree on all 37,654 survivors. The individual gcds,
the gcd of their direct integer product, and the gcd of the modular
fold against the exact 3,557-bit $R_{32}$ are all 1. A genuine prime
from the sector would divide both the stock and the product.

At the actual interior survivor $j=223453$ on the $s=1893137$
lane, the verifier rejects a one-index gap and a one-index
overlap. Dropping that survivor changes the survivor digest
even though the shortened product still has gcd 1. Dropping
the final singleton lane changes the raw lane digest. Every
lane, piece and survivor list is bound in the receipt.

Both tags for owners 29, 30 and 31 remain open. The prior
owner-32 tag-1 receipt and owner-33 and owner-35 receipts retain
their existing scope. The original data come from the
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and the [pinned signed handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Cold replay

Use Python 3.9 or newer and the standard library. In a clean
directory, apply the exact predecessor files and this patch.
Replay compares the regenerated receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py /path/to/D13-high-s-owner33-tag17.patch
git apply --include=audit_owner32_tag1.py --include=OWNER32-TAG1.receipt.json \
  /path/to/D13-high-s-owner32-tag1.patch
git apply /path/to/D13-high-s-owner32-tag17.patch
bash replay-owner32-tag17.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
