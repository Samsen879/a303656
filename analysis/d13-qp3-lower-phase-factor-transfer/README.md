# Lower-phase fixed-U D13 low-s qp3 certificates

The receiver is 1694572635 on frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d`. The scope is the
original positive R, negative L, high-t bridge with blocks 34
and 36 out of k, F = q*p3, and the 74 literal low-s signed keys.
The [published cross-phase ledger #2719](https://github.com/Samsen879/a303656/pull/2719)
at `c42976d300689c1856d59dd350be30a519c54f29` gives necessary
projection counts for these phases. Its proof supplies the
shared bands and the shallow mod-27 distinction.
The [#2757 phase record](https://github.com/Samsen879/a303656/pull/2757)
and [#2947 closure](https://github.com/Samsen879/a303656/pull/2947)
identify their respective j=12 and j=10 scopes. The new
certificates here cover j=1 through j=8.

| Original phase | Empty | Nonempty excluded | Still open in this certificate |
|---|---:|---:|---:|
| Each of j=1 through j=6 | 5 | 14 | 55 |
| j=7 | 5 | 15 | 54 |
| j=8 | 5 | 15 | 54 |

The union has 592 original signed windows, 40 empty windows,
114 nonempty exclusions, and 438 windows left open by this
certificate. Counts concern these fixed-U windows. All original
divisibility, height, orientation and square equations remain in
force.

## Phase-independent factor coverage

The already certified unit products from [#3016](https://github.com/Samsen879/a303656/pull/3016)
at `1a43c693f52966548e453250017e3fd3d3be2db7` exclude the
literal factor addresses in their block-30, 31 and 33 progressions.
A prime in the same exact stock, residue and certified interval
is excluded independently of the phase of the full product.
The transfer reconstructs each phase's own product residue and
checks its archived allocation labels, rather than importing
a complete signed window.

For a signed key s and phi, E=Fs. The inclusive physical quotient
range is ceil(EL/E) through floor(EU/E). A genuine residual u
is one or two primes since F*B^3>EU, E<EL,
B=296728550909, and its residual stock is disjoint from E.
The signed phase residue is

    u = rho_phi*(1+3^(2*j))/E mod 3^(2*j+1).

The residue mod 9 is independent of j. The residue mod 27 is
stable starting at j=2. Only j=1 needs its literal shallow
allocation table. In fact for (193,1), state 2, that table
contains (32,33), which the deeper table omits. Each phase
uses its own height-clipped residue progression and every
count is recomputed by integer division. Refining a factor
slot to its residue class gives an exact minimum even when
the prior unit cover covers only its initial segment.

The old block-31, 30 and 33 certificates are used as sealed
premises. Their byte pins, exact prefixed ranges, original
ownership, and order identities are authenticated by the
[#3021 transfer source](https://github.com/Samsen879/a303656/pull/3021)
at `afce35094cbf8d84491ebf1eda56d9ed6b516f84`.
The transfer enumerates only archived bands and allocation
labels. The floor refinement can remove an orientation
even if another surviving orientation keeps the same whole
projected band. The generic receipt records an actual such
control at (1,17), state 20.

## Exact new corner for (1,17) in j=7 and j=8

Both phases have precisely the same two genuine unordered
residual allocations (30,31) and (31,33). Their original
signed bands impose u=5 mod 9 and u=17 mod 32. In a two-slot
product pq the other block is 1 mod 9 and 32, so the block-31
factor is 56849 mod 93024. Its pinned unit cover raises the
first possible value to q0=373968869179217. This exceeds
sqrt(U) at the true U=139852715053901899673197607380,
eliminating every orientation where block 31 is smaller.

For the smaller block-30 or block-33 factor, its original
order and the actual band residue mod 17 specify an exact
slot class. The prior product cover raises its least value
to p0. This leaves the larger factor in the short progression
from q0 through floor(U/p0). There are at most 117,003 cofactor
columns over all eight bands and both smaller-block choices.
The verifier solves just one linear congruence in each column.
For the exact signed class u=r mod D_j, p must lie in the
CRT intersection of its slot class and r/q mod D_j. The
integer interval is max(p0,ceil(L_band/q)) through
min(q,floor(U_band/q)). Each column contains at most one
point at j=7 and j=8. The primary engine fixes the larger
factor. The independent engine fixes the smaller factor
and solves a different linear congruence for the other slot.

| Phase | Original projected addresses for (1,17) | Exact stock-labelled corner records | Actual stock pairs |
|---|---:|---:|---:|
| 7 | 158,823,716,773,484,490 | 168 | 0 |
| 8 | 17,647,079,641,498,276 | 21 | 0 |

The 168 and 21 records keep their original allocation labels.
They represent 131 and 18 distinct bare integer pairs: some
pairs qualify for two arithmetic block labels before the stock
test. Deduplication by the bare pair alone is not valid for
stock verification.

Every remaining factor was directly tested against its own
native stock. The aggregate products at all three blocks
also have gcd 1. The two original square tests are present
in the literal quotient branch if any two factors divide.
The two actual seven-row anchors 1694572635 and 337744603
are independently checked by the pinned receiver source.

The j=7 pair with p=373968802883809 and q=373968887504945
is a positive arithmetic-projection control. Its actual
signed phase fails at j=8. At j=8 the separate open key
(55777,1) retains 2,214,704,223,792 projected addresses.
Its recorded native in-height coordinate has nonzero N mod e.
The new corner exclusions leave 26,130,900,011,817,754
necessary projected addresses across all remaining j=8 keys.

## Portable replay

Use the original inputs named by
[#3021's INPUTS.md](https://github.com/Samsen879/a303656/pull/3021/files).
Place its published `replay.py` alongside the inputs as
`scope-replay.py`, SHA-256 beginning 811620391e0a8e869.
Add `singleton-replay.py` from [#3024](https://github.com/Samsen879/a303656/pull/3024),
SHA-256 beginning 4a239447ac776302. Supply the native receiver
`replay.py` from [#3038](https://github.com/Samsen879/a303656/pull/3038)
with SHA-256 beginning 12ac5d2777da5790. The checker verifies
the full pins. Run from this directory with Python 3.11+.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs | cmp - receipt.json
python3 -B corner.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py | cmp - corner.json
python3 -B verify_corner.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
```

The per-window ledger uses hashes of the surviving orientation
lists. The replay reconstructs the lists from the genuine bands.
The second and third commands preserve both signed endpoints
and agree exactly on every residual corner pair.

Additional root check: `python3 -I -B root_check.py | cmp ROOT_CHECK.txt -`.
