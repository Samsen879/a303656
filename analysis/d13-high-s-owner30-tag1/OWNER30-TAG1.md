# Fixed-U j=9 high-s owner 30, signed tag 1

The original owner-30 tag-1 sector is excluded in the fixed-$U$,
$j=9$, high-$s$ one-prime complement at receiver tag 1694572635.
The result uses the inherited witness-to-quotient implication,
prime floor $B=296728550909$ and pure-stock exclusion. The ledger
moves from open sectors (29,1) and (30,1) to just (29,1).
Both tags of owner 30 now have their own exact receipts.

## Archive provenance

Use the original order-caps archive from the [archived caps source](https://github.com/Samsen879/a303656/pull/2691)
and the exact [signed height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).
The reader follows the unique nested archive chain to the common
bridge, pins the shallow receiver archive, and validates the
axes, bridge, compact stock and archived Pocklington proof table.
The proof table is read as data. Its prime claims are replayed by
the pinned Python dependency. The receiver and both original
height cuts are reconstructed from the pinned data. The signed
handoff checks the reduced quotient numerator and physical $e$
endpoints. The receipt records both physical $k$ endpoint digests.
Numerical digests use lowercase hexadecimal without a prefix.

| Input or derived identity | SHA-256 |
| --- | --- |
| Order-caps archive | 0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957 |
| Original signed handoff | 06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65 |
| Nested common bridge archive | 47593b43b9001c0b91a80c76a91ccd1394d0e0c363806c3e520d0c57cd2a545e |
| Nested shallow receiver archive | c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d |
| axes.json | 9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88 |
| bridge_case.json | a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6 |
| compact_stock.txt | 5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6 |
| verify_divisor_gap.py | 5efc8aa928224b913881caca51c09f2f3ac7511492dabf8c6352fce7694b163b |
| Original numerator $N$ | fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2 |
| Original lower $k$ endpoint | 08031f4bd6deb265897667352db4349fbd813e9412c2864e4658a2357ec07f8a |
| Original upper $k$ endpoint | 744419e4c0d0ca4c2a70dd0d4e99398d3c5603f92f66cd5365cc9e5cd5216ab6 |
| Reduced owner-30 stock $R_{30}$ | 3dbb2024a03a3b6a9c964c844e06471a74bd83e25432e28ca212c59d7dfcc552 |
| Previous owner-29 tag-17 receipt | 7146c8f203deaf9870643427f25437b1511d2e0135cfcec567b0f217be39c87d |

The common 3,260-divisor and twelve-sector lane digests are also
checked. The archive paths are read only during the audit.

## Exact workload and physical projection

The two remaining sectors are ranked by exact clipped wheel visits
before tail tests, using the same per-lane and per-piece wheel plans.
For $a$ allowed offsets in period $D$ and length $n=qD+r$, the
count is $qa$ plus the number of allowed offsets below $r$.
This is a scan-work count for the declared plans. The planner
counts offsets and clipped indices without applying stock tests to
the other sector.

| Owner | Tag | Whole-lane visits | Alternate visits | Combined |
| --- | ---: | ---: | ---: | ---: |
| 30 | 1 | 16,332,668 | 30,258,583 | 46,591,251 |
| 29 | 1 | 17,872,989 | 40,836,939 | 58,709,928 |

Keep $1588372<s\le471315330545295571$, $E=Fs$, $e=Ep$ and
the original $ek=N$. The selected sector has 416 signed lanes
and 7,949,121,285 raw projected addresses. For every lane the
checker verifies both physical $e$ endpoints, clipping against
the adjacent addresses and the exact quotient cut through
$k_{\min}e_{\max}\le N\le k_{\max}e_{\min}$. At each endpoint,
it verifies $e\bmod96=1$, $e=390121420\bmod3^{19}$, and the
original depth-nine lower radicand residue $3^{18}$. This last
check uses $g=0\bmod3^{19}$ for the original trace $T=gk-13He$.

On the native $s=1886881$ lane, the actual step predecessor has
$e<e_{\min}$ and would have $k>k_{\max}$ for an exact quotient.
The actual successor has $e>e_{\max}$ and would have
$k<k_{\min}$. Both strict failures are checked by integer
cross multiplication. The real adjacent addresses and both
in-range endpoints are recorded in the receipt.

## Native masks and complete stock product

The owner order is $2736=144\cdot19$. The verified phase step
is 706,654,971,936, which fixes $p=1\bmod19$ and is a unit
modulo 17. The checker reads the fixed period-one mod-19 test
and verifies a complete seventeen-index permutation for mod 17
on each lane. Ninety-seven lanes fail the fixed test. All 319
others have nonempty masks at every selector.

For each selector prime $\ell<B$, let $a$ be the exact $\ell$-part
of $E$. An actual candidate has a unit $d=(E/a)p\bmod\ell$ and
$kd=N/a\bmod\ell$. The first path inverts $d$ and reads the
original two square residues $\sigma-T^2$ and $\sigma+52A-T^2$.
The alternate path uses $w=g(N/a)-13H(Ep)d\bmod\ell$ and tests
$\sigma d^2-w^2$ and $(\sigma+52A)d^2-w^2$. A unit square
preserves both local conditions.

The primary path walks an incremental CRT wheel on the whole
lane. The alternate CRT-idempotent path includes the moving
mod-17 selector and recomputes the cleared masks at the true
origins of 675 half-open pieces. Each lane's pieces are checked
to start at zero, meet exactly and cover its full length. Both
paths agree on the complete ordered survivors for every lane
and reproduce the planned exact visit counts.

All 70,952 survivors have individual gcd 1 with the exact
reduced 1,351-bit stock $R_{30}$. Their exact product and the
modular fold agree modulo $R_{30}$ and both give gcd 1. A genuine
prime in this sector would divide both the product and $R_{30}$.

The native moving-gate control uses $s=1886881$. Its index 0
is a unit that fails mod 17, and index 62516 passes all masks.
That latter projected address satisfies both cuts but fails the
exact quotient and stock membership. The archived exact quotient
in phase $j=2$ fails both original integer-square tests.
A second-tile control catches an unshifted mod-17 mask.

The checker rejects a one-index gap or overlap at the actual
interior survivor $j=62516$. Omitting that survivor changes its
digest even though the shortened product remains a unit.
Omitting the last singleton lane changes the raw-lane digest.
Owner 29 tag 1 is the sole open sector in this conditional ledger.

## Clean replay

Use Python 3.9 or newer and its standard library. In an empty
directory apply the exact predecessor files and this patch.
Replay authenticates the files, reconstructs the archive data
and compares the complete generated receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py /path/to/D13-high-s-owner35-tag1.patch
git apply --include=audit_owner33_tag17.py /path/to/D13-high-s-owner33-tag17.patch
git apply --include=audit_owner32_tag1.py /path/to/D13-high-s-owner32-tag1.patch
git apply --include=audit_owner31_tag1.py /path/to/D13-high-s-owner31-tag1.patch
git apply --include=audit_owner30_tag17.py /path/to/D13-high-s-owner30-tag17.patch
git apply --include=audit_owner29_tag17.py --include=OWNER29-TAG17.receipt.json \
  /path/to/D13-high-s-owner29-tag17.patch
git apply /path/to/D13-high-s-owner30-tag1.patch
bash replay-owner30-tag1.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
