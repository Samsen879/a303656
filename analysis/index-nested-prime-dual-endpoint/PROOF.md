# A303656 index delta — nested-prime signed endpoints, #769 to #773

## Governing hypothesis and exact transport

Fix a physical progression n=a+B k with B>0 and a periodic function F
of k of period Q. Let P divide Q and write m=Q/P. Define the projected
weight Fbar(k) as m^(-1) sum_i F(k+iP), i=0,...,m-1. The two exact
indices for X<n<=2X are

    l(X)=floor((X-a)/B)+1, u(X)=floor((2X-a)/B)+1,

so the active k range is [l,u). Define D_F(X) as the sum on that
range of F minus its common-period mean, multiplied by the number
of active k: equivalently D_F = sum F - (u-l)*mean(F).

If m is odd, for every real X for which the compared windows are
in scope,

    mean_i D_F(X+B*iP) = D_Fbar(X).

Indeed the centered prefix H(z)=sum_(0<=k<z)(F(k)-mean(F)), extended
periodically to integer z, has period Q. The two moving indices are
l+iP and u+2iP. They each run once through their corresponding
fibre modulo P because 2 is invertible modulo m. The projected
prefix Hbar has first difference Fbar-mean(F), which proves the
identity. No coprimality of P and m is needed. For even m the upper
average lands on one fibre modulo 2P, so the same formula needs an
additional upper-end correction.

This is an exact extension of the endpoint projection in #773:
even if the high coordinates deepen a prime already present in P,
one may project the actual F. For a fixed label pair, one may also
multiply the existing #773 square by an additional necessary
#769 valuation pass indicator to obtain such an F. The pair is
kept fixed in every translated window. None of these identities
allows replacing the projected conditional weight by a constant
global mask density. If a normalized conditional comparison is
wanted, aggregate the raw corrections first and then divide by
the sum of the literal sample counts. In #553 the outer slice
denominator is floor((2X-4)/216)-floor((X-4)/216); the active
a mod 432 contribution uses u-l above. There is no substitution
of X or of a nominal half-slice count for these exact counts.

## One genuine original pair

Use the #769 labels (c,d)=(3,19),(17,21), hence s=19073486328152
and t=476837287343288, with common residue 8 mod 16 and active a=220.
The original h=(t-s)/4 has v_7(h)=3. Keep #773's exact v_p=1
amplitude W for p=7 and 11. Add the necessary exclusion of
v_7(n-s)=3 or v_7(n-t)=3 by multiplying W^2 by its pass indicator.
Since v_7(h)=3, the newly forbidden union is exactly n=t mod 343.
The periods are P=5929 and Q=41503=7P. In the low k fibre the
projected new weight is

    Fbar(k) = W(k)^2 * (1 - 1_{k=38 mod 49}/7).

All other low fibres retain the old weight. Thus the mask, whose
unconditional pass fraction is 342/343, cannot be detached.
Even multiplying the old signed remainder by the exact ratio of
the two CRT means produces an incorrect signed remainder.

With X=432Z+xi and Z=1103790048284+r+iP for i=0,...,6, all actual
windows have X>t. The displayed representative brackets reduce
the two large endpoints modulo full periods without rounding.

| r | xi | Representative k bracket | Old centered sum | New average |
|---:|---:|---|---:|---:|
| 31 | 439/4 | [31,62) | -5639110/34445161 | -2641339178/11814690223 |
| 31 | 441/4 | [31,63) | 793314/34445161 | -403382635/11814690223 |
| 92 | 879/4 | [92,185) | 5679299/34445161 | 3202251991/11814690223 |
| 92 | 881/4 | [93,185) | -753125/34445161 | 964295448/11814690223 |

The first two rows isolate the upper atom, and the last two the
lower atom. The checker uses both complete finite period profiles
and direct shifted-window sums for each of the seven high classes.
The two highlighted crossings in sign are for the centered
one-pair certificate, not the normalized #553 aggregate.

## Index scope and replay

#553 gives the ordered, shared-label family. #769 gives the native
valuation gate, and #773 gives the amplitude and the previous
coprime-odd projection formulation. This is a fresh exact
nested-prime transfer plus one native pair control. It does not
recompute Wave 459's label-family sums, reprice a growing-support
ledger, or improve the leading coefficient or any indexed onset.
The #367 limsup-to-effective issue and its cited o(1) estimates are
unchanged by this edge.

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

Optional source authentication: copy the three immutable public
files in ANCHORS.json to a flat folder with their replay_filename
names and add --source-dir DIR. This validates the source bytes
before the standalone arithmetic.
