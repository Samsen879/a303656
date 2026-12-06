# Fixed-U j=9 high-s owner 29, signed tag 17

The original owner-29 tag-17 sector is excluded in the fixed-$U$,
$j=9$, high-$s$ one-prime complement at receiver tag 1694572635.
The result uses the inherited witness-to-quotient implication,
prime floor $B=296728550909$ and pure-stock exclusion. The verifier
pins the ordered inventory of 3,260 known divisors, all original
signed lanes, the preceding owner-30 tag-17 receipt and the
reconstructed 1,013-bit reduced stock $R_{29}$.

## Exact scan work and the original two height cuts

For each of the three open sectors, the planner selects a primary
whole-lane wheel and an alternate wheel on each planned piece.
Wheel selection within each catalogue charges
$a(2+\lfloor n/D\rfloor)$ for $a$ allowed offsets per period $D$
and lane or piece length $n$. Then it computes the exact number
of indices visited before tail tests. If $n=qD+r$, the number
is $qa$ plus the number of allowed offsets less than $r$.
Translated masks are used at each piece origin. These counts
rank scan work for the stated plans. Wheel construction cost,
runtime and any stock tests in the other two sectors are outside
this ranking.

| Owner | Tag | Primary visits | Alternate visits | Combined |
| --- | ---: | ---: | ---: | ---: |
| 29 | 17 | 9,251,095 | 21,131,328 | 30,382,423 |
| 30 | 1 | 16,332,668 | 30,258,583 | 46,591,251 |
| 29 | 1 | 17,872,989 | 40,836,939 | 58,709,928 |

The selected tag-17 sector has 309 frozen lanes and 3,687,513,529
raw projected addresses. Keep $1588372<s\le471315330545295571$,
$E=Fs$, $e=Ep$ and the original $ek=N$. For every lane the
checker tests the clipped first and last $p$ and their outer
neighbors, and checks the true $e$ bounds at both endpoints.
The original $k$ bounds follow throughout the lane from
$k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$ for an exact
quotient. At both endpoints it checks $e\bmod96=17$,
the exact $772140047$ root modulo $3^{19}$ and the original
lower radicand residue $3^{18}$. The latter uses the source
fact $g=0\bmod3^{19}$ in $T=gk-13He$.

## Native masks and independent replay

The owner order is $2448=144\cdot17$. The signed lane step is
632,270,238,048. All addresses have $p=1\bmod17$. The step is
a unit mod 19, and the first nineteen index residues are checked
to be a permutation modulo 19. The period-one mod-17 mask is
read at residue 1. Forty-eight lanes fail it. All 261 passing
lanes have nonempty masks at every selector.

At a selector prime $\ell<B$, remove the exact $\ell$-part $a$
of $E$ and use $d=(E/a)p\bmod\ell$. A genuine stock prime in
range has $d$ a unit. Its exact quotient implies
$kd=N/a\bmod\ell$. The inverse path reads $\sigma-T^2$ and
$\sigma+52A-T^2$. The cleared path uses
$w=g(N/a)-13H(Ep)d\bmod\ell$ to test
$\sigma d^2-w^2$ and $(\sigma+52A)d^2-w^2$. Multiplying by
the unit square $d^2$ preserves the two necessary square tests.

The primary incremental CRT path walks each whole lane. The
independent CRT-idempotent path keeps the moving mod-19 selector
in its wheel and reconstructs the cleared masks at the actual
origins of 515 half-open pieces. The cursor check requires the
pieces to partition every full pinned lane. The cleared masks
agree with the shifted primary masks and all remaining selectors
are applied after the wheels. The actual visits agree with the
exact planner counts. Both paths give the same ordered list
of survivors in every lane.

## Exact stock product and control cases

All 49,641 survivors have individual gcd 1 with the exact reduced
$R_{29}$. Their direct integer product agrees with the rolling
modular fold and has gcd 1 with the stock. A genuine stock prime
in this sector would divide the product and $R_{29}$.

On the real $s=1893137$ lane, the unit address at index 1 fails
the mod-19 mask. The address at index 223453 passes all masks,
both height cuts and the signed order checks, and fails the
exact quotient and stock membership tests. In the second tile,
starting at index 1229934294, local index 1 passes its actual
mod-19 mask and fails an unshifted copy. The original archived
exact quotient in phase $j=2$ fails both integer-square tests.

The coverage checks reject one-index gaps and overlaps at the
actual interior survivor, index 223453. Removing that survivor
changes the survivor digest although the shortened product still
has gcd 1. Removing the final singleton raw lane changes its
lane digest.

Owner 29 tag 1 and owner 30 tag 1 remain open. The
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
bind the original physical cuts and arithmetic.

## Clean replay

Use Python 3.9 or newer and the standard library. In a clean
directory apply the exact predecessor files and this patch.
Replay regenerates the complete numerical receipt and compares
it byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py /path/to/D13-high-s-owner33-tag17.patch
git apply --include=audit_owner32_tag1.py /path/to/D13-high-s-owner32-tag1.patch
git apply --include=audit_owner31_tag1.py /path/to/D13-high-s-owner31-tag1.patch
git apply --include=audit_owner30_tag17.py --include=OWNER30-TAG17.receipt.json \
  /path/to/D13-high-s-owner30-tag17.patch
git apply /path/to/D13-high-s-owner29-tag17.patch
bash replay-owner29-tag17.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
