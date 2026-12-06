# Improved finite Pell witness panel from #3665

Lean 4.28.0 Std. Run `bash replay.sh ORDERBOX UNIFORM NESTED CLASSIFICATION MENU SPARSE NORM FRESHNESS CLOCK FAMILY` for the combined cold replay or `bash replay.sh --scalar ORDERBOX` for the independent compiler transfer alone. The scalar mode requires only the prior compiler source. Each argument can be its immutable public source directory (see SOURCE_PINS.txt) or its authenticated original ZIP. Full mode checks CRT, lifted periods, original digits and exact depth from these pinned sources. No precompiled local project modules or Mathlib are needed.

## Finite compiler transfer

`ImprovedPanel3665.lean` reuses the generic order-box compiler from the pinned #3660 package. It verifies the newly added literal phases, filters all oriented choices by the original pairwise gcd tests and pairwise distinct witness primes, and checks the literal per-order anchor predicates for every natural order. The same-prime guard also has a direct integer proof. If 107 divided both shift residuals, it would divide their difference 4.

| Additional shift-6 primes | Candidate rows | Retained rows | Minimal obstruction basis |
| --- | ---: | ---: | --- |
| 23 | 96 | 28 | 423, 1551, 2127, 4717 |
| 23 and 107 | 144 | 36 | 423, 1551, 4717, 19143, 99969 |

The predicate fails exactly when at least one listed divisor divides the order. The isolated 11891 cylinder admits both improved panels whenever the other four original obstructions are absent. The proof only needs the 1551 and 4717 exclusions among those four. In particular 11891 divides the old order, and if 3 also divided it then so would 1551.

## Exact lifted repair routes

`RepairDigits3665.lean` checks small literal phase representatives with zero index residue modulo each mark prime. It checks both matrix columns at the corresponding period modulo the prime, uses `PellPrimePower.return_lift` to lift to the prime square, and transports each local digit to a common positive CRT index j. Its assumptions are k > 0, a full return T^k ≡ I at the original modulus, and the applicable order cuts. The resulting j is divisible by k and is itself a full return.

At each repair take shift 2 at prime 211 (phase 56, unit 92) or prime 179 (phase 32, unit 37). The first route uses shift 6 at 23 (phase 4, unit 6) and shift 10 at 107 (phase 1, unit 13) for 3 ∤ k and 4717 ∤ k. The second uses shift 6 at 107 (phase 18, unit 16) and shift 10 at 283 (phase 42, unit 122) for 27 ∤ k, 47 ∤ k, and 4717 ∤ k. Each unit specifies the full digit as p times the unit modulo p². The residuals are positive and have exact depth one, so they are excluded as sums of two integer squares. The original labels are (0,0), (0,1), and (2,0).

The scalar classification applies to all retained route rows. The actual-residue transfer is specialized to the two displayed repairs, with either shift-2 choice. The original three example orders have their published index divisibilities and exact modular reads checked directly. Establishing the least order at the published moduli, the wider scalar root completeness, and the cofinal and terminal trace results are outside this package.
