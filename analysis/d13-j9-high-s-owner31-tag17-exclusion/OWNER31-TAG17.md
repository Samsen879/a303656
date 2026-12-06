# Fixed-U j=9 high-s owner 31, signed tag 17

This exact receipt excludes the original signed tag 17 of owner 31
in the fixed-$U$, $j=9$, high-$s$ one-prime complement at receiver
tag 1694572635. It uses the inherited witness-to-quotient implication,
pure-stock exclusion and prime floor $B=296728550909$. It pins the
same ordered 3,260-divisor inventory, twelve-sector lane inventory,
reduced owner-31 stock and immediately preceding tag-1 receipt.

## Original roots and both physical heights

The range is $1588372<s\le471315330545295571$. Put $E=Fs$, $e=Ep$.
An actual candidate has $ek=N$ and prime $p\mid R_{31}$. Its original
lower radicand is $\sigma-T^2$, where $T=gk-13He$. The original $g$
is zero modulo $3^{19}$. For $v_3(L)=9$, $L^2=3^{18}\bmod3^{19}$.
So the exact necessary residue is
$\sigma-(13He)^2=3^{18}\bmod3^{19}$.

The checker starts at modulus 1 and exhausts the three possible
lifts of every surviving root at each successive ternary digit.
Every solution modulo the next power must project to one of the
previous solutions, so this derives the complete pair. The roots
are 390121420 for tag 1 and 772140047 for tag 17, selected by the
original sign modulo 3. At both endpoints of every lane the
verifier checks the actual tag modulo 96, the tag-17 root, and
the $3^{18}$ lower radicand residue.

All 1,307 frozen lanes give 1,773,819,105 raw projected addresses.
The verifier checks the original $e$ cut at both endpoints and
the predecessor and successor at the clipped prime bounds.
At every $e$ in an increasing lane, the original $k$ cut for an
exact quotient follows from
$k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$.

The same-sign wrong-depth control keeps the order and both cuts
on the native $s=1886881$ projection. It has tag 17 but uses root
1159560536, where the lower radicand vanishes modulo $3^{19}$.
That root fails the exact depth-nine condition. The separate
archived exact quotient at phase $j=2$ fails both original
integer-square tests.

## Constant masks and exact stock gcd

The native order is $5168=16\cdot17\cdot19$. Its lcm with the signed
modulus $32\cdot3^{19}$ is 12,013,134,522,912. All addresses have
$p=1\bmod17$ and $p=1\bmod19$. Both masks have period one within a
lane. Their decisions are computed from that lane's $E$ and are
checked by direct reads at residue 1. There are native first/last
endpoint controls for each outcome:

| Mod 17 | Mod 19 | Lanes |
| --- | --- | ---: |
| fail | fail | 91 |
| fail | pass | 308 |
| pass | fail | 195 |
| pass | pass | 713 |

The lanes passing both gates contain 920,883,766 projected
addresses. Both wheel catalogues use moving selector primes,
with 17 and 19 kept as constant tests.

For each selector prime $\ell<B$, remove the exact $\ell$-part
$a$ of $E$ and let $d=(E/a)p\bmod\ell$. The exact quotient implies
$kd=N/a\bmod\ell$, with $d$ a unit. The inverse path reads both
original radicands from that quotient. The independent path
checks $\sigma d^2-w^2$ and $(\sigma+52A)d^2-w^2$ with
$w=g(N/a)-13H(Ep)d\bmod\ell$. Scaling by a unit square preserves
each necessary square-residue test.

The first path uses incremental CRT on each whole clipped lane.
The alternate path uses CRT idempotents and recomputes its cleared
masks at the actual origins of 1,879 half-open pieces. It verifies
that the pieces start at zero, share endpoints exactly and end
at the pinned lane length. All remaining masks apply after
each wheel. The ordered survivor lists agree for every lane,
giving 18,006 survivors. Every survivor has individual gcd 1
with the verified reduced 3,635-bit stock. The direct integer
product and modular fold agree and give gcd 1. An actual stock
prime in the sector would divide both the product and stock.

At $s=1886881$, index 83845, the native control passes all masks,
the sign and both height cuts. Its exact quotient and stock
tests fail. Creating a one-index gap or overlap there is
rejected. Omitting that survivor changes the survivor digest
despite the shortened gcd remaining 1. Dropping the last
singleton raw lane changes the lane digest.

Both tags for owners 29 and 30 remain open. The original source
and physical height data are tied to the
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

## Clean independent replay

Use Python 3.9 or newer and its standard library. In an empty
directory apply the exact predecessor sources and receipt and
then this patch. The replay regenerates the complete numerical
receipt and compares it byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py /path/to/D13-high-s-owner33-tag17.patch
git apply --include=audit_owner32_tag1.py /path/to/D13-high-s-owner32-tag1.patch
git apply --include=audit_owner31_tag1.py --include=OWNER31-TAG1.receipt.json \
  /path/to/D13-high-s-owner31-tag1.patch
git apply /path/to/D13-high-s-owner31-tag17.patch
bash replay-owner31-tag17.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
