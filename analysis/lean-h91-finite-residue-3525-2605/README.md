# Lean finite residue certificates for H91 #3525

This bundle contains two Lean 4.28.0 modules. The reusable module
imports only Std. The native module imports only the reusable module.
No Mathlib, native-decision axiom, or generated object is included.

## Checked declarations

- **Quadratic-power period.** The reusable multiplication theorem
  relates exact natural-coefficient powers and modular Pell pairs.
  A period advances every future modular state to the corresponding
  state. For the finite #3525 input, the first positive return is
  exactly 24, with Gamma^8 = (11,11), Gamma^12 = (22,0) and
  Gamma^24 = (1,0) modulo 23. The full literal frozen E and S are
  multiples of 24. Lean proves reduction to (1,0) at every E+S*t
  with t a natural number, directly on the exact-power definition.
- **Polynomial certificate.** The checker represents an integer
  polynomial by its ascending coefficient list. Horner evaluation
  respects addition, scalar multiplication, multiplication and
  reduction of the input residue. Verified coefficientwise identities
  give pointwise congruences. The reusable Bézout veto takes a
  quotient/remainder certificate and a Bézout certificate and proves
  nonvanishing wherever the auxiliary polynomial vanishes. It needs
  no assumption that the residue modulus is prime beyond the specific
  use of the auxiliary polynomial; the theorem explicitly requires
  that 1 remain nonzero.
- **Actual mod 23.** Checked inverses and chart arithmetic give
  c=5, the initial denominator 13, s=2, D=16, the cubic denominator 4,
  and a=20, b=4. These give the original residue coefficients 13 and
  10 at xi=2. Lean checks the quartic and its formal derivative at
  that residue. For f=Y^3+13Y+10, the certified remainder of Y^23-Y
  is -11Y^2+5Y-11 modulo 23. A Bézout identity modulo 23 plus a
  checked full Fermat residue table gives the root veto. A separate
  direct root-free check proves f is nonzero on every integer residue.
  Changing 10 to 9 rejects the Bézout certificate and exhibits 1
  as a root.
- **Separate native transfer.** The authenticated #2605 marked
  moving-offset chart uses Eta=(3+sqrt(10))^2. Lean verifies its
  exact period 12 modulo 11 and that real-coordinate zeros occur
  exactly at the two indices 3 and 9 in that period. Under the
  original exact norm relation d=a^2-250b^2 and marked residues
  a=0 and d=1 modulo 11, Lean derives the original radicand residue
  6 for arbitrary integral u. The common checker rejects all residue
  roots of Y^2-6 modulo 11. The altered residue 5 is rejected and
  the positive root-witness checker certifies 4.

Both finite paths use kernel reduction with `decide`. The three
`#eval` lines are display-only. Audited theorems use at most
`propext` and `Quot.sound`. The saved compiler output contains
all declaration-level reports.

## Source identity and scope

The #3525 inputs are from head
`09410177ae7de6bc524651c915b43eff41d02e67`.
The verbatim vendored Pell source was additionally compared with
the original #3208 head `4cc514239eb6b380e43dfa6002b7a944dd4e380d`.
The independent transfer source is from #2605 head
`9424aa427fd11efaf9a12e03e1082d667c40597c`.

| Bundled input | Immutable source | Git blob |
| --- | --- | --- |
| `source/3525-frozen_specification.json` | [Frozen #3525 parameters](https://github.com/Samsen879/a303656/blob/09410177ae7de6bc524651c915b43eff41d02e67/analysis/r9-03-h91-fixed-c-local23-exclusion/frozen_specification.json) | `58dec8eb88f87ff05499da4c4681c6cf4f43b94d` |
| `source/3525-replay_mod23.py` | [Published mod-23 arithmetic](https://github.com/Samsen879/a303656/blob/09410177ae7de6bc524651c915b43eff41d02e67/analysis/r9-03-h91-fixed-c-local23-exclusion/replay_mod23.py) | `92af9dfd9fb972737fb82f901a571a966c482bc6` |
| `source/3208-original.py` | [Original #3208 Pell source](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py) | `62db55876adee42d0aeea6c4d6c241c918a733d0` |
| `source/2605-offset_check.py` | [Native marked #2605 radicand](https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/offset_check.py) | `63c76b562c71e7c47855a4c5adf3d6082a0d39ae` |

The Python provenance check verifies exact SHA-256 pins and inspects
only literal data and assertions by AST. It does not run the upstream
programs. The Lean module concerns the finite arithmetic. Hensel's
lemma, the quartic extension and its embedding, the implications
from local integrality to number-field irreducibility, and the full
#3525 theorem remain at the external mathematical proof level.
Likewise the original #2605 progression-to-marked-residue
correspondence is not formalized here. Existence of the original
tenth Gaussian norm is outside this certificate.

## Replay

The actual binary reported:

```text
Lean (version 4.28.0, x86_64-unknown-linux-gnu, commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Release)
```

It came from the [official Lean 4.28.0 release](https://github.com/leanprover/lean4/releases/tag/v4.28.0).
The official Linux x86-64 archive SHA-256 checked before extraction
was `ceb3a3f844f7aebf63245e2b51c28d5b0ed38942c19f93cf3febd520302160bd`.
From a freshly extracted bundle, with an existing Lean 4.28.0 binary
or Elan on PATH:

```sh
bash replay.sh
# Or use an explicit installed release binary.
LEAN=/absolute/path/to/lean bash replay.sh
```

The script checks hashes, validates the input pins with standard-library
Python, then compiles from fresh sources in a temporary directory:

```sh
LEAN_PATH="$PWD" lean -o FiniteResidue.olean FiniteResidue.lean
LEAN_PATH="$PWD" lean Native3525.lean
```

It compares the second command's complete output with
`LEAN_OUTPUT.txt`; success requires every compilation and comparison
to exit 0.
