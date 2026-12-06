# Fixed-U j=9 high-s owner 31, signed tag 1

This exact audit excludes owner 31 with original $e\bmod96=1$
in the fixed-$U$, $j=9$, high-$s$ one-prime complement, under the
inherited witness-to-quotient implication, pure-stock exclusion
and prime floor $B=296728550909$. The receiver remains tag 1694572635.
The audit regenerates and pins the same 3,260 known divisors and
the ordered twelve-sector lane inventory. The owner-32 tag-17
receipt pins the preceding six-sector open set.

## Signed projection and both physical cuts

Keep $1588372<s\le471315330545295571$, $E=Fs$, $e=Ep$ and the
original $ek=N$. A true candidate in this sector has prime
$p\mid R_{31}$. The 1,302 frozen signed lanes contain 1,773,819,121
projected addresses. For each lane the verifier tests the first
and last addresses against the exact original $e$ bounds, with
the adjacent predecessor and successor outside the clipped prime
interval. The original $k$ bounds follow throughout the lane
from $k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$. The step is
the verified lcm of the original signed phase modulus and the
owner order, preserving the tag, depth-nine residue and owner
order congruence.

## The two fixed gates and independent wheels

The native order is $5168=16\cdot17\cdot19$. The signed modulus
is $32\cdot3^{19}$. The resulting step is 12,013,134,522,912.
All candidate addresses in a lane have $p=1\bmod17$ and
$p=1\bmod19$. Each mask is period one within a lane, and its
pass decision depends on that lane's actual $E$. The verifier
checks both decisions directly at residue 1 and against the
inverse and cleared arithmetic. The native lane counts are:

| Mod 17 | Mod 19 | Lanes |
| --- | --- | ---: |
| fail | fail | 89 |
| fail | pass | 309 |
| pass | fail | 194 |
| pass | pass | 710 |

The 710 lanes passing both fixed gates contain 920,883,778
projected addresses. The verifier stores a native first/last
control for each of the four gate outcomes. Mod 17 and mod 19
are applied as constant tests in both paths. Both CRT catalogues
use only the other, genuinely moving selector primes. The
catalogues affect visit cost. Every selector outside the chosen
wheel is still applied as a tail test.

The original square residues are $\sigma-T^2$ and
$\sigma+52A-T^2$ for $T=gk-13He$. For a selector prime $\ell<B$,
let $a$ be the exact $\ell$-part of $E$ and
$d=(E/a)p\bmod\ell$. For a genuine candidate $d$ is a unit and
$kd=N/a\bmod\ell$. The first path inverts $d$. The independent
path reads $\sigma d^2-w^2$ and $(\sigma+52A)d^2-w^2$ with
$w=g(N/a)-13H(Ep)d\bmod\ell$. These reads differ by a unit square,
so both must give the same accepted residues. The cleared code
reduces the exact constants once per prime, after exact removal
of the marked part. It makes no change to the original quotient.

The primary incremental CRT path walks each full clipped lane.
The second path uses CRT idempotents and regenerates the cleared
masks at the actual start of each of 1,872 pieces. A live
nonsingleton lane is split at its midpoint and a rejected or
singleton lane has one piece. A cursor check verifies full
half-open coverage. The two paths visit 3,053,644 and 3,835,139
indices before applying their tail masks. They agree on the
complete ordered surviving indices of every lane.

## Exact stock gcd and controls

There are 17,884 survivors under all local tests. Each has gcd
1 with the actual reduced 3,635-bit stock $R_{31}$. Their direct
integer product and rolling fold agree modulo that stock and
give gcd 1. Any genuine prime in the sector would occur in
this product and divide the same stock.

The all-mask native projection control at $s=1886881$, index
126667, has $p=72559523937950942853601$. It satisfies the signed
and height projections and fails exact quotient and stock
membership. The archived exact quotient at phase $j=2$ still
fails both original integer-square tests. The coverage controls
reject a gap or an overlap at the actual interior survivor
above. Dropping the survivor changes the coverage digest even
though the shortened product still has gcd 1. Dropping the
last singleton lane changes the raw-lane digest.

The open sectors are both tags for owners 29 and 30, and tag 17
for owner 31. The [archived caps](https://github.com/Samsen879/a303656/pull/2691)
and the [pinned signed height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
bind the original source data.

## Cold replay

Use Python 3.9 or newer and its standard library. In a clean
directory apply the exact predecessor files and this patch.
The replay compares the full regenerated numerical receipt
byte-for-byte. The output also agrees with the original run
using the predecessor's unreduced cleared-square implementation.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py /path/to/D13-high-s-owner33-tag17.patch
git apply --include=audit_owner32_tag1.py /path/to/D13-high-s-owner32-tag1.patch
git apply --include=OWNER32-TAG17.receipt.json /path/to/D13-high-s-owner32-tag17.patch
git apply /path/to/D13-high-s-owner31-tag1.patch
bash replay-owner31-tag1.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
