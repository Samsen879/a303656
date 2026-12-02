# D13 sign-1 next 17-adic digit

This increment uses the original frozen sign-1 row and the checked
pre-stock modulo-17 gate. It checks the first extra square digit for
the nonunit marks. The original radicand constants are
`sigma = 26*(U-B)` and `sigma+52*A`. No stock-membership
predicate occurs.

## Exact local interface for mark two

Let e=289*a, with a a unit modulo 17. With the actual original
constants N, C and H, the Lean theorem `twice_complete_local_iff`
decides the existence of natural residues k, T, L and M satisfying

```text
e*k                 = N            mod 17^4
T + 13*H*e          = C*k          mod 17^2
L*L + T*T           = sigma        mod 17^2
M*M + T*T           = sigma+52*A   mod 17^2
```

The exact criterion is

```text
a mod 17 is in {1,5,8,9,12,16}
or a mod 289 is in {133,156}.
```

Lean first cancels 289 in the quotient congruence and checks
N/289 = 52, C = 179, sigma = 60, and sigma+52*A = 0, all modulo 289.
The height and quotient give a*T = 60 mod 289. After multiplying
the two square equations by a² the upper numerator is always the
square residue 157, with root 32. The lower numerator is
`60*a*a+157` modulo 289. The generic `square289_iff` theorem
checks first-digit lifts of nonzero squares. It also proves that a
zero first square read must stay zero mod 289. The native lower
read is zero at the previously allowed base units 3 and 14. Only
the high digits 9 and 7 survive there, respectively.
`exact_mark_two_digits` applies this necessary condition to the
original exact integer equations with `289 divides e`.

At mark one the accepted first lower read is 9, and the accepted
upper read after division by 289 is always nonzero. Lean proves
that arbitrary next digits of those two read values lift as
individual squares modulo 289. This is a square-read result at
their respective normalization levels.

## Native sign-1 controls

| Original index | a mod 17 | a mod 289 | Local result |
| --- | --- | --- | --- |
| 1385 | 3 | 156 | Both square congruences pass with residues k=193, T=156, L=0, M=141. |
| 25950 | 3 | 173 | The prior square reads pass mod 17. Compatible quotient and height residues give lower read 102 mod 289, and Lean excludes every simultaneous local witness at the higher precision. |

Both addresses satisfy the actual original closed e cut and its full
sign-1 residue. Both exponents fail literal divisibility into N. The
local witnesses are residue witnesses. Full eligibility also requires
the exact quotient and integer squares, and source classification is
outside the new implication. The package makes no claim about the
native stock allocation, terminal capture, or receipts.

## Cold replay

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Python 3.8 or newer, Bash
and coreutils. Apply the patch in an empty directory or extract the
source ZIP.

```bash
bash replay.sh "$STOCK_SPLIT" "$PRESTOCK"
```

Provide absolute paths to the pinned
`D13-original-sign1-stock-split.zip` and
`D13-original-sign1-prestock-eligibility.zip`. The input and module hashes
are in `SOURCE-PINS.json`. The replay stages just the two native literal
modules and the prior marked-gate source, then checks 16 new declarations.
It uses no native scan, cap or floor computations, or receipt data. The
delivered archive contains plain source, hashes and this note.
