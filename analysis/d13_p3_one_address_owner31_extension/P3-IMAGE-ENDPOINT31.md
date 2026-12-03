# One-address owner-31 extension for (29,30,31)

The original fixed-U p3-only j=9 row (29,30,31), tag 17 and s=3168481
closes by extending the pinned owner-31 product by one address. The
conditional post-owner-33 ledger moves from 211 to 210. This row's
exclusion uses no owner-33 floor. That floor is used only in the
inherited 211-row ledger.

Use the original factor allocation with a29 dividing R29, a30 dividing R30,
and b31 dividing R31. The exact quotient requires
e=p3*s*a29*a30*b31 and k=f28*q*p2*(P/s)*product(R_i/u_i), with N=e*k.
The source implication from a witness to these data, the inherited common
and owner-29 prime floors and the owner order constraints are premises.

Write y=a29*a30. The companion order gcd is 144, and the reverse period
is 37192366944. The full signed phase reduces to b31 ≡ 17 mod 144.
Joining with its own order 5168 gives b31 ≡ 41345 mod 46512.
Both original physical cuts and the signed phase are used to derive
the signed upper y*b31 endpoint 35200344087427676155627948771870385.
The lower prefix floor gives the cap 304534431171.

| Owner-31 image | First | Last | Step | Count |
| --- | ---: | ---: | ---: | ---: |
| Inherited product | 296728554689 | 304534384577 | 46512 | 167825 |
| Exact relaxed image | 296728554689 | 304534431089 | 46512 | 167826 |

The next address 304534477601 exceeds the cap. Uniform reverse room holds
at the new last address, so the clipped progression is the exact image
for the relaxed prefix relation with y above the prefix floor and
y ≡ 1 mod 144. The inverse modulo the full phase period exists for each
projected b31, since b31 is odd and coprime to 3. The endpoint control
constructs an actual relaxed y=115587403210769433318721 that meets both
physical cuts and the original signed phase. Its e does not divide N.
Neither prime decomposition of this relaxed prefix nor witness
existence is inferred.

An authenticated residue for the old progression is multiplied by the
one appended factor modulo the same pinned reduced owner-31 stock.
The new residue is a unit. Lean proves the generic append formula
and checks this exact multiplication, the old/new gcds and the new
single-address gcd with the authentic modulus. A second exact check in
Python uses the product of the separate inverses. The appended address is
also composite, 7*43504918727. The omitted-endpoint control retains a unit
old product but loses the final projected address. No stock scan or
earlier large product evaluation is needed. The faithful prior product
and original witness-to-quotient implication remain external.

## Cold replay

Prepare the flat sources through the owner-31 transfer patch as described
in P3-IMAGE-TRANSFER31.md. Add the exact P3-OWNER33-LEDGER.receipt.json
from the owner-33 reconciliation patch. Apply this patch in that flat
directory. Prior replays can be skipped.

~~~sh
bash replay-p3-image-endpoint31.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Python 3.9+ and Lean 4.28.0 Std suffice. An optional third argument
supplies the Lean binary. The raw archive and signed handoff are checked
by byte digest. The replay compares the canonical receipt byte-for-byte
and regenerates the Lean constants into a temporary directory.
