# Exact frozen H91 parity on the signed window of radius 10^15

Only the original finite frozen panel is used. Its byte-pinned source reconstructs 103 active rows, 92 pairwise coprime blocks and 221 depth-two lifts.

At a signed physical progression with first point k, step m and h points, pull the block atom a mod n back to the index t by solving t = (a-k)/m mod n. Earlier block steps are coprime to n. Let r be its first nonnegative solution. The atom is empty if r≥h; otherwise it starts at physical point k+mr with step mn and has 1+floor((h−1−r)/n) points. The count against future blocks is h minus the sum of these future suffix counts multiplied by their signed loss coefficients. This is the exact telescoping identity for the product of the block pass indicators, grouped by its first selected loss. Singletons test remaining original rows directly. Leaves of at most 64 points OR the actual failure masks in quotient coordinates. For a separate full variant the leaf limit is 16. No window of this size is physically enumerated.

The optimism in that count permits every valuation other than one. Subtract the union of settled higher odd shells among these optimistic passes. Remove already covered addresses and filter any remaining singleton candidates with the original depth-two masks. Direct modular evaluation determines parity at each remaining distinct address. At radius 10^15, 14 pending branch-address pairs leave 11 distinct relevant addresses and 3 are odd. The two physical shell overlaps are handled exactly once when applicable.

| Inclusive radius | Depth-two passes | Settled odd union | Relevant singleton addresses | Odd singles | Literal parity passes |
|---|---:|---:|---:|---:|---:|
| 10^12 | 1,761,212,070,084 | 76,645 | 30 | 23 | 1,761,211,993,416 |
| 10^13 | 17,612,120,685,383 | 767,227 | 44 | 42 | 17,612,119,918,114 |
| 10^15 | 1,761,212,068,883,001 | 76,729,250 | 11 | 3 | **1,761,211,992,153,748** |

The two smaller optimistic counts also match the pure Python CRT replay. The native code checks signed brute controls with zero passes and overlapping row vetoes. Neither the window count nor the finite panel is an infinite-density result.

Replay using Python 3 and C++17 with int128. Stable output omits timing, which depends on the machine.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_full_window_1e15.py --check-16 | sed -E 's/ seconds [0-9.]+$//' | cmp ROOT_REPLAY.txt -
```
