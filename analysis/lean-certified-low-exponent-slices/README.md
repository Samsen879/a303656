# Low-exponent slices of the A303656 split-label test

This source delta is checked with Lean 4.28.0 Std. It uses fixed #3559
daa1ac524b6d45545eb3ee2b945322316003e7c7 and fixed #3560
58e6718cf266d75118f9d5afcbb27f0774f75fa9. The repository baseline is
21ca85cc4eb2058ea165ceedabeb60425532a54d. SOURCE_PINS.txt binds the source
files and the earlier Lean descent archive. Only its two modular and
Pell reduction files are imported.

## Proven unbounded results

* For any natural a and b≤1 there is no signed integer square root
  of 15(s−4)(s−32) when s=3^a+5^b>32. Even without the strict cut,
  the only (a,b) are (0,0) with r=±30, (1,0) with r=0, and
  (3,1) with r=0. The last two are precisely s=4 and s=32.
* In the original s>32 range, a=0,1,4,5,7 are excluded for all b.
  The full a=6 slice has b=2 and r=±2850. The a=3 slice has no odd b.
* For b=2 and odd a, the original square test holds exactly at a=3.
  The integer two-step Pell action transports the square-class roots, so
  this proof avoids ideal factorization and primitive divisors.

The full-period interface accepts two exponent progressions (base, start,
stride), explicit positive periods, ordered returns of the Pell seeds, and
a checked disjoint table. It handles starts after a nonunit transient.
The supplied tables use moduli 120, 162, 125, 504 and 1650. At modulus 162
the false three-step return (14,72) would pass a first-coordinate-only check.
The full ordered state returns at the certified step 27.

## Precisely what remains

For even a and b=2 the code proves the exact equivalence to a≡2 mod 4
and the two equations 3^a+21=30u², 3^a−7=2v². For a=2 it proves positive
even b and the necessary equation 5^b−23=2v². For a=3 it proves positive
even b and v²+1=5^(b−1). All displayed roots u,v are nonnegative integers.

FiniteLehmer3560 checks the 15 odd indices 1 through 29 for each of the
three #3560 recurrences. It compares signed coefficients with exact
quadratic-ring multiplication. The admissible unit-term indices are
{1,3}, {1}, {1} for D=14,46,1. Mutating the D=14 term at index 3 to +1
still gives an absolute unit, yet disagrees with the signed coefficient.

The ideal and Gaussian factorization arguments that turn the residual
equations into unit terms are external. The Bilu–Hanrot–Voutier theorem
that supplies the cutoff for the eligible Lucas and Lehmer pairs is also
external. The Lean table theorem takes an odd index at most 29 and a
unit term explicitly. It does not certify that the original residual
equations satisfy those inputs. Thus the full b≤2 or a≤7 classification
remains outside the unconditional Lean result.

## Cold replay

```sh
bash replay.sh /path/to/A303656LeanPellHighBridge3558.zip
```

An extracted dependency directory containing PellReduction3558.lean
and PellPhases3558.lean also works. Set LEAN_BIN if using a direct
Lean installation. The entry point verifies the source and dependency
checksums, compiles from source in a fresh directory, and matches the
declaration-level axiom log. The tested Linux x86-64 release commit is
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The log lists at most
propext, Classical.choice, and Quot.sound.
