# A303656 index delta — aggregate the shared-prime 7^3 endpoint correction

This delimits the #769 to #773 edge. Start with #773's fixed amplitude
W_{s,t} for v_p=1 at p=7,11 and multiply W_{s,t}^2 by the additional
necessary mask that neither n-s nor n-t has v_7=3. There is no
re-optimization of the old amplitude. Let P=7^2*11^2=5929 and
Q=7^4*11^2. Keep the original #553 ordered labels, their two active
classes a=4,220, and both physical endpoints.

## Exact conditional mask

The old joint single-label histogram H(z) counts
27*9^u+5*25^v modulo P, with the original exponents odd and the
first exponent at least 3. The two complete low orders are 105
and 1155. At 7, v_7(9^3-1)=1, so the order of 9 on 7^4 is 3*7^3.
Its order on 11^2 is 5. Thus the order on Q is 5145=49*105.
Once u modulo 105 and the support parity of u are fixed, the
successive u+210j, 0<=j<49, run over precisely the 49 possible
higher lifts of the base-3 value in its low fibre. The 5-axis can
be fixed throughout. Hence the same uniformity holds after
conditioning on the total low label z, retaining the actual
reads modulo 49 and 121 simultaneously. The modulo-16 label
support is fixed by the parities of u,v, which this step preserves.

For each fixed target n, the event v_7(n-z_high)=3 is impossible
unless n=z mod 49. Inside that low fibre exactly 6 of the 49 lifts
are forbidden (seven divisible by 7^3, one of those divisible by
7^4). Thus the correct single-label weight is

    H_n(z) = H(z) * (1 - (6/49)*1_{n=z mod 49}).

The two independent whole-label addresses in the limiting
ordered-pair law receive the product of their two weights.
Independence here is between the two stationary label addresses.
Each label still has its joint 7 and 11 reads. At a fixed n, W
depends only on the two low labels, so the high gate is integrated
out exactly by these two factors. This is after label aggregation;
for a fixed literal pair its mask need not have this weight.

The existing #773 pair formula is unchanged: condition on the two
capped valuations of t-s, and expand W^2 in the two pair pass
indicators. With H_n in place of H, each pair pass indicator
deletes precisely those *single-label* bins that fail its v_p=1
gate, before squaring projected counts. The changed CRT mean can
also be recovered from H: within each capped valuation type
integrate the same factors over the 49 and 121 target residues
using CRT. The replay therefore uses the old 4,620 nonzero bins
and 121,275 single-label addresses. It builds no higher joint
label histogram and enumerates no full ordered label family.

## Real endpoint limit

For X=432Z, active n=a+432k satisfies the actual half-open cut
X<n<=2X exactly for Z<=k<2Z. The centered discrepancy for each pair
is its sum of the new weight minus (the actual active count times
that pair's full-Q mean). Complete Q periods cancel. Fix a residue
of Z modulo Q. The normalized pair average of the resulting bounded
endpoint function converges by the original #553/#773 finite-period
label law. The parity split selects active a=4 and 220 equally;
same-axis and same-value exclusions are lower order on the original
M_X^2 scale. This step preserves the literal label cutoff at 2X.

After that label average the expected centered function of k is
already P-periodic, by the conditional high-lift calculation.
Therefore for each high residue Z mod Q over a fixed r mod P its
endpoint function reduces to the same representative cut
[r,2r). There are only 49 high residues, so the normalized limit
holds along the whole class Z=r mod P, without averaging over
starts. This is a limiting label-averaged statement; a finite
one-pair or finite-sample law still has genuine high-bit dependence.

With the #773 normalization the new limit is E_new(r)/32, where
E_new is computed using the reweighted low histogram and new CRT
mean. Exact floor receipts:

| r | floor(10^12 E_old(r)) | floor(10^12 E_new(r)) | floor(10^12 (E_new-E_old)) |
|---:|---:|---:|---:|
| 1 | -98551154269 | -100307383914 | -1756229646 |
| 2 | 20372271225 | 22008308694 | 1636037468 |

The checker also tests the original #769 common-root labels
(3,19),(17,21). Lifting each first exponent by 420j gives two
literal sets of admissible ordered label choices. At the affected
target fibre each has 43 allowed lifts out of 49. The label pair
always has different axes; equality of their actual numerical
labels would force a multiple of 3^3 to divide 5^21-5^19,
which has 3-adic valuation 1.

These are signed lower-order endpoint limits for this fixed hybrid
majorant. They make no claim about a new leading coefficient, an
effective threshold, exception density, or the separate #367
limsup theorem. No GitHub changes.

## Replay

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

For optional byte authentication, stage the three exact public
sources at their ANCHORS.json replay filenames and add
--source-dir DIR. They are read and Git-blob verified but not run.
