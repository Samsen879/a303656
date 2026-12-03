# Fixed-U j=9 high-s owner 33, signed tag 1

This exact audit excludes owner 33 with original $e\bmod96=1$
in the high-$s$ one-prime complement at receiver tag 1694572635.
It uses the inherited witness-to-quotient implication, pure-stock
exclusion and prime floor $B=296728550909$. The checker reconstructs
the original $e,k$ height cut, stock split, signed depth-nine root
and all 3,260 bounded known divisors. Both old inventory digests
and the prior owner-35/tag-1 receipt bytes are pinned. The raw
range remains $1588372<s\le471315330545295571$.

## Workload and the change of order

The previous signed receipt records all ten open-sector scores
after owner 35. Owner 33, tag 1 has the minimum on that inventory,
20,855,622 clipped primary wheel visits plus 8,516,027 alternate
visits. The checker recomputes these two values for the selected
sector and binds the two counts of every projected sector to the
same frozen inventory.

The owner-33 order is $8208=432\cdot19$. The signed phase modulus
is $32\cdot3^{19}$. Hence at this owner the progression step is a
multiple of 19 and a unit modulo 17. The test at 19 is constant
throughout the lane since $p\equiv1\pmod{19}$. At 17, each full
group of seventeen indices visits all residue classes of $p$.
Of the 134 clipped lanes, 33 fail the forced mod-19 test and
101 pass it. The moving mod-17 test is included even where the
17-part of the known allocation is nontrivial.

At the native $s=11791489$ lane, index 0 fails and index 2 passes
both mod-17 square-residue conditions, with both candidate
addresses units at 17 and fixed to 1 modulo 19. The accepted
indices mod 17 are 2, 3, 7, 8, 12, 13, 14 and 15. This catches
treating the first residue as a lane-wide mod-17 gate.
The separate all-mask projected point at index 157359 has
$p=11610885365359216516225$ and fails exact quotient and stock
membership. An archived exact quotient in the distinct phase
$j=2$ still fails both original integer-square tests.

## Exhaustive stock gcd

The original equations require exact $e=Ep$, $E=Fs$, $ek=N$,
$p\mid R_{33}$ prime and
$L^2=\sigma-(gk-13He)^2$,
$M^2=L^2+52A$.
The frozen checker cancels the exact part of $E$ at each small
selector prime before inverting the unit. The independent path
clears the square of that remaining unit from both radicands.
It builds CRT offsets with idempotents on a disjoint set of
wheel primes and visits each clipped index progression. Both
paths must give identical local masks and identical ordered
survivors in every lane.

The 134 lanes contain 717,752,883 projected addresses and 3,463
survivors under those necessary conditions. Direct gcd for each
survivor, gcd of the exact integer product and gcd of the modular
fold are all 1 against the same authenticated 4,074-bit $R_{33}$.
Thus none can supply the actual stock prime. Every lane is in the
canonical receipt, including those with zero survivors. The
receipt also stores the digest after omitting the last actual
survivor as a completeness control.

## Additional depth-one control at 17

For a projected address with $v_{17}(E)=1$, the exact quotient
would satisfy $k=(N/17)/((E/17)p)$. The checked native constants
give $v_{17}(N)=2$ and $289\mid(\sigma+52A)$. Both terms in
$T=gk-13HEp$ are multiples of 17, so the exact upper radicand is
a multiple of 289. Its value modulo 4913 therefore yields a
normalized residue modulo 17 after division by 289.

An upper square divisible by 289 has a root divisible by 17,
so its normalized residue must be a square modulo 17. Conversely,
for residues divisible by 289, a square normalized residue
produces a square modulo 4913 by multiplying a root by 17.
The two implementations test the raw upper radicand directly
and after multiplication by the square of the remaining unit.
Their normalized residues differ by that unit square modulo 17.

Among the 45 depth-one survivors, 29 pass this additional check
and 16 fail. For $s=1470104257$, indices 122069 and 280244 give
normalized residues 2 and 10 respectively. The main gcd includes
all 45, so the exclusion uses the full base-mask survivor list.

## Status and cold replay

Owner 33 tag 17 remains open, as do both tags for owners 29, 30,
31 and 32. The two owner-35 exclusions keep their prior receipts.
The source arithmetic and the two original signed height cuts
are tied to the [archived caps](https://github.com/Samsen879/a303656/pull/2691)
and [pinned handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json).

In a clean directory apply the exact predecessor files and then
this patch. Replay uses Python 3.9 or newer and its standard library.
It compares the whole regenerated receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=audit_next_sector.py --include=OWNER35-TAG1.receipt.json \
  /path/to/D13-high-s-owner35-tag1.patch
git apply /path/to/D13-high-s-owner33-tag1.patch
bash replay-owner33-tag1.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
