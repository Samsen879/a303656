# Fixed-U j=9 high-s owner 30, signed tag 17

This exact audit excludes owner 30 with original $e\bmod96=17$
in the fixed-$U$, $j=9$, high-$s$ one-prime complement at receiver
tag 1694572635. It uses the inherited witness-to-quotient
implication, pure-stock exclusion and prime floor $B=296728550909$.
The ordered inventory of 3,260 known divisors, the twelve-sector
lane inventory and the preceding owner-31 tag-17 receipt are pinned.
The verifier reconstructs the actual reduced 1,351-bit $R_{30}$.

## Workload selection and actual heights

For each still-open sector the scheduler reads the masks on the
frozen lanes. For a wheel admitting $a$ offsets per period $D$
and lane length $n$, the charge $a(2+\lfloor n/D\rfloor)$ counts
one construction of the offsets and bounds the visits by one
clipped block plus the full periods. The verifier minimizes this
charge within each catalogue and adds the two whole-lane scores.
Only the selected sector is enumerated. The alternate execution
may subsequently split a lane into pieces and choose the wheel
again on each piece.

| Owner | Tag | Combined whole-lane work bound |
| --- | ---: | ---: |
| 30 | 17 | 27,978,032 |
| 29 | 17 | 31,822,296 |
| 30 | 1 | 48,143,684 |
| 29 | 1 | 60,596,068 |

Keep $1588372<s\le471315330545295571$, $E=Fs$, $e=Ep$ and the
original quotient $ek=N$. A genuine candidate from this sector
has prime $p\mid R_{30}$. The audit covers 298 frozen signed lanes
with 3,299,354,201 projected addresses. It checks both original
$e$ endpoints and the predecessor/successor clipping. It checks
$k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$ on each increasing
lane, which gives both original $k$ bounds for an exact quotient.
At each endpoint, the signed residue and the original lower
radicand modulo $3^{19}$ are checked. The latter is
$\sigma-(13He)^2=3^{18}\bmod3^{19}$ since the source has
$g=0\bmod3^{19}$.

## Actual mask geometry and two exact reads

The owner-30 order is $2736=144\cdot19$. Its lcm with the signed
phase modulus is 706,654,971,936. All projected addresses have
$p=1\bmod19$ and the lane step is a unit modulo 17. The verifier
reads the period-one mod-19 mask and checks that the first
seventeen actual $p$ residues are a permutation modulo 17.
Sixty-seven lanes fail the fixed mod-19 test. All 231 others
have nonempty masks at every selector.

On the native $s=23229617$ lane, index 1 is a unit that fails
mod 17, while index 127519 in the same lane passes all masks.
Both have $p=1\bmod19$. The native all-mask projection control
at $s=1893137$, index 4171, has $p=72318232354041837757441$.
It satisfies both cuts, the signed root and the owner order,
and fails exact quotient and actual stock membership. The
separate archived exact quotient in phase $j=2$ fails both
original integer-square tests.

At each selector prime $\ell<B$, put $a$ equal to the exact
$\ell$-part of $E$ and $d=(E/a)p\bmod\ell$. For an actual
prime in range the exact quotient gives $kd=N/a\bmod\ell$ with
$d$ a unit. The primary path uses the inverse of $d$ to read
the two original square residues $\sigma-T^2$ and
$\sigma+52A-T^2$, where $T=gk-13He$. The independent path
reads $\sigma d^2-w^2$ and $(\sigma+52A)d^2-w^2$ with
$w=g(N/a)-13H(Ep)d\bmod\ell$. Multiplication by the unit square
$d^2$ gives the same two necessary square tests.

The primary incremental CRT wheel runs on each full lane.
The independent CRT-idempotent wheel includes the moving mod-17
mask and reconstructs cleared masks at the actual origins of
478 half-open pieces. A cursor check binds the entire pinned
lane from zero to its end. The second piece on the $s=1893137$
lane starts at index 1100467526. Its local index 14 passes
the actual mod-17 mask and fails an unshifted copy of the first
mask. All remaining selector masks are applied as tail tests.

## Exact stock result and omissions

The wheels visit 7,115,541 and 19,576,558 indices before their
tail tests and agree on every surviving index. All 45,886 survivors
have individual gcd 1 with the exact reduced owner-30 stock.
The direct product and rolling modular fold agree modulo
that stock, and both give gcd 1. A real stock prime in the
sector would divide this product.

At the actual interior survivor on the $s=1893137$ lane,
index 4171, the checker rejects a one-index gap and a
one-index overlap. Removing that survivor changes the survivor
digest while the shortened product still has gcd 1. Removing
the last singleton lane changes the raw lane digest. Every
raw lane, tile and surviving list is bound in the receipt.

Both tags for owner 29 and tag 1 for owner 30 remain open.
The original arithmetic and both height cuts are tied to the
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and the [pinned signed handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Clean replay

Use Python 3.9 or newer and the standard library. In an empty
directory apply the exact predecessor files and this patch.
Replay regenerates the full numerical receipt and compares
it byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py /path/to/D13-high-s-owner33-tag17.patch
git apply --include=audit_owner32_tag1.py /path/to/D13-high-s-owner32-tag1.patch
git apply --include=audit_owner31_tag1.py /path/to/D13-high-s-owner31-tag1.patch
git apply --include=OWNER31-TAG17.receipt.json /path/to/D13-high-s-owner31-tag17.patch
git apply /path/to/D13-high-s-owner30-tag17.patch
bash replay-owner30-tag17.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
