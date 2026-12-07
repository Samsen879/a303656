# Project status

**A303656: UNRESOLVED.** There is **no general proof** and **no certified counterexample**.

The project is paused:

- No proof route is currently being pursued, and the direct attack on the original problem (below) is on hold.
- No further large-scale computation is planned.
- Work will restart only for a concrete new idea that meets the restart criteria recorded in the frozen archive (`RESTART_GATE`).
- Two research waves on the almost-all route ran in November 2026 (sections below). They were paused again on 2026-11-16. Where that route stands, where it is stuck and where to restart: [almost-all route handoff](docs/ALMOST_ALL_ROUTE_HANDOFF.md).

## Thread 4 minimal-counterexample transfer audit

The exact [L5,3 falsification certificate](analysis/thread4_l53_falsification/README.md)
establishes:

```text
L5,3 TRANSFER LEMMA: CLOSED / FALSE
MINIMAL-COUNTEREXAMPLE PROGRAM: HEDGE / UNRESOLVED
```

The first failure is `m=7,963,079`; both it and `5m+3=39,815,398` are
representable.  This closes only the stated representation-selection transfer
lemma.  It does not close all 5-adic transfers or the general
minimal-counterexample program, and it does not change A303656's status.

## Post-freeze route-pruning audit

The independently audited [finite rational recursion no-go package](analysis/finite_recursion_no_go/README.md)
establishes:

```text
FINITE FIXED-COMPLEXITY RATIONAL RECURSION:
ROUTE-PRUNED UNDER EXPLICIT HYPOTHESES
```

Its M/M+ and Q/Q*/Q-dagger conclusions apply only to the exact linear-counting
and bounded-degree witness-propagating classes stated there.  Boolean decoders,
unbounded complexity, witness-reselection or multi-witness systems, and other
out-of-scope recursions remain open.  The frozen authority is unchanged.

## Triage wave 2026-11-14 (almost-all route)

The [post-freeze triage package](analysis/triage_wave_2026_11_14/README.md)
records candidate, AI-refereed A2 and V implications **LP ⇔ POS ⇒ almost-all**.
Candidate C22 is a negative structural theorem in the eventual-power model,
with finite budgets machine-checked: any finite zero requires at least 23
distinct primes `p > 3`, `p ≡ 3 mod 4`, with `p² | q` and
`3^(p-1) ≡ 5^(p-1) ≡ 1 mod p²`.

The new conditional synthesis, not separately refereed, is: if at most 22
primes `p ≡ 3 mod 4` satisfy those joint Wieferich congruences, then
`#{n <= X : R(n)=0} = o(X)`. This is almost-all only; LP remains **OPEN**,
the hypothesis is not proved, and every-n representability is untouched.
Full reports A2/R2/V/E2/L were supplied in follow-up uploads and are retained
with the referee notes, finite certificates and custody hashes. This source
addition does not upgrade any mathematical claim or evidence label. Review is
AI-only, with no human mathematical review or formalization. **A303656: UNRESOLVED**; there is
**no general proof**. This records the supplied triage work without changing
the project's paused status or the frozen authority.

## ACP wave 2026-11-16 (almost-all route)

The [ACP package](analysis/acp_wave2_2026_11_16/README.md) asked whether
primes `p ≡ 3 mod 4`, treated as if they were joint-nonregular, can cover the
exponent space and so produce a finite zero. Verdict: **undecided**. Candidate,
AI-derived results:

- a genuine finite zero implies that some parity class is covered by inert fibres
  `{3^α + 5^β ≡ z_p mod p}`; hence (N) ⇒ LP without C21's (H1)/(H2).
  The ordinary single-class converse is **UNJUSTIFIED**. For proved sufficient
  conditions and the sibling criterion, see [W3-R2](analysis/wave3/R2/card.md)
  and [W3-R4](analysis/wave3/R4/card.md);
- any covering needs at least 147 fibres and a prime with `H_p ≥ 16384`;
- in the real model a zero needs at least 147 joint-nonregular primes
  (conditional on C21's rigidity and regular-averaging lemmas; 30 without the
  LP measures);
- Proposition H: fractional coverings exist, so no union bound or measure
  certificate can prove LP. A proof must use integrality.

Raising root thresholds is therefore not a route to LP. The open part of the
almost-all route is the explicit two-parameter covering question stated in the
[handoff note](docs/ALMOST_ALL_ROUTE_HANDOFF.md). Review is AI-only; nothing
is formalized. **A303656: UNRESOLVED**; there is **no general proof**; LP
remains **OPEN**; every-n representability is untouched.

## Frozen authority state

- Master Authority V2: `FROZEN`
- Frozen SHA256: `3033149749b1dbfb70ac73190d5323ee1817a219ce07c1e1913d1008c8629d35`
- Freeze receipt: [`authority/frozen/FREEZE_RECEIPT.json`](authority/frozen/FREEZE_RECEIPT.json)
- Private forensic scope-patch commit: `ac5dff25a30fc016a4df16daa7eb47fef2d6bcc2` (archival identifier; not expected to resolve in this public repository)

## What is established

- A direct dyadic positive-density theorem, with its stated positive-density-only scope.
- Several structural and route-specific negative theorems, each limited to the formal class named in the theorem index.
- Exact finite computations over explicit intervals and finite domains.
- Fail-closed restart conditions.

## What is not established

- Universal representability.
- A counterexample.
- An almost-all theorem sufficient to close the problem.
- CRW for any explicit fixed `(Q,E)`.
- HC-LT.
- Impossibility of every descent or every exceptional-set inverse method.

## Scope guards of particular importance

- N-004's `O(sqrt(X) log X)` scale is specific to the audited absolute-minor-spectrum / F3 localization mechanism; it is not a universal threshold for all future exceptional-set inverse methods.
- N-009 establishes arbitrarily large Helly obstructions on finite active-shift restrictions of arbitrarily large size; it does not prove unbounded Helly number for the complete `D(n)` actual-mask family.

## Direct original-n route audit

The [Phase I–K2 consolidation](analysis/direct_original_problem_phase_i_k2/README.md)
preserves rigorous small-prime local structure and scope-qualified completion
obstructions. Large-prime completion and ML-K2 remain unproved. The program is
**PAUSED**, not proved impossible; local survivors do not imply representations.
No route is currently being pursued, and no further computation is planned.

## Bounded AJT5 experiment, round 1

The separately authorized [AJT5 exact audit](analysis/ajt5_exact_audit/README.md)
replays `m=2..10,000,000`, `r=0..4` with two native engines. All 49,999,995
nonvacuous cases have a combined bridge. The first counting gate leaves 220
cases; the literal second gate leaves **2**, disagreeing with the supplied
reference count of 47. Enlargement stopped and the discrepancy is preserved
with exact selected-mask certificates. This is finite evidence, not a uniform
AJT5 theorem, a proof of A303656, or a new interval record. The global status
and frozen authority remain unchanged.
