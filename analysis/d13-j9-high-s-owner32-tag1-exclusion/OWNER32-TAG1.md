# Fixed-U j=9 high-s owner 32, signed tag 1

This receipt excludes the original $e\bmod96=1$ sector of owner
32 in the fixed-$U$, $j=9$, high-$s$ one-prime complement. It
uses the inherited witness-to-quotient implication, prime floor
$B=296728550909$ and pure-stock exclusion at receiver tag 1694572635.
The checker retains the frozen 3,260-divisor inventory, both
physical height cuts and the original congruence and square data.
The prior owner-33 tag-17 receipt fixes the immediately preceding
eight-sector open set.

## Source bounds and the two gate periods

The raw range is $1588372<s\le471315330545295571$. For $E=Fs$,
$e=Ep$, a true candidate has $ek=N$ and $p\mid R_{32}$ prime.
The checker regenerates all 141 owner-32 tag-1 lanes, with
802,194,407 addresses. It verifies the predecessor and successor
at the clipped ends, and checks that both physical cuts hold on
each increasing lane. In particular, the quotient cut for an
exact $ek=N$ is $k_{\min}e\le N\le k_{\max}e$. The left inequality
is strongest at the largest $e$ and the right inequality at the
smallest $e$.

The native order is $7344=432\cdot17$. The signed phase modulus is
$32\cdot3^{19}$. Thus $p=1\bmod17$ every time and the lane step
is a unit modulo 19. The mod-17 mask is constant within each lane
and the mod-19 mask runs over all nineteen index residues. Fifty
lanes fail the fixed 17 mask and all 91 others have nonempty masks
at all selectors.

On the actual lane $s=11791489$, index 8 fails the mod-19 test
with a unit $p$ at 19. Index 4391 in the same lane passes all
tests. Both addresses have $p=1\bmod17$. This checks that the
19 condition is a moving mask. The index-4391 projected address
$p=11610776942654602137697$ meets both cuts and the signed/order
congruences, and its exact quotient and membership in the reduced
owner stock fail. The separate archived exact quotient in phase
$j=2$ still fails both original integer-square tests.

## Independent reads, partitions and stock gcd

For each selector prime $\ell<B$, remove the exact $\ell$-part
$a$ of $E$ and put $d=(E/a)p\bmod\ell$. The original equality
$ek=N$ gives $kd=N/a\bmod\ell$, with $d$ a unit. The primary
path uses the inverse of $d$ to read the two square residues
$\sigma-T^2$ and $\sigma+52A-T^2$, $T=gk-13He$. The cleared
path uses $w=g(N/a)-13H(Ep)d$ and reads $\sigma d^2-w^2$ and
$(\sigma+52A)d^2-w^2$. These differ from the primary residues by
the same unit square. This preserves the necessary residue tests
for both original integer-square witnesses.

The primary incremental CRT wheel walks each full lane.
The independent CRT-idempotent wheel includes the moving
selector 19 and walks 258 actual half-open pieces. Each lane
is partitioned at its integer midpoint, with singleton lanes
kept as one piece. The second path recomputes cleared masks
at each piece's own first $p$ and compares with the shifted
primary mask. It enumerates each allowed CRT offset's progression
inside the piece and reapplies all remaining selector masks.
The cursor test requires every piece to start at the previous
end and the final end to equal the pinned lane length. Both
paths agree on the ordered list of indices in every lane.

The two wheels visit 1,347,370 and 3,961,943 indices before
their tail tests. All 6,662 surviving addresses have individual
gcd 1 with the reconstructed 3,557-bit $R_{32}$. The direct
integer product agrees with the rolling modular fold and gives
gcd 1. A genuine prime from this sector would occur in that
product and divide $R_{32}$.

At the actual interior survivor with $s=11791489$ and $j=4391$,
the checker rejects a one-index gap and a one-index overlap of
the alternate partition. Removing that survivor changes the
survivor digest while the shortened product still has gcd 1.
Removing the last one-address raw lane also changes the lane
digest. The receipt binds every raw lane, every half-open
piece and every surviving list.

Seven sectors remain open in this ledger. Both tags remain
for owners 29, 30 and 31, and tag 17 remains for owner 32.
The source cuts and prime floor come from the
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Cold replay

Use Python 3.9 or newer and the standard library. In an empty
directory apply the exact predecessor files and then this
patch. Replay compares the whole regenerated receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py --include=OWNER33-TAG17.receipt.json \
  /path/to/D13-high-s-owner33-tag17.patch
git apply /path/to/D13-high-s-owner32-tag1.patch
bash replay-owner32-tag1.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
