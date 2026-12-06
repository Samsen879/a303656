# Completed block-30 smaller-factor exclusion, D-13 j=9 (1,17)

The committed smaller-factor cover is p(i) = 296728551649 + 5472 i
over 0 <= i < 68287915804. The original signed height, projection
and block-31 constraints are inherited from the tightened endpoint
certificate. A qualifying block-30 smaller factor must occur on this
progression and divide the committed block-30 stock modulus.

The 41 earlier and 24 new unit receipts partition [0,68287915804)
exactly, with no overlaps or gaps. Their numeric product has gcd 1
with block 30. This excludes the block-30 smaller-factor allocation.
The block-33 smaller-factor allocation and the original signed
window remain open.

## Last gap and shortened shape

The new coverage is [43218108416,68287915804), exactly 25069807388
addresses. It contains 23 full degree-32768 tiles and one shortened
tile. The shortened interval [67914170368,68287915804) covers
373745436 addresses from 371923068805345 through 373968203825665
inclusive. Its primary has 11405 full groups of 32768 and a
26396-term tail. Its four retiles, with degree 16384, each contain
93436359 terms, 5702 full groups and a 14791-term tail.

Every primary residue matched the product of the four disjoint
index classes modulo 4. Direct scalar products matched both
endpoint groups, including the shortened tails. The retile uses
the same exact interpolation engine under a different partition.
The cold omission of actual tile 23 restores only
[67914170368,68287915804) and clears the whole-branch gcd.

The unchanged serial lease and hard engine address-space cap were
900 seconds and 384 MiB. Admission reserved the greater of 60
seconds or four times the largest observed tile duration, plus 30
seconds for stopping. All 120 engine evaluations returned units.
They took 210.982 seconds of engine time and 221.509 elapsed tile
seconds, including checks. Peak engine RSS was 190936 KiB. No
nonunit, memory or guard stop occurred, and no alternate block or
native clip was evaluated.

## Receipts

- Full fold SHA-256
  0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6
- Whole numeric product SHA-256
  aa87cec1c6680590b71d7636e2f4ff9dcbc3500479af11978e3e4ee7dfb2e354
- Omission fold SHA-256
  d103bce1c855b401b60e8ea735a2fd54936e32cf4adada8b68d5bcb55143070e
- Shortened tile receipt SHA-256
  b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b
- Prior compact source ZIP SHA-256
  7c4df6c8e810e3dcb4a4c13663affbe6486167d912a8a42039b5303933827c62

See REPLAY.md. The compact public replay authenticates the inherited
arithmetic scope and needs no raw stock or projection archives.
