# Fixed-U j=9 high-s owner 33, signed tag 17

Under the inherited witness-to-quotient implication, pure-stock
exclusion and prime floor $B=296728550909$, the owner-33 sector
with original $e\bmod96=17$ is excluded. The receiver, exact
quotient, physical heights and square conditions are those of the
frozen high-$s$ one-prime audit. The same 3,260 divisors and the
ordered digest of the same twelve projected sectors are regenerated
from the original pinned sources. The prior owner-33 tag-1 receipt
fixes the immediately preceding nine-sector open inventory and the
identical reduced stock.

## Exact lane bounds and local equations

Keep $1588372<s\le471315330545295571$, $E=Fs$ and $e=Ep$.
There are 101 original lanes with 2,512,694,805 addresses in the
pinned tag-17 projection. The endpoints of each nonempty lane are
checked in the physical $e$ cut and against both quotient bounds.
For positive $e$ and $N$, the $k$ cut for $ek=N$ is equivalent to
$k_{\min}e\le N\le k_{\max}e$. On an increasing lane it suffices
to check the left inequality at the largest $e$ and the right
inequality at the smallest $e$. The adjacent predecessor and
successor are outside the clipped interval. The step preserves
the signed tag, the depth-nine residue and the owner order.

The owner order is $8208=432\cdot19$, so $p=1\bmod19$ throughout
the signed lane. Its step is a unit modulo 17. Therefore the
mod-19 mask has period one and the mod-17 mask tests all seventeen
index residues. Nineteen lanes fail the forced mod-19 test. The
other 82 have nonempty masks at all selectors.

The original radicands are $\sigma-T^2$ and $\sigma+52A-T^2$
with $T=gk-13He$. The primary path cancels the exact selector
prime power of $E$ before using the inverse of the remaining
unit. The alternate path multiplies both radicands by the square
of that unit and uses the cleared trace congruence. It directly
checks that the permitted residues of every mask agree, including
at marked 17. These are necessary tests for the two original
integer-square witnesses. The native projection control at
$s=1893137$, index 4171, passes them with
$p=72318232354041837757441$. The exact quotient and stock membership
fail there. The separate archived exact quotient at phase $j=2$
still fails both integer-square tests.

## Owner-dependent wheels and stock fold

The primary path chooses a wheel for each live lane from a fixed
catalogue, using the product of admitted residue counts and the
lane length to bound offset construction and clipped visits.
The second catalogue always includes the moving mod-17 mask.
Mod 19 stays outside both wheels as a forced test. More precisely,
for $a$ accepted offsets, period $D$ and length $n$, the choice
minimizes $a(2+\lfloor n/D\rfloor)$ within its catalogue. This
charges one set of offsets to construction and bounds visits by
one clipped block plus the full periods.

Every selected period is a distinct selector prime. Therefore
incremental CRT and the independent CRT-idempotent construction
give exactly one offset for every admitted residue tuple. The
primary path walks successive clipped periods. The alternate
path walks each allowed offset's progression separately. Every
omitted selector is still applied as a tail test. The receipt
requires agreement of the complete survivor list lane by lane.
The resulting primary and alternate wheels visit 6,598,775 and
23,547,843 indices before the tail tests.

All 43,748 surviving addresses have individual gcd 1 with the
exact reduced 4,074-bit owner stock. The residue of their direct
integer product and the rolling modular fold agree, and both
give gcd 1. Any genuine prime dividing the stock and occurring
in the sector would divide that product.

All 101 lanes are bound in order, including the final one-address
lane. Dropping that lane changes the lane digest. Dropping the
actual last survivor changes the survivor digest even though the
shortened product also has gcd 1. The two controls distinguish
complete coverage from the stock unit check.

Both tags for owners 29, 30, 31 and 32 remain open. The owner-35
receipts and the preceding owner-33 tag-1 receipt keep their
prior scope. See the [archived caps](https://github.com/Samsen879/a303656/pull/2691)
and the [pinned signed handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Cold replay

Use Python 3.9 or newer and the standard library. In an empty
directory apply the exact predecessor source files and receipt
and then this patch. Replay compares the regenerated numerical
receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=OWNER33-TAG1.receipt.json /path/to/D13-high-s-owner33-tag1.patch
git apply /path/to/D13-high-s-owner33-tag17.patch
bash replay-owner33-tag17.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
