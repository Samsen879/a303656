# The two remaining #3563 synchronized charts

This Lean 4.28.0 Std source delta reuses the checked refinement kernel and
parameterized mask adapter. It verifies chart (34,754) on the even panel
and chart (52,2032) on the odd panel. The original source is #3563 at
4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60, with frozen repository main
21ca85cc4eb2058ea165ceedabeb60425532a54d. SOURCE_PINS.txt records immutable
sources and previous artifact hashes. DEPENDENCIES.sha256 pins the four
imported Lean modules.

| Seed | Absolute exponent mask | Count trace | Last nonempty absolute row | Terminal modulus |
|---|---|---|---|---|
| (34,754) | a ≡ 2 mod 4, b ≡ 2 mod 60 | 2,2,2,2,2,2,2,1,1,1,1,1,1,2,1,0 | (6,2,1) at (831600,831600,526680) | 125 |
| (52,2032) | a ≡ 3 mod 4, b ≡ 2 or 22 mod 60 | 2,1,1,1,1,1,1,1,1,1,0 | (3,2,840) at (1080,2160,1260) | 1009 |

The two trace checks compare exact row lists and moduli at every stage.
The power tails start at 3^8 and 5^3, so refinement uses (a−8,b−3,j).
The ordered shift state has recurrence S_(j+2)=62 S_(j+1)−S_j−1080.
The checker verifies each return of both power states and both shift
coordinates, including states at nonunit moduli.

The period-1 mutation for (34,754) at modulus 9 takes (7,7) to (7,4).
The period-7 mutation for (52,2032) at modulus 19 takes (14,18) to (14,17).
Both retain the first coordinate and both fail the full-state return check.
Omitting modulus 125 or 1009, respectively, leaves the published row.

The theorem all_four_chart_cores combines the two new exclusions with
the imported (112,5812) and (274,15874) exclusions. For natural a,b,j
with a≥8 and b≥3, it excludes the disjunction of the four exact integer
equations 3^a+5^b=S_j with their respective masks. The original reduction
from the square condition to this disjunction, the lower exponent slices,
and the classification of the original split-label problem are outside
this Lean development.

## Cold replay

From the unpacked delta, using the two prior source ZIPs and Lean 4.28.0:

```sh
bash replay.sh /path/to/A303656LeanSyncResidues3563.zip /path/to/A303656LeanSyncEven3563.zip
```

Either argument can be the extracted source directory. Set LEAN_BIN for
a direct Lean installation. The replay checks dependency bytes and
recompiles all five modules from source in a fresh directory, including
the two previously verified charts. It compares the new declaration-level
axiom audit with LEAN_OUTPUT.txt. Only propext, Classical.choice and
Quot.sound appear. Lean 4.28.0 Linux x86-64 release commit
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b was used.
