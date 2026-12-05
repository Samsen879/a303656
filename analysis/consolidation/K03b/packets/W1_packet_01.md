# Adjudication packet 01 (25 disputes)

## PR #17: [Audit] Add Phase B unified endgame and seven-nonregular theorem
https://github.com/Samsen879/a303656/pull/17 | head 6271c271a1e4 | created 2026-09-06 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/c1_unified_endgame_phase_b/README.md`

```text
# A303656 unified endgame Phase B — research bundle

Read `REPORT.md` for the 20-part Chinese report and `MASTER_THEOREM.md` for
the complete new proof.

**Strongest result:** every complete finite admitted simultaneous C=1
certificate has at least seven distinct original base-5 nonregular primes.
A canonical essential nonlinear, single-origin descended-resource core is
necessary. This is a necessary-class reduction (Gate B), not universal no-go,
not general nonlinear recursive closure, and not a solution of A303656.

Contents:

- `REPORT.md`: conclusions, theorem ladder, gates and remaining gap.
- `MASTER_THEOREM.md`: boundary reduction, linear provenance core theorem,
  helper-head arithmetic and the universal seven-prime necessary bound.
- `DEFINITIONS.md`: exact state, hybrid inequality, temporal blocking, alive-
  anchor primal/dual, configuration optimization and pooled branch semantics.
- `COUNTEREXAMPLES.md`: arithmetic versus abstract counterexamples, labelled.
- `COMPUTATION_SPEC.md`: exact finite domains, chronology and replay contract.
- `SOURCES.md`: pinned repository sources and actual reading scope.
- `tools/`, `tests/`, `results/`: standalone standard-library reference lab.
- `SHA256SUMS.txt`: byte hashes for the payload.

Verification:

```sh
python3 -B tools/verify_bundle.py --replay
```

No full local Git checkout or repository-native audit was performed. The
mathematical proof has not been checked by a second author or a proof assistant.
The recommended ne
```

Claim-marker lines:
```text
analysis/c1_unified_endgame_phase_b/README.md:9: necessary. This is a necessary-class reduction (Gate B), not universal no-go,
analysis/c1_unified_endgame_phase_b/README.md:39: A303656: UNRESOLVED
analysis/c1_unified_endgame_phase_b/COUNTEREXAMPLES.md:10: This is an actual counterexample to the **wrong primal equivalence**, not a
analysis/c1_unified_endgame_phase_b/COUNTEREXAMPLES.md:11: counterexample to universal finite-certificate no-go. The distinguished
analysis/c1_unified_endgame_phase_b/DEFINITIONS.md:11: **Descending obstruction:** remove the largest remaining odd coordinate using
analysis/c1_unified_endgame_phase_b/DEFINITIONS.md:57: primal for a no-go but is not equivalent to it.
analysis/c1_unified_endgame_phase_b/DEFINITIONS.md:222: A valid conditional unified escape/no-go argument is:
analysis/c1_unified_endgame_phase_b/DEFINITIONS.md:235: replace a scalar top rigid deficit.
analysis/c1_unified_endgame_phase_b/DEFINITIONS.md:257: two-row counterexample in `COUNTEREXAMPLES.md` passes every such weighted
analysis/c1_unified_endgame_phase_b/INTEGRATION.md:11: the admitted formal class. It is not a universal finite-certificate no-go and
```

**pass1**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "seven nonregular prime lower bound",
 "headline": "Any complete admitted simultaneous C=1 certificate requires at least seven distinct original base-5 nonregular primes and a descended nonlinear core.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "minimum original nonregular prime rows",
   "value": "seven"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#20"
 ],
 "confidence": "HIGH",
 "notes": "The C=1 endgame later works from the seven-root threshold. The necessary bound is uniform in prime size. Universal no-go remains open.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/c1_unified_endgame_phase_b/README.md",
   "quote": "certificate has at least seven distinct original base-5 nonregular primes."
  },
  {
   "line": 8,
   "path": "analysis/c1_unified_endgame_phase_b/README.md",
   "quote": "A canonical essential nonlinear, single-origin descended-resource core is"
  },
  {
   "line": 16,
   "path": "analysis/c1_unified_endgame_phase_b/README.md",
   "quote": "helper-head arithmetic and the universal seven-prime necessary bound."
  }
 ]
}
```

**pass2**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "C=1 finite certificates",
 "headline": "Every complete admitted simultaneous certificate requires seven distinct original base-5 nonregular primes and an essential nonlinear descended-resource core.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  14,
  16
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "required original nonregular primes",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Gate B limits the admitted certificate method. The proof does not rule out larger admitted certificates or settle C=1.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/c1_unified_endgame_phase_b/README.md",
   "quote": "certificate has at least seven distinct original base-5 nonregular primes."
  },
  {
   "line": 8,
   "path": "analysis/c1_unified_endgame_phase_b/README.md",
   "quote": "A canonical essential nonlinear, single-origin descended-resource core is"
  }
 ]
}
```

## PR #24: [Audit] Add Phase C extremal order-DAG classification
https://github.com/Samsen879/a303656/pull/24 | head ce8ce47132cf | created 2026-09-07 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/c1_order_dag_phase_c/README.md`

```text
# A303656 extremal order-DAG — targeted Phase C

Read THEOREMS.md for full proofs and PROOF_AUDIT.md for scope checks.

New proposed results relative to the frozen Phase-B stack:

* Exactly seven roots force a pure3, seven-origin (2,2,3) first nonlinear frontier.
* Its roots have disjoint actual regular admitted basins, all terminating at3;
  mandatory heads7,31,19,5167 plus three of six depth3 heads.
* For N<=12, H={q:T(q) subset {3,5}} has size>=7; equality forces the pure3 normal form.
* With the imported2e9 inventory this yields >=7 nonregular primes above2e9.
* A precise conditional prime-order-chain hypothesis suffices to construct a
  complete C1 certificate with7 roots, but those roots have NOT been instantiated.

The total-root lower bound is still7. A303656 is unresolved.

## Replay

```
python3 -B reference.py --output-dir /tmp/a303656-phase-c-replay
python3 -B -m unittest -v
python3 -B verify_bundle.py --replay
```

The verifier needs only the Python standard library. Discovery used SymPy and
source-supplied large factor candidates; all primes are independently certified
inside the reference verifier by complete recursive n-1 Lucas certificates.
Different code organization is not claimed to be an independent author/software
team. The original repository code is not imported.

The results are finite supporting checks, not exhaustive enumeration of arithmetic
certificates. Source inventory2e9 was read, not replayed. No GitHub writes.
```

Claim-marker lines:
```text
analysis/c1_order_dag_phase_c/COMPUTATION_SPEC.md:6: Theorem gate: with at most 12 original nonregular roots, an absolute terminal
analysis/c1_order_dag_phase_c/COMPUTATION_SPEC.md:32: Theorem-gated extension before its execution: in a seven-seed rank-5 nonlinear
analysis/c1_order_dag_phase_c/COMPUTATION_SPEC.md:39: obstruction extends to 8--12 roots, the first new mixed rectangle can have ternary
analysis/c1_order_dag_phase_c/INTEGRATION.md:20: ## Theorem scope
analysis/c1_order_dag_phase_c/INTEGRATION.md:36: eight. Theorem 12.1 is conditional: it supplies a sufficient exact-order-chain
analysis/c1_order_dag_phase_c/INTEGRATION.md:39: counterexample exists. B7 emptiness is not proved. A derived macro is not an
analysis/c1_order_dag_phase_c/INTEGRATION.md:58: A303656: UNRESOLVED
analysis/c1_order_dag_phase_c/PROOF_AUDIT.md:31: integration; no general finite-certificate no-go; no solution of A303656.
analysis/c1_order_dag_phase_c/REPORT.md:242: A303656: UNRESOLVED
analysis/c1_order_dag_phase_c/THEOREMS.md:39: * A linear contraction replaces a seed by its intersection with the original
```

**pass1**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "extremal seven-root order DAG",
 "headline": "The seven-root extremal case forces a pure-3 first nonlinear frontier with disjoint regular basins and specified heads; a limited larger-root case is also constrained.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  17
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first nonlinear frontier",
   "value": "(2,2,3)"
  },
  {
   "name": "larger-root cutoff for low-support bound",
   "value": "N<=12"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The basin normal form supplies later B7 and B31 analyses. The separate seven-chain construction remains conditional; the 2e9 consequence imports the inventory.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/c1_order_dag_phase_c/README.md",
   "quote": "* Exactly seven roots force a pure3, seven-origin (2,2,3) first nonlinear frontier."
  },
  {
   "line": 9,
   "path": "analysis/c1_order_dag_phase_c/README.md",
   "quote": "mandatory heads7,31,19,5167 plus three of six depth3 heads."
  },
  {
   "line": 10,
   "path": "analysis/c1_order_dag_phase_c/README.md",
   "quote": "* For N<=12, H={q:T(q) subset {3,5}} has size>=7; equality forces the pure3 normal form."
  }
 ]
}
```

**pass2**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "C=1 extremal order DAG",
 "headline": "A hypothetical seven-root certificate forces a pure-3 (2,2,3) frontier, and a complete certificate with at most twelve roots needs at least seven roots supported on terminals 3 and 5.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "minimum roots",
   "value": "7"
  },
  {
   "name": "ternary frontier",
   "value": "(2,2,3)"
  },
  {
   "name": "bounded root count",
   "value": "12"
  },
  {
   "name": "inventory cutoff",
   "value": "2e9"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Proved necessary constraints in the frozen original-row class. The exact-order-chain sufficient condition is secondary and conditional. No realizability result for seven roots.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/c1_order_dag_phase_c/README.md",
   "quote": "* Exactly seven roots force a pure3, seven-origin (2,2,3) first nonlinear frontier."
  },
  {
   "line": 10,
   "path": "analysis/c1_order_dag_phase_c/README.md",
   "quote": "* For N<=12, H={q:T(q) subset {3,5}} has size>=7; equality forces the pure3 normal form."
  },
  {
   "line": 32,
   "path": "analysis/c1_order_dag_phase_c/INTEGRATION.md",
   "quote": "bounded-inventory corollary that every hypothetical complete certificate"
  }
 ]
}
```

## PR #45: [codex] Certify Thread 3 finite rational recursion no-go audit
https://github.com/Samsen879/a303656/pull/45 | head cae74bb74b3f | created 2026-09-23 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/finite_recursion_no_go/README.md`

```text
# Finite rational recursion no-go audit

```text
FINITE FIXED-COMPLEXITY RATIONAL RECURSION:
ROUTE-PRUNED UNDER EXPLICIT HYPOTHESES
A303656: UNRESOLVED
```

This directory records the independent adjudication of the 2026-09-21
Thread 3 packet.  The accepted result is a theorem about narrowly specified
proof architectures.  It is not a proof of A303656, not a counterexample, and
not a claim that every finite recursion is impossible.

The strongest accepted statement is Q*: from finitely many seeds, a finite
witness-continuous system of positive-definite binary rational quadratic
states, fixed affine index maps with integer multipliers at least two, and a
uniformly bounded finite catalogue of rational coordinate charts reaches only

```text
O(sqrt(X) (1+log X)^6 + (1+log X)^(r+2)) = o(X)
```

original-state integers up to `X`.  Here `r` is the number of distinct primes
dividing the fixed transition multipliers.  Q-dagger gives a weaker bound for
strictly index-increasing, exponent-dependent carries and fixed multipliers
`K >= 1`.

Start with:

- [THEOREMS.md](THEOREMS.md) for exact statement sheets;
- [PROOF_AUDIT.md](PROOF_AUDIT.md) for the independent proof disposition;
- [ROUTE_SCOPE.md](ROUTE_SCOPE.md) for the killed/not-killed matrix;
- [REPRODUCE.md](REPRODUCE.md) for offline commands;
- [SOURCE_CUSTODY.md](SOURCE_CUSTODY.md) for packet provenance.

The packet is preserved under `source/producer_packet/`.  Its program is a
comparison implementation only.  `tools/reference
```

Claim-marker lines:
```text
analysis/finite_recursion_no_go/README.md:1: # Finite rational recursion no-go audit
analysis/finite_recursion_no_go/README.md:4: FINITE FIXED-COMPLEXITY RATIONAL RECURSION:
analysis/finite_recursion_no_go/README.md:6: A303656: UNRESOLVED
analysis/finite_recursion_no_go/README.md:11: proof architectures.  It is not a proof of A303656, not a counterexample, and
docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md:4: It does not edit or supersede the immutable frozen ledger.  A303656 remains
docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md:5: **UNRESOLVED**.
docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md:9: | PF-N-001 | PROVED NEGATIVE STRUCTURAL THEOREM | Mixed-dilation counting independence (M/M+) | Exact finite rational-linear systems containing the counting series F; fixed finite integer dilations | Rules out this counting-level linear clo
docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md:10: | PF-N-002 | PROVED NEGATIVE STRUCTURAL THEOREM | Rational one-step incoming sparsity (Q) | Positive-integral two-square source weights; fixed affine targets; uniformly finite bounded-degree rational charts | Almost every multiple of 15 has
docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md:11: | PF-N-003 | PROVED NEGATIVE STRUCTURAL THEOREM | Finite rational witness-recursion sparsity (Q*) | Finite seeds/states/rules, positive-definite binary rational forms, witness continuity, fixed `K>=2,R`, uniformly finite bounded-degree rati
docs/POST_FREEZE_THEOREM_AND_ROUTE_INDEX.md:12: | PF-N-004 | PROVED NEGATIVE STRUCTURAL THEOREM | Monotone exponent-carry extension (Q-dagger) | Q* model with fixed `K>=1`, arbitrary exponent-dependent carry, and strict index increase | Reachable original integers remain density zero wit
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "finite rational witness recursion",
 "headline": "A fixed-complexity witness-continuous rational recursion reaches a density-zero set of integers; a related bound also holds for monotone exponent-dependent carries.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The audit accepts and reconstructs Q* and Q-dagger. The no-go limits the specified proof architecture, not the set of representable integers. The independent audit is integrated in the same PR.",
 "evidence": [
  {
   "line": 15,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "witness-continuous system of positive-definite binary rational quadratic"
  },
  {
   "line": 16,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "states, fixed affine index maps with integer multipliers at least two, and a"
  },
  {
   "line": 20,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "O(sqrt(X) (1+log X)^6 + (1+log X)^(r+2)) = o(X)"
  },
  {
   "line": 25,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "strictly index-increasing, exponent-dependent carries and fixed multipliers"
  }
 ]
}
```

**pass2**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "bounded rational recursion",
 "headline": "Finite witness-continuous rational recursion with fixed affine integer multipliers and bounded-degree charts reaches only a density-zero set of original indices.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The audit includes mathematical proofs. Q-dagger treats a separate exponent-dependent carry class.",
 "evidence": [
  {
   "line": 14,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "The strongest accepted statement is Q*: from finitely many seeds, a finite"
  },
  {
   "line": 20,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "O(sqrt(X) (1+log X)^6 + (1+log X)^(r+2)) = o(X)"
  },
  {
   "line": 23,
   "path": "analysis/finite_recursion_no_go/README.md",
   "quote": "original-state integers up to `X`.  Here `r` is the number of distinct primes"
  }
 ]
}
```

## PR #47: Integrate MF-R full-product rational fusion no-go
https://github.com/Samsen879/a303656/pull/47 | head 4fcdce63e7cb | created 2026-09-25 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/multisource_rational_fusion_no_go/README.md`

```text
# Full-product multi-source rational fusion no-go

**MF-R** is a proved negative structural theorem for rational identities over
the original `Q`-function field of a fixed finite independent product of
parallel two-square source conics. It says that a new monic linear residual
`X-T` cannot be produced identically; source offsets are the only targets.

- [Exact theorem](THEOREM.md)
- [Two independent proofs and finite-chart corollary](PROOF.md)
- [Scope and boundary examples](SCOPE.md)
- [Reproduction](REPRODUCE.md)
- [Source custody and authority chain](SOURCE_CUSTODY.md)

Relative to PF-N-002 Q, PF-N-003 Q*, and PF-N-004 Q-dagger, MF-R permits
arbitrary rational degree and multiple sources, but addresses only a
full-product identity for a monic linear target. Those earlier results concern
one-source chart images and witness-continuous recursion with separate
arithmetic counting hypotheses. Thread 4 C5 treats fixed-affine real-algebraic
two-source identities; MF-R treats arbitrary rational functions and any fixed
finite number of sources over the original `Q`-function field. None of these
results is replaced by MF-R. A303656 remains **UNRESOLVED**.
```

Claim-marker lines:
```text
analysis/multisource_rational_fusion_no_go/README.md:1: # Full-product multi-source rational fusion no-go
analysis/multisource_rational_fusion_no_go/README.md:21: results is replaced by MF-R. A303656 remains **UNRESOLVED**.
analysis/multisource_rational_fusion_no_go/THEOREM.md:1: # MF-R: full-product multi-source rational fusion no-go
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "full-product rational fusion",
 "headline": "On the generic product of any fixed finite set of independent two-square conics, a rational norm can yield a monic linear residual only at a source offset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Two proofs bound the entire full-product rational identity method, including arbitrary rational degree. The self-check verifies exact sample identities.",
 "evidence": [
  {
   "line": 6,
   "path": "analysis/multisource_rational_fusion_no_go/README.md",
   "quote": "`X-T` cannot be produced identically; source offsets are the only targets."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "There are `U,V in K` with `U^2+V^2=X-T` identically on the full generic independent product if and only if `T` is one of the source offsets"
  },
  {
   "line": 9,
   "path": "analysis/multisource_rational_fusion_no_go/README.md",
   "quote": "- [Two independent proofs and finite-chart corollary](PROOF.md)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "full-product rational norm identities",
 "headline": "A finite independent product of parallel sum-of-two-square conics yields a rational norm identity for a monic linear residual exactly at its original source offsets.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The no-go applies to full generic products over the original rational function field. Earlier one-source chart and arithmetic-recursion results are explicitly retained.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/multisource_rational_fusion_no_go/README.md",
   "quote": "**MF-R** is a proved negative structural theorem for rational identities over"
  },
  {
   "line": 6,
   "path": "analysis/multisource_rational_fusion_no_go/README.md",
   "quote": "`X-T` cannot be produced identically; source offsets are the only targets."
  }
 ]
}
```

## PR #55: AJT5 round 5: verify prime-support lower bounds for NO_BRIDGE and EMPTY_D
https://github.com/Samsen879/a303656/pull/55 | head 8122d1d9b9d3 | created 2026-11-24 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ajt5_frontier/README.md`

```text
# Round 5 · support of complete AJT5 and EMPTY_D explanations

**A303656 and unrestricted AJT5 remain UNRESOLVED.** For every parent m≥2 and digit r=0,…,4, a complete explanation of actual NO_BRIDGE requires **at least 16 distinct inert primes**, or **at least 25 if the explanation excludes 3**. A complete EMPTY_D explanation for any x≥2 independently requires **at least 17**. Existence of any such complete explanation remains open.

An inert prime is a prime congruent to 3 modulo 4. Write D(x) for the exponents d≥0 such that x=a²+b²+3ᶜ+5ᵈ for nonnegative integers a,b,c. An actual bridge uses d∈D(m) and e∈D(5m+r) with e=d or d+1. An explanation for a negative column must exhibit an odd inert valuation for every active c in that column. The support counts the union of the explanatory primes across the complete certificate. A positive row, including a zero residual, cannot be killed by such a prime.

| Scope | Independently checked result |
|---|---|
| Complete NO_BRIDGE, 3 allowed | Budget 15 excluded across all five digits and all 256 parent directions per digit. The large-m proof uses the short d=7 parent column and child c≤13. [Proof](global.md) |
| Complete NO_BRIDGE, 3 excluded | Budget 24 excluded. The nonempty directions reduce to 565 closed systems. Each empty direction uses the base plus one parent tail and, separately, the base plus one child tail. The verified parent tail is P(8,1). An explicit 24-prime integer blocks the proposed substitute P(8,0) together with the
```

Claim-marker lines:
```text
analysis/ajt5_frontier/README.md:3: **A303656 and unrestricted AJT5 remain UNRESOLVED.** For every parent m≥2 and digit r=0,…,4, a complete explanation of actual NO_BRIDGE requires **at least 16 distinct inert primes**, or **at least 25 if the explanation excludes 3**. A comp
analysis/ajt5_frontier/controls.md:23: Run `python3 -O analysis/ajt5_frontier/controls.py` from the repository root to check the five square identities, checker verdicts, prefix covers, and the child-cap counterexample.
analysis/ajt5_frontier/global.md:53: To regenerate the proofs, replace DIR below with an existing temporary directory.
```

**pass1**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "AJT5 and EMPTY_D support lower bounds",
 "headline": "Uniform lower bounds are 16 inert primes for complete AJT5 no-bridge explanations, 25 without 3, and 17 for complete empty-mask explanations.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  54
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "NO_BRIDGE lower bound",
   "value": "16"
  },
  {
   "name": "NO_BRIDGE no-3 lower bound",
   "value": "25"
  },
  {
   "name": "EMPTY_D lower bound",
   "value": "17"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Its no-3 bound is a premise of #56 and its EMPTY_D bound remains separate. The unrestricted NO_BRIDGE support bound alone is improved by #56.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/ajt5_frontier/README.md",
   "quote": "**at least 16 distinct inert primes**, or **at least 25 if the explanation excludes 3**."
  },
  {
   "line": 3,
   "path": "analysis/ajt5_frontier/README.md",
   "quote": "A complete EMPTY_D explanation for any x≥2 independently requires **at least 17**."
  },
  {
   "line": 11,
   "path": "analysis/ajt5_frontier/README.md",
   "quote": "Budget 16 excluded. Every x from 2 through 547066 is represented."
  }
 ]
}
```

**pass2**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "AJT5 support budgets",
 "headline": "Complete NO_BRIDGE explanations need at least 16 inert primes, or 25 without 3, and complete EMPTY_D explanations need at least 17.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "NO_BRIDGE minimum",
   "unit": "primes",
   "value": "16"
  },
  {
   "name": "NO_BRIDGE without 3 minimum",
   "unit": "primes",
   "value": "25"
  },
  {
   "name": "EMPTY_D minimum",
   "unit": "primes",
   "value": "17"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Finite proof systems plus large-input reductions establish universal lower bounds on obstruction support. Existence of the complete explanations is open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/ajt5_frontier/README.md",
   "quote": "a complete explanation of actual NO_BRIDGE requires **at least 16 distinct inert primes**, or **at least 25 if the explanation excludes 3**."
  },
  {
   "line": 3,
   "path": "analysis/ajt5_frontier/README.md",
   "quote": "A complete EMPTY_D explanation for any x≥2 independently requires **at least 17**."
  }
 ]
}
```

## PR #56: Exclude complete AJT5 NO_BRIDGE explanations with up to 16 inert primes
https://github.com/Samsen879/a303656/pull/56 | head d9da25e4b654 | created 2026-11-24 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ajt5_budget16/README.md`

```text
# A uniform exclusion of 16-prime AJT5 explanations

**Result.** For every m≥2, r∈{0,1,2,3,4} and set Q of at most 16 distinct primes congruent to 3 modulo 4, some adjacent pair of active parent and child residuals both survive Q. Consequently no one such Q can explain enough complete negative columns to certify actual NO_BRIDGE, even if a genuine parent seed is supplied. A complete explanation would require **at least 17 distinct inert primes**, or **at least 25 without 3** by the pinned R5 proof. Attainability of these bounds, unrestricted AJT5, and A303656 remain open. No new conclusion about EMPTY_D follows.

Here an active row for y has R=y−5ᵈ−3ᶜ≥0. It survives Q if R=0 or every p∈Q has even valuation in R. Two square witnesses give an actual bridge, including at zero. Two palette survivors alone leave the square question open. The dependency order is [R1 finite replay](https://github.com/Samsen879/a303656/pull/51), [R2 sufficient gates](https://github.com/Samsen879/a303656/pull/52), [R3 ablation](https://github.com/Samsen879/a303656/pull/53), [R4 integer certificates](https://github.com/Samsen879/a303656/pull/54), [R5 support bounds](https://github.com/Samsen879/a303656/pull/55), then this 16-prime exclusion. The [dependency manifest](upstream.json) pins the R5 inputs at commit `8122d1d9b9d3f6cdcd2c4829bfa5a2965087d5d4`.

## What proves the exclusion

1. The no-3 integer proof from R5 replays with a budget of 24 non-3 primes. For the new case, put 3 in Q and allow 15 ot
```

**pass1**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "AJT5 16-prime exclusion",
 "headline": "For every parent and digit a palette of at most 16 inert primes leaves an adjacent active pair, forcing at least 17 primes in a complete no-bridge explanation.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  51,
  55
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "NO_BRIDGE lower bound",
   "value": "17"
  },
  {
   "name": "no-3 lower bound",
   "value": "25"
  },
  {
   "name": "certified leaves",
   "value": "7,246"
  },
  {
   "name": "smallest normalized excess",
   "value": "2051/500000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Best general NO_BRIDGE support lower bound in this chain. It reuses #55 in the no-3 case and keeps its EMPTY_D claim separate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/ajt5_budget16/README.md",
   "quote": "**at least 17 distinct inert primes**"
  },
  {
   "line": 20,
   "path": "analysis/ajt5_budget16/README.md",
   "quote": "All **7,246 leaves** pass with **zero** non-3 prime branches."
  },
  {
   "line": 5,
   "path": "analysis/ajt5_budget16/README.md",
   "quote": "Two palette survivors alone leave the square question open."
  },
  {
   "line": 29,
   "path": "analysis/ajt5_budget16/README.md",
   "quote": "This refutes the inference from W1 coverage to actual NO_BRIDGE."
  }
 ]
}
```

**pass2**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "AJT5 inert-prime budget",
 "headline": "Every active AJT5 parent–child model has an adjacent palette-surviving pair with at most sixteen inert primes. Omitting 3 still forces at least twenty-five primes in a complete obstruction.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  55
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "minimum complete palette",
   "unit": "primes",
   "value": "17"
  },
  {
   "name": "minimum palette omitting 3",
   "unit": "primes",
   "value": "25"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Finite exact weight certificates underwrite a universal conclusion for the specified AJT5 model. Palette survival leaves actual square coordinates open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/ajt5_budget16/README.md",
   "quote": "Consequently no one such Q can explain enough complete negative columns to certify actual NO_BRIDGE, even if a genuine parent seed is supplied. A complete"
  },
  {
   "line": 5,
   "path": "analysis/ajt5_budget16/README.md",
   "quote": "Two palette survivors alone leave the square question open. The dependency order is"
  }
 ]
}
```

## PR #135: Research: improve the primitive dyadic menu upper exponent to 136/365
https://github.com/Samsen879/a303656/pull/135 | head 25c2a8f81a57 | created 2026-11-28 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/primitive_dyadic_menu_136_365.md`

```text
# A shorter uniform dyadic menu bound via A/B completion

For every fixed positive \(\varepsilon\), there is a uniform \(O_\varepsilon(Q^{136/365+\varepsilon})\) displacement bound for the complete primitive menu modulo \(Q=27\,2^k\) in [#119](https://github.com/Samsen879/a303656/pull/119). The bound permits actual adjacent labels to vary; it yields generated common targets in each compatible class, not every prescribed integer. It does not assert an epsilon-free endpoint. The genuinely new input is the analytic completion phase bound; the original positive gcd tail suffices.

Use the circle radius exponent \(\rho\), low-frequency scale \(N=27m/S\) for a box of radius \(S\) and dyadic circle modulus \(m\), and the smooth cutoff \(M/N=m^{e/100}\) as in #119. The following reconstructs the changed phase and exponent ledger; no stronger estimate for the separate tail is required.

## Dyadic phase and completion

For the public circle phase \(2\lambda(x)\), with \(\lambda^2=C(x^2+b^2)/2\), put \(f(t)=[2\lambda(x_0+16t)-2\lambda(x_0)]/16\) on an admissible branch. The derivative recurrence gives
\[
f^{(j)}=2^{3(j-1)}U_j,\qquad
U_j\text{ odd},\qquad U_{j+2}\equiv U_j\pmod4.
\]
The last congruence follows from \(P_{2i}\equiv b^{2i}\) and \(P_{2i+1}\equiv xb^{2i}\pmod4\), directly by the recurrence. Normalized differencing \((\Delta_\delta f(t)-\Delta_\delta f(0))/(8\delta)\) preserves this class. Its normalized derivative units are \(U_{j+1}\bmod4\), because every later Taylor term 
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "uniform dyadic displacement exponent",
 "headline": "Binary phase completion improves the uniform constructive primitive displacement exponent to 136/365 plus epsilon for compatible adjacent-label classes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  119
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "uniform length exponent",
   "value": "136/365+ε"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Best epsilon-family uniform length bound stated in this batch. It uses the earlier positive gcd tail and retains compatible-class scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/primitive_dyadic_menu_136_365.md",
   "quote": "For every fixed positive \\(\\varepsilon\\), there is a uniform \\(O_\\varepsilon(Q^{136/365+\\varepsilon})\\) displacement bound for the complete primitive menu modulo \\(Q=27\\,2^k\\) in [#119](https://github.com/Samsen879/a303656/pull/119). The bound permits actual"
  },
  {
   "line": 5,
   "path": "analysis/primitive_dyadic_menu_136_365.md",
   "quote": "Use the circle radius exponent \\(\\rho\\), low-frequency scale \\(N=27m/S\\) for a box of radius \\(S\\) and dyadic circle modulus \\(m\\), and the smooth cutoff \\(M/N=m^{e/100}\\)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "primitive dyadic menus",
 "headline": "Binary completion lowers uniform displacement of the primitive dyadic menu to exponent 136/365 plus epsilon for generated targets in compatible classes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  119
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "new displacement exponent",
   "value": "136/365+ε"
  },
  {
   "name": "previous displacement exponent",
   "value": "139/372+ε"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Targets are generated by the menu. The estimate does not address an arbitrary prescribed Sun target.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/primitive_dyadic_menu_136_365.md",
   "quote": "there is a uniform \\(O_\\varepsilon(Q^{136/365+\\varepsilon})\\) displacement bound for the complete primitive menu modulo \\(Q=27\\,2^k\\) in [#119](https://github.com/Samsen879/a303656/pull/119). The bound permits actual adjacent labels to vary; it"
  }
 ]
}
```

## PR #143: Classify zero-avoiding phase primes and prove natural density 97/312
https://github.com/Samsen879/a303656/pull/143 | head ea81d4ff7e78 | created 2026-11-28 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/r3_silent_phase_prime_density/README.md`

```text
# Exact zero-label classification and its density

This is a statement about the fixed infinite label phase

`S(u,v)=3^(5+18u)+5^(200+9v)`, `u,v>=0`.

It is not a statement that a prime never divides `N-S(u,v)` for arbitrary N. A zero-avoiding prime makes every residual a unit only when the constructed target is chosen to satisfy `N=0 mod p`.

## Exact finite-field criterion

Fix a prime `p=3 mod4`, `p!=3,5`, put `s=v3(p-1)`, and let r be the largest integer `0<=r<=s` such that 3 and 5 are both `3^r`-th powers in `F_p^*`. Let

`k=min(s,r+2)`, `A0=3^5*5^7`.

Then some actual phase label is zero modulo p if and only if:

1. 3 and 5 are not both quadratic residues modulo p; and
2. A0 is a `3^k`-th power modulo p.

All tests can be evaluated by modular exponentiation; no discrete logarithm is required.

### Proof

For proof only, choose a primitive root g and write `3=g^a`, `5=g^b`, `p-1=2m` with m odd. Zero-label existence is equivalent to solvability in nonnegative u,v of

`18a u - 9b v = m+200b-5a mod p-1`.

Nonnegative indices cover the same finite subgroup as arbitrary integer indices. Thus the condition is divisibility of the right side by

`D=gcd(18a,9b,p-1)`.

Every prime-power part of D away from 2 and 3 divides a, b and m, hence imposes no further condition. Its 2-part is present exactly when b is even; then the right side is even exactly when a is odd. This is precisely condition 1.

Its 3-part is `3^min(s,r+2)`. The term m is divisible by this power, and

`5a-200b = 5
```

Claim-marker lines:
```text
analysis/r3_silent_phase_prime_density/README.md:58: For primes `p=3 mod4` and `p=2 mod3`, quadratic reciprocity gives `(3/p)=1`. The obstruction is exactly `(5/p)=1`, i.e. `p=11 or59 mod60`, of density 1/8.
analysis/r3_silent_phase_prime_density/README.md:94: * J. S. Milne, *Class Field Theory*, Theorem V.3.23, Remark V.3.26(d), and the Kummer theory appendix: https://www.jmilne.org/math/CourseNotes/CFT.pdf.
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "zero-avoiding phase primes",
 "headline": "A complete modular criterion identifies inert primes with no zero label in the fixed phase and yields their natural density, allowing unit-only screening for zero-mod-prime targets.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "natural density",
   "value": "97/312"
  },
  {
   "name": "orbit replay primes",
   "value": "4,807"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact density feeds the precision budget in #144. The prime classification alone applies to residual units only for targets divisible by the prime.",
 "evidence": [
  {
   "line": 17,
   "path": "analysis/r3_silent_phase_prime_density/README.md",
   "quote": "1. 3 and 5 are not both quadratic residues modulo p; and"
  },
  {
   "line": 18,
   "path": "analysis/r3_silent_phase_prime_density/README.md",
   "quote": "2. A0 is a `3^k`-th power modulo p."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "The Kummer/Chebotarev proof gives natural density 97/312 of all rational primes."
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Kummer phase-prime density",
 "headline": "A finite-field test identifies inert primes avoiding zero in the fixed 3/5 phase, and Kummer theory yields their density among all primes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "natural prime density",
   "value": "97/312"
  },
  {
   "name": "replay upper prime",
   "value": "100000"
  },
  {
   "name": "checked inert primes",
   "value": "4,807"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The zero criterion forces unit residuals only for targets congruent to zero at the prime.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r3_silent_phase_prime_density/README.md",
   "quote": "`S(u,v)=3^(5+18u)+5^(200+9v)`, `u,v>=0`."
  },
  {
   "line": 56,
   "path": "analysis/r3_silent_phase_prime_density/README.md",
   "quote": "`delta = 97/312`."
  },
  {
   "line": 99,
   "path": "analysis/r3_silent_phase_prime_density/README.md",
   "quote": "`silent_orbit_replay.py` checks every inert prime `7<=p<=100000` against complete actual 3-power and 5-power orbit supports. This does not enumerate all pairs of support points: it tests"
  }
 ]
}
```

## PR #166: Bound squarefree terminal local zero mass below 665 per million
https://github.com/Samsen879/a303656/pull/166 | head e758a42be8f6 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/squarefree_zero_665/README.md`

```text
# Squarefree terminal local zero mass below 0.0665%

For each of the 36 fixed phases of the genuine shared-exponent CRT model, the mean-one squarefree local martingale has
\[
 \mathbb P(S_\infty=0)<665/10^6.
\]
This is a strict positive upper bound, not zero. If one uses the earlier fixed-\(Q\) long-window bridge, it bounds the corresponding limiting no-edge fraction in that scope. It gives no short-window, varying-\(Q\), prescribed-target or all-integer theorem.

## Model and conditional variance

Use the same two Haar exponent indices in all rows and independent uniform target coordinates modulo \(m_p=p\) for inert primes and \(m_p=p^2\) for split primes \(p\ge5\). The two bases are 9 and \(5^{18}\); \(5^d=0\bmod25\) is the late-exponent row at 5. Set \(\delta_y=\prod_{5\le p\le y}(1-1/m_p)\); \(S_y\) is the surviving exponent mass divided by \(\delta_y\). Put \(A_5=1/10\) and \(A_p=1/\max(\operatorname{ord}_{m_p}9,\operatorname{ord}_{m_p}5^{18})\) otherwise. Fixing one exponent proves the terminal label atomic bound \(A_p\).

If the old unnormalized surviving mass is \(a=\delta_{p-}S_{p-}>0\), each new-row posterior atom \(w_t\le A_p/a\). The step ratio is \((1-w_{N_p})/(1-1/m_p)\); its conditional variance is \((m_p\sum_t w_t^2-1)/(m_p-1)^2\). Orthogonality and the martingale property give
\[
 \operatorname{Var}(S_\infty\mid\mathcal F_y)\le S_y C_y,\qquad
 C_y=\sum_{p>y}\delta_{p-}^{-1}m_p A_p/(m_p-1)^2 .
\]
The tail below is summable, also giving \(L^2\) convergence. Con
```

Claim-marker lines:
```text
analysis/squarefree_zero_665/EXPLICIT_TERMINAL_ZERO_BOUND.md:240: ## 6. What a longer exact computation can improve
analysis/squarefree_zero_665/EXPLICIT_TERMINAL_ZERO_BOUND.md:244: `a_p<=1/max(ord_(m_p)(9),ord_(m_p)(5^18))`; exact atoms can improve this
analysis/squarefree_zero_665/EXPLICIT_TERMINAL_ZERO_BOUND.md:294: For primes beyond T, Section 1 may replace the old anchor ratio by r_T.
analysis/squarefree_zero_665/EXPLICIT_TERMINAL_ZERO_BOUND.md:301: because `(891/500)*(201/200)/3=0.59697<3/5`. In Sections 3--4 replace g by
analysis/squarefree_zero_665/LINEAR_CONDITIONAL_VARIANCE.md:334: uniform-bound audit records that logical obstruction.
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "squarefree terminal zero mass",
 "headline": "An exact inverse moment and a summable infinite conditional-variance tail bound terminal zero mass in all fixed phases of the common-exponent squarefree model.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict terminal zero mass ceiling",
   "value": "<665/10^6"
  },
  {
   "name": "inverse moment upper bound",
   "value": "10769/9040"
  },
  {
   "name": "fixed phases",
   "value": "36"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "#212 explicitly imports the certificate at its frozen head. The cutoff scan bounds coefficients and does not certify a full viable panel at that cutoff.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/squarefree_zero_665/README.md",
   "quote": "For each of the 36 fixed phases of the genuine shared-exponent CRT model, the mean-one squarefree local martingale has"
  },
  {
   "line": 5,
   "path": "analysis/squarefree_zero_665/README.md",
   "quote": "\\mathbb P(S_\\infty=0)<665/10^6."
  },
  {
   "line": 18,
   "path": "analysis/squarefree_zero_665/README.md",
   "quote": "it gives \\(10769/9040\\) as an upper bound. Conditional Jensen gives the same bound at 35801. The scan through \\(10^7\\) computes coefficients only; it does not"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "squarefree terminal zero bound",
 "headline": "A certified inverse moment and analytic tail bound the terminal local zero mass below 665 per million in each of the 36 phases.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict terminal zero bound",
   "value": "665/10^6"
  },
  {
   "name": "checked finite inverse",
   "value": "10769/9040"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The squarefree terminal estimate feeds later real-density results. Its own real-window statement uses the earlier fixed-modulus bridge.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/squarefree_zero_665/README.md",
   "quote": "\\mathbb P(S_\\infty=0)<665/10^6."
  },
  {
   "line": 33,
   "path": "analysis/squarefree_zero_665/README.md",
   "quote": "strictly below"
  }
 ]
}
```

## PR #213: Certify a Pell family with nine positives and all 47 H91 negatives
https://github.com/Samsen879/a303656/pull/213 | head 2d08e48a3a29 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r10_pell_nine_h91/README.md`

```text
# A Pell family with nine actual positives and all 47 H91 negatives

This note strengthens #195: the same infinite integer family handles nine exhibited positive shifts, rather than six, and keeps all 47 negative shifts. The full H91 configuration with 16 positives and window pair (16,43) remains unknown. This note does not claim the separate function-field classification or a solution of the A303656 conjecture.

Let beta = 39480499 + 2496966 sqrt(250), of norm one. The attached CRT reconstructs positive R and M with 0 < R < M. For any integer k >= 0 set m=R+Mk, y+w sqrt(250)=beta^m, Z=2wy, and t=500 Z^4+180 Z^2. These t are positive, strictly increasing, and all greater than 31 because m>=1. The guards imply w even, y=1 mod 25, and w=0 mod p^2 at each of 3, 7, 11, 19, 23, 31. Hence 64 divides t and each of these p^4 divides t. In particular 28224 divides t.

For a in {0,1,5,13,16,17,18,26,29}, the coordinates in the checker are integers and their squared norms are t+a; the rational denominators only involve 25 and cancel by y=1 mod 25. One check uses exact polynomial-degree bounds with rational interpolation; the other does symbolic division by y^2-250w^2-1. The factors for a=13 are assembled with Gaussian norm multiplicativity.

For each of the 24 CRT rows the modulus p^2 makes v_p(ct+d)=1 for every k: the matrix of beta^M is the identity modulo p^2, and its initial residue is nonzero modulo p^2 but zero modulo p. The 22 fixed blocks have assigned b=p^j congruent to 3 mod 4
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "frozen Pell-250 construction",
 "headline": "An infinite Pell-250 progression supplies simultaneous two-square witnesses at nine offsets and retains all 47 H91 negative forms.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  195
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#702 (nine identities and 47 negative forms)"
 ],
 "confidence": "HIGH",
 "notes": "Foundational for the frozen orbit. The tenth-offset certificate is at a single index, so it does not replace the uniform family.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r10_pell_nine_h91/README.md",
   "quote": "the same infinite integer family handles nine exhibited positive shifts, rather than six, and keeps all 47 negative shifts. The full H91 configuration with 16"
  },
  {
   "line": 9,
   "path": "analysis/r10_pell_nine_h91/README.md",
   "quote": "For each of the 24 CRT rows the modulus p^2 makes v_p(ct+d)=1 for every k: the matrix of beta^M is the identity modulo p^2, and"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "Pell-250 H91 shifts",
 "headline": "An infinite Pell-250 progression realizes nine integer two-square shifts and all 47 negative H91 requirements via stable exact valuation witnesses.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  195
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "positive shifts",
   "value": "nine"
  },
  {
   "name": "negative shifts",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The principal construction uses Pell powers. Seven prescribed positives remain outside its scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r10_pell_nine_h91/README.md",
   "quote": "keeps all 47 negative shifts"
  },
  {
   "line": 16,
   "path": "analysis/r10_pell_nine_h91/README.md",
   "quote": "Both scripts are finite exact certificates for an infinite family"
  }
 ]
}
```

## PR #238: Certify actual-integer exception bounds of 228 ppm overall and 231 ppm per slice
https://github.com/Samsen879/a303656/pull/238 | head 2fb236f820e5 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r12_joint_phase_228ppm/README.md`

```text
# A common-phase selector gives a 228 ppm actual-integer exception bound

For the equation n = a² + b² + 3ᶜ + 5ᵈ in nonnegative integers, in the actual interval X < n ≤ 2X the upper limiting exception proportion is strictly below 228/10^6. In every fixed class mod 216 it is strictly below 231/10^6. This is not a finite count, an effective threshold, a zero-density result, or a pointwise proof.

The detailed proof below records the selector and tail as distinct inputs. It uses the pinned analytic transfers of #208 and #212; the numerical replay does not reprove those transfers. No stronger unweighted two-point claim is used.

### 固定输入与预期输出

- **#166 几何与有限顺序证书**固定在 `e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`。脚本从该提交读取 `sf35803_rows.json.gz`、`sf35803_extension_certificate.json.gz`、`independent_extension35803_check.py` 和 `refined17_robust_independent.py`。 [冻结目录](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665)
- **真实整数转移**使用 #208 的固定版本 `44bbb5b97bad5ff75649cb48895be9ed92d0f390` 和 #212 的固定版本 `6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60`。这是解析输入，有限程序复验的是几何和数值证书。 [#208 冻结版](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390) · [#212 冻结版](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60)

| 复验项 | 精确输出 |
|---|---:|
| 条件逆矩乘积的上取整分子，分母 \(10^{40}\) | `11347356755922202906345218847573656980115` |
| 五行之后的条件逆矩因子 \(K\) | `15007470831624601/14371504259765625` |
| \(35801<
```

Claim-marker lines:
```text
analysis/r12_joint_phase_228ppm/README.md:1: # A common-phase selector gives a 228 ppm actual-integer exception bound
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "five-row phase selector and 228 ppm bound",
 "headline": "A phase chosen from the common five-row target, with a posterior-safe inverse moment and a signed tail, yields sub-228 ppm overall and sub-231 ppm in each fixed slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  166,
  208,
  212
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling numerator",
   "unit": "per 10^18",
   "value": "227803047565269"
  },
  {
   "name": "per-slice ceiling numerator",
   "unit": "per 10^18",
   "value": "230534015944024"
  },
  {
   "name": "linear tail budget",
   "value": "273/10^6"
  },
  {
   "name": "common seed target count",
   "value": "3220063"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "The five-row selector, inverse-moment interface, and signed additive ledger are reused by #326 and #327.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_joint_phase_228ppm/README.md",
   "quote": "the upper limiting exception proportion is strictly below 228/10^6. In every fixed class mod 216 it is strictly below 231/10^6. This is not a finite"
  },
  {
   "line": 34,
   "path": "analysis/r12_joint_phase_228ppm/README.md",
   "quote": "对每个共同目标 \\(t\\)，选择使存活数 \\(k_\\phi(t)\\) 最大的相位，平局取字典序首项，之后冻结。故冻结后的种子倒数期望为"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "five-row common-phase ppm bound",
 "headline": "A five-row joint selector with a posterior-safe inverse moment bounds the actual dyadic exception limsup below 228 ppm overall and 231 ppm in each fixed class modulo 216.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  166,
  208,
  212
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "228"
  },
  {
   "name": "fixed-slice ceiling",
   "unit": "ppm",
   "value": "231"
  },
  {
   "name": "overall rational numerator at 10^18",
   "value": "227803047565269"
  },
  {
   "name": "fixed-slice rational numerator at 10^18",
   "value": "230534015944024"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A complete asymptotic transfer, with the analytic inputs pinned. #319 reuses the selector and other frozen inputs and only improves one summand.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_joint_phase_228ppm/README.md",
   "quote": "the upper limiting exception proportion is strictly below 228/10^6. In every fixed class mod 216 it is strictly below 231/10^6. This is not a finite"
  },
  {
   "line": 20,
   "path": "analysis/r12_joint_phase_228ppm/README.md",
   "quote": "| 全局、最坏格概率上界向上取整分子，分母 \\(10^{18}\\) | `227803047565269 230534015944024` |"
  }
 ]
}
```

## PR #256: Prove the complete switched quotient sieve mean for fixed theta greater than one
https://github.com/Samsen879/a303656/pull/256 | head c79dbb5a3682 | created 2026-11-29 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/r12_complete_actual_quotient_mean/README.md`

```text
# Complete actual quotient Selberg mean for fixed theta greater than one

**固定 \(\theta>1\) 时，完整商均值已得到匹配的上下渐近。** 小对数素因子、惯性重次以及高层数都可一致控制。一个严格的负偏差对照是 \(\theta=2\)：实际混合项与 CRT 主项之比的极限在 **\(0.9482\) 与 \(0.9490\)** 之间。结合 \(\theta=2.284\) 的正偏差证书，完整模型在两点之间恰有一次向上穿越 \(1\)。

### 完整商均值

固定筛下界 \(Y\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)。记 \(W_R\) 为使用 \(\mathcal P\) 的标准最优一轴 Selberg 平方，\(R=K^\theta\)。令 \(f_Y\) 指示没有 \(\mathcal P\) 素因子的整数，且
\[
\sum_{k\le z} f_Y(k)\sim c_Y z/\sqrt{\log z}.
\]
定义
\[
\begin{aligned}
F_{j,\theta}(\mathbf v)
 &=\sum_{S\subseteq\{1,\ldots,j\}}(-1)^{|S|}
       \sqrt{1-\theta^{-1}\sum_{i\in S}v_i},\\
I_j(\theta)
 &=\frac1{2^j j!}\int_{\substack{v_i>0\\\sum v_i<1}}
       \frac{F_{j,\theta}(\mathbf v)^2}
       {\sqrt{1-\sum v_i}\prod_i v_i}\,d\mathbf v,\qquad
\mathfrak S(\theta)=1+\sum_{j\ge1}I_j(\theta).
\end{aligned}
\]
则对固定 \(\theta>1\)，一致于 \(1/2\le a\le b\le4\)，
\[
\boxed{\displaystyle
 \sum_{aK<k\le bK}W_R(k)
 =(b-a)\frac{c_Y K}{\sqrt{\log K}}\mathfrak S(\theta)
 +o_{\theta,Y}\!\left(\frac K{\sqrt{\log K}}\right).}
\tag{1}
\]
级数收敛。误差也可取为对 \(\theta\) 在 \((1,\infty)\) 的任一固定紧子区间上一致。

在实际素数换元中，取 \(D=X^\alpha,\ E=X^\beta,\ K=X/E\)，要求
\(1-\beta<\alpha<\beta/2\) 且 \(\theta(1-\beta)<\alpha\)。写 \(n+h=ke\) 并先保留整个 \(W_R(k)\)，实际混合项仍由
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
 \int_E^{2E}
 \frac{\displaystyle\sum_{(X+h)/t<k\le(2X+h)/t}W_R(k)}
      {\log t}\,dt
\tag{2}
\]
加 \(O_A(X(\log X)^{-A})\) 给出。式 (1) 直接用于这两个端点。由 \(V_Y(R)\sim 2\sqrt{\log R}/(\pi c_Y)\)，实际混合项除以原来的 CRT 主项，一
```

Claim-marker lines:
```text
analysis/r12_complete_actual_quotient_mean/README.md:62: 令 \(L=\log(4K)\)。对 \(m\le K^\varepsilon\) 取固定 \(\varepsilon<(\theta-1)/4\)；所有 \(d\mid s_k\) 都满足 \(\log(R/(md))\gg_\theta L\)。对乘法函数 \(n w(n)\) 应用任意阶 Selberg–Delange，再分部求和，得到 \(V_Y(u)\) 的任意阶对数展开，由常数项和 \((\log u)^{1/2-j}\) 组成。这里 \(n w(n)\) 由 \
analysis/r12_complete_actual_quotient_mean/README.md:127: To justify the Selberg–Delange input precisely, let the coefficient function be the squarefree supported \(n w(n)\) with value \(p/(p-1)\) at the allowed primes and 0 at excluded prime powers and other primes. It is at most \(\tau_2(n)\); t
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete switched quotient mean",
 "headline": "A divisor-difference identity and summable true layers give a matching switched quotient mean for fixed θ above one, including a strict negative discrepancy at θ equal to two.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  254
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "theta=2 ratio lower endpoint",
   "value": "0.9482"
  },
  {
   "name": "theta=2 ratio upper endpoint",
   "value": "0.9490"
  },
  {
   "name": "crossing upper endpoint",
   "value": "2.284"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The full asymptotic is primary. The positive discrepancy certificate of #254 anchors the crossing conclusion, and this PR excludes θ=1.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_complete_actual_quotient_mean/README.md",
   "quote": "**固定 \\(\\theta>1\\) 时，完整商均值已得到匹配的上下渐近。** 小对数素因子、惯性重次以及高层数都可一致控制。一个严格的负偏差对照是 \\(\\theta=2\\)：实际混合项与 CRT 主项之比的极限在 **\\(0.9482\\) 与 \\(0.9490\\)** 之间。结合 \\(\\theta=2.284\\) 的正偏差证书，完整模型在两点之间恰有一次向上穿越 \\(1\\)。"
  },
  {
   "line": 127,
   "path": "analysis/r12_complete_actual_quotient_mean/README.md",
   "quote": "To justify the Selberg–Delange input precisely, let the coefficient function be the squarefree supported \\(n w(n)\\) with value \\(p/(p-1)\\) at the allowed"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "switched quotient Selberg mean",
 "headline": "For fixed theta greater than one the switched quotient mean has matching asymptotics, yielding a below-CRT ratio at theta two and a unique later crossing.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "ratio lower endpoint at theta=2",
   "value": "0.9482"
  },
  {
   "name": "ratio upper endpoint at theta=2",
   "value": "0.9490"
  },
  {
   "name": "crossing upper endpoint",
   "value": "2.284"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The mean theorem is the principal contribution. The CRT discrepancy is a consequence within the switched sieve, with theta=1 outside scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_complete_actual_quotient_mean/README.md",
   "quote": "完整商均值已得到匹配的上下渐近。"
  },
  {
   "line": 45,
   "path": "analysis/r12_complete_actual_quotient_mean/README.md",
   "quote": "\\boxed{\\displaystyle \\mathcal L(\\theta)=\\frac{2\\sqrt\\theta}{\\pi}\\mathfrak S(\\theta).}"
  }
 ]
}
```

## PR #273: Close the half-support switched mean and identify the full subcritical layer integral
https://github.com/Samsen879/a303656/pull/273 | head 5576186f390b | created 2026-11-29 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/r12_half_sieve_layer_identity/README.md`

```text
# Half-support switched quotient mean and the closed subcritical layer identity

**临界点 \(\theta=1/2\) 已闭合。** 对固定的惯性素数截断，标准最优单轴 Selberg 平方在真实商区间上的均值，等于它的 Selberg 主项加 \(O(K/\log^2 K)\)。这个误差由实际系数的绝对和得到。另一个独立估计补齐了实频率证明的小公因子区间，因此临界点的分层积分也能与主项严格对上。

## 1. 真实商均值

固定 \(Y\ge2\)，记 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)，\(\mathcal D\) 为由这些素数组成的平方自由整数集，包含 \(1\)。定义
\[
w(d)=\prod_{p\mid d}(p-1)^{-1}\quad(d\in\mathcal D),\qquad
V(R)=\sum_{\substack{d\le R\\d\in\mathcal D}}w(d),
\]
并令 \(V_{(d)}\) 表示同一和式中只取与 \(d\) 互素的项。标准最优系数及其平方为
\[
\lambda_d=\frac{\mu(d)d\,w(d)V_{(d)}(R/d)}{V(R)},\qquad
A_R(k)=\sum_{\substack{d\mid k\\d\le R}}\lambda_d,\qquad
W_R(k)=A_R(k)^2.
\]
其余系数置零。对所有实数 \(0\le u\le v\) 和 \(R\ge2\)，有
\[
\boxed{\displaystyle
\sum_{u<k\le v}W_R(k)=\frac{v-u}{V(R)}
   +O_Y\!\left(\frac{R^2}{\log^2(2R)}\right).}
\tag{1}
\]

证明从精确有限恒等式开始：
\[
V(R)A_R(k)=
\sum_{\substack{\ell\le R\\\ell\in\mathcal D}}w(\ell)
    \prod_{p\mid\ell}(1-p\mathbf1_{p\mid k}).
\]
用独立的 Bernoulli\((1/p)\) 变量代换整除指示，各项彼此正交，平方范数为 \(1/V(R)\)。展开左右两边即得 \(\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/V(R)\)。真实区间用两个地板函数计数，每一对的误差绝对值至多 \(1\)。

这里可支付的总误差比 \(R^2\) 小两个对数因子。非负乘法函数均值界给出
\[
\sum_{\substack{d\le x\\d\in\mathcal D}}d\,w(d)
\ll_Y \frac{x}{\sqrt{\log(2x)}}.
\]
具体地，对素数幂上一致有界的非负乘法函数 \(g\)，先展开 \(\sum_{n\le x} g(n)\log n\) 并用 \(\sum_{p^a\le y}a\log p\ll y\)，再对 \(\sum g(n)/n\) 作 Euler 乘积上界，就得到 \(x(\log x)^{-1}\exp(\sum_{p\le x}g(p)/p)\) 型估计。这里 \(g(p)=p/(p-1)\) 在 \(\mathcal P\) 上成立，其素数倒数和为 \(\tfrac12\log\log x+O_Y(1)\)。

再用 \(V(t)\asymp_
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "half-support quotient layer identity",
 "headline": "The actual switched quotient mean and its layer integral agree at half support and all smaller fixed positive exponents, completing the previously open range.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  267
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "critical theta",
   "value": "1/2"
  },
  {
   "name": "boundary error",
   "value": "O(K/\\log^2 K)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Together with the older bands this closes the specified one-axis quotient regime. It does not claim the full two-square pair bound.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_half_sieve_layer_identity/README.md",
   "quote": "**临界点 \\(\\theta=1/2\\) 已闭合。** 对固定的惯性素数截断，标准最优单轴 Selberg 平方在真实商区间上的均值，等于它的 Selberg 主项加 \\(O(K/\\log^2 K)\\)。这个误差由实际系数的绝对和得到。另一个独立估计补齐了实频率证明的小公因子区间，因此临界点的分层积分也能与主项严格对上。"
  },
  {
   "line": 7,
   "path": "analysis/r12_half_sieve_layer_identity/README.md",
   "quote": "固定 \\(Y\\ge2\\)，记 \\(\\mathcal P=\\{p>Y:p\\equiv3\\bmod4\\}\\)，\\(\\mathcal D\\) 为由这些素数组成的平方自由整数集，包含 \\(1\\)。定义"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "at θ=1/2 and all fixed 0<θ≤1/2"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "one-axis Selberg quotient",
 "headline": "For fixed inert cutoff the switched one-axis Selberg quotient and layer integral match at half support and throughout the fixed subcritical range.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "critical support",
   "value": "\\theta=1/2"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "This is a one-axis pair-sieve input, with the original endpoint conventions preserved. A full pair bound is outside the result's scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_half_sieve_layer_identity/README.md",
   "quote": "**临界点 \\(\\theta=1/2\\) 已闭合。** 对固定的惯性素数截断，标准最优单轴 Selberg 平方在真实商区间上的均值，等于它的 Selberg 主项加 \\(O(K/\\log^2 K)\\)。这个误差由实际系数的绝对和得到。另一个独立估计补齐了实频率证明的小公因子区间，因此临界点的分层积分也能与主项严格对上。"
  },
  {
   "line": 143,
   "path": "analysis/r12_half_sieve_layer_identity/README.md",
   "quote": "以下标准库代码核对两种振幅、原 CRT 与换元得到的全部三元组、以及单一商区间的地板计数。\\(h=6=(27+5)-(1+25)\\) 的 \\(n=X\\) 行被排除，\\(h=12=(9+5)-(1+1)\\) 的 \\(n=2X\\) 行被纳入。最后一行检查小公因子除数对 \\(7,11\\)，其最小公倍数 \\(77\\) 超过该次真实商区间的长度，仍恰好命中一次。"
  }
 ]
}
```

## PR #275: Exclude all regular Pell-morphism norms for the seven missing H91 offsets
https://github.com/Samsen879/a303656/pull/275 | head 13053e07f037 | created 2026-11-29 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/r12_pell_regular_pullback_obstruction/README.md`

```text
# Inert odd-valuation obstruction under all regular Pell self-maps

**排除了七个缺失偏移在所有非恒定 Pell 正则自映射后的范数恒等式。** 这包括任意有理平移、任意整数幂，以及这些映射之后的任意奇次有理下拉。结论允许用任意有理函数作两平方坐标，比固定方向管和原 conic 上的恒等式排除更广。原整数轨的九条正恒等式和全部 47 条负证已复验，包括 \(e=73\)。本轮没有取得孤立整数参数上的第十条表示。 [#213 的原整数轨](https://github.com/Samsen879/a303656/pull/213) · [#242 的原 conic 障碍](https://github.com/Samsen879/a303656/pull/242)

### 为什么平移和平方下拉都不能解除障碍

记 \(\mathcal T:Y^2-250W^2=1\)，写 \(U=Y+W\sqrt{250}\)、\(Z=2YW\)、\(T(U)=500Z^4+180Z^2\)。对每个 \(a\in\{2,4,8,9,10,20,25\}\)，下表给出一个 \(p\equiv3\pmod8\)，使 \(250\) 在模 \(p\) 下为非平方。令
\[
U(s)=\frac{1+250s^2+2s\sqrt{250}}{1-250s^2}.
\]
所有表项都满足 \(T(U(s))+a\equiv p\lambda\pmod{p^2}\)，且 \(0<\lambda<p\)。

| \(a\) | \(p\) | \(s\) | \(\lambda\) |
|---:|---:|---:|---:|
| 2 | 211 | 103 | 114 |
| 4 | 19 | 9 | 4 |
| 8 | 251 | 103 | 180 |
| 9 | 11 | 1 | 5 |
| 10 | 139 | 20 | 65 |
| 20 | 131 | 13 | 21 |
| 25 | 179 | 2 | 166 |

关键恒等式是
\[
1000Z^2=U^4+U^{-4}-2.
\]
因此乘四阶扭点不改变 \(T\)。在模 \(p^2\) 的范数一群中，模 \(p\) 的约化落在阶 \(p+1\) 的群内，约化核是奇阶 \(p\)-群。因为 \(p\equiv3\pmod8\)，其 2-主部分的指数至多为 4。

现在任取 \(\delta\in\mathcal T(\mathbb Q)\) 和 \(N=2^e\)。由于 \(250\) 在模 \(p\) 下非平方，范数为一强制 \(\delta\) 的两个坐标均为 \(p\)-进整数，故可模 \(p^2\) 约化。将表中见证的 2-主分量换成 \(\delta\) 的 2-主分量，得到 \(\widetilde U\)。这个替换只乘了一个四阶扭点，故仍有 \(T(\widetilde U)+a\equiv p\lambda\)。而 \(\delta^{-1}\widetilde U\) 属于奇阶部分，必有一个 \(N\) 次根。这个根的 \(Y+1\) 是单位，可用参数 \(s=W/(Y+1)\) 实现其模 \(p^2\) 类。整个有理同余类都给出精确奇赋值，有限个有理函数极点无法避开它。惰性素数处的两平方和只能取偶赋值，所以 \(T(\delta U^{2^e})+a\) 不是函数域中的两平方和。

若幂指数还含奇因子 \(q\)，沿 \
```

Claim-marker lines:
```text
analysis/r12_pell_regular_pullback_obstruction/README.md:1: # Inert odd-valuation obstruction under all regular Pell self-maps
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "regular Pell morphism barrier",
 "headline": "None of the seven missing uniform Gaussian norm identities can appear after a nonconstant regular Pell self-map or an additional odd-degree rational pullback.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The scope covers all regular self-maps and odd-degree pullbacks. The literal surviving index is outside the conclusion.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_regular_pullback_obstruction/README.md",
   "quote": "**排除了七个缺失偏移在所有非恒定 Pell 正则自映射后的范数恒等式。** 这包括任意有理平移、任意整数幂，以及这些映射之后的任意奇次有理下拉。结论允许用任意有理函数作两平方坐标，比固定方向管和原 conic 上的恒等式排除更广。原整数轨的九条正恒等式和全部 47 条负证已复验，包括 \\(e=73\\)。本轮没有取得孤立整数参数上的第十条表示。 [#213 的原整数轨](https://github.com/Samsen879/a303656/pull/213) · [#242 的原 conic 障碍](https://github.com/Samsen879/a303656/pull/242)"
  },
  {
   "line": 11,
   "path": "analysis/r12_pell_regular_pullback_obstruction/README.md",
   "quote": "所有表项都满足 \\(T(U(s))+a\\equiv p\\lambda\\pmod{p^2}\\)，且 \\(0<\\lambda<p\\)。"
  },
  {
   "line": 41,
   "path": "analysis/r12_pell_regular_pullback_obstruction/README.md",
   "quote": "实际 \\(k=47\\) 仍满足 \\(v_{79}(t+9)=2,\\ v_{83}(t+9)=0\\)，甚至 \\(v_{11}(t+9)=0\\)。因此表中的模 \\(11\\) 障碍确实裁定的是**恒等式**，没有否决这个实际整数点。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "Pell-250 pullback norm barrier",
 "headline": "A Gaussian norm identity for any of the seven missing H91 offsets remains impossible after regular Pell self-maps and subsequent odd-degree rational pullbacks.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  242
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "missing offsets",
   "value": "7"
  },
  {
   "name": "replayed positives",
   "value": "九"
  },
  {
   "name": "replayed negatives",
   "value": "47"
  },
  {
   "name": "unresolved integer index",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The method barrier is functional. #213 supplies frozen integer-track controls; isolated k=47 is outside the exclusion.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_pell_regular_pullback_obstruction/README.md",
   "quote": "**排除了七个缺失偏移在所有非恒定 Pell 正则自映射后的范数恒等式。** 这包括任意有理平移、任意整数幂，以及这些映射之后的任意奇次有理下拉。"
  },
  {
   "line": 46,
   "path": "analysis/r12_pell_regular_pullback_obstruction/README.md",
   "quote": "For an odd-degree rational function field pullback, the constant extension by \\(i\\) remains a field and commutes with base change. Transitivity and compatibility of the"
  }
 ]
}
```

## PR #303: Close all eleven designated native graph charts with one exact checker
https://github.com/Samsen879/a303656/pull/303 | head e8b6d6509ae3 | created 2026-11-29 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/research/r12_native_eleven_graph_closure/README.md`

```text
# One uniform closure certificate for all eleven designated native graph charts

**All seven remaining designated charts \(\alpha=0,5,6,7,8,9,10\) have zero roots modulo \(11^{10}\).** One generator verifies the same pair of original-row formulas on all seven linear heads. I also ran it on all eleven labels as a regression against the earlier \(\alpha=1,2,3,4\) closures. Each newly checked chart has a selected native fibre with exactly \(11^{31}\) original ninth-layer roots and zero tenth lifts. [Pinned chart index](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template) · [Earlier \(\alpha=4\) closure](https://github.com/Samsen879/a303656/pull/298)

### Uniform source-row certificate

Set \(p=11\), and use zero-based original row numbers. The generator uses the pinned index‑76 evaluator at twist \(1\) and gauge \(x_0=1\). It retains the pinned raw head-coordinate swap at \(\alpha=7\).

Write the pinned raw head as \(h_0+U h_U+V h_V+A h_A\). The original eighth-layer row 27 is
\[
F_{27}\equiv p^7\kappa_\alpha
 \det(h_A,\eta_{0:2}-h_0-Uh_U-Vh_V)^2\pmod{p^8}.
\]
Each \(\kappa_\alpha\) is a unit. Thus every eighth-layer root lies on the linear head. The checker parametrizes it by adding \(pz\) in a coordinate complementary to \(h_A\).

Use the pinned \(A\) coordinate for row 15, and set \(a=A\) when \(\varepsilon=0\), \(a=U-A\) when \(\varepsilon=1\). On the **entire linear head**, the original normalized rows sat
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "eleven designated native graph closures",
 "headline": "The same weighted original-row identity closes layer ten on all eleven designated chart regions, with literal layer-nine witnesses and a single replay generator.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  217,
  219,
  223
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "newly closed regions",
   "value": "seven"
  },
  {
   "name": "verified regions",
   "value": "eleven"
  },
  {
   "name": "exact evaluations",
   "value": "3,324"
  },
  {
   "name": "ninth-layer roots per selected fiber",
   "value": "11^{31}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The checker reproduces the old chart closures on the designated regions, not the complete mod-121 parents. The previously closed α=4 region is cited to #298.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_native_eleven_graph_closure/README.md",
   "quote": "**All seven remaining designated charts \\(\\alpha=0,5,6,7,8,9,10\\) have zero roots modulo \\(11^{10}\\).** One generator verifies the same pair of original-row formulas on all"
  },
  {
   "line": 27,
   "path": "analysis/research/r12_native_eleven_graph_closure/README.md",
   "quote": "\\boxed{F_{29}-55F_{27}\\equiv p^9U^2(2U-a)\\pmod{p^{10}}.}"
  },
  {
   "line": 43,
   "path": "analysis/research/r12_native_eleven_graph_closure/README.md",
   "quote": "The witness fibres use \\(U=3,V=0,A=3\\varepsilon\\), and \\(Z=(0,0,0,0,Z_4)\\) in the pinned normalization. The generator chooses \\(Z_4\\) by solving the scalar equation \\(\\ell_\\alpha=2\\), then"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "One weighted original-row identity closes the seven remaining pinned chart regions"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-76 designated graph charts",
 "headline": "A uniform exact checker certifies no tenth-layer roots on the eleven designated index-76 graph charts and preserves ninth-layer witnesses.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "exact evaluations",
   "value": "3,324"
  },
  {
   "name": "designated charts",
   "value": "eleven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Closes an obstruction in the pinned chart regions. Full mod-121 parent balls remain outside scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_native_eleven_graph_closure/README.md",
   "quote": "have zero roots modulo"
  },
  {
   "line": 7,
   "path": "analysis/research/r12_native_eleven_graph_closure/README.md",
   "quote": "pinned index‑76 evaluator"
  }
 ]
}
```

## PR #321: Certify 348,497 common-parent rows through exact joined fibers
https://github.com/Samsen879/a303656/pull/321 | head 0f80d1032d96 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/research/r12_conditional_fibers_348497/README.md`

```text
# Exact shared-fiber refinement for a 66-row common parent

**66 rows are certified on one common parent across all 180 original branches.** The fixed set is the certified 65 plus row **167**. The corrected full replay checked 342 outer leaves, retained the joint 5/29 condition, and found a minimum margin of **757,557** in units of \(10^{-12}\). This supersedes the provisional margin of 3,776,245. A fallback loop had reused the frozen anchor-mask variable for a margin. The corrected loop keeps the mask immutable and checks containment for every child.

For every one of the 36 phases and every independently specified native row-target vector, the certificate supplies one common parent satisfying the inherited panel and all 66 selected rows. The inherited finite-wing restoration still applies because the selected rows’ periods divide the frozen parent moduli. The certificate concerns finite-panel CRT existence. Height relative to a prescribed \(n\) and a genuine two-square remainder remain open.

| Branch | Old margin for this set | Certified margin |
|---|---:|---:|
| Direct \((0,15)\), worst of all 133 native target pairs | −4,187,787,239 | 56,982,057,595 |
| \((1,6), E=(2,4,5,8)\), all targets in the branch | −3,057,621,949 | 11,240,114,077 |
| \((1,6), E=(1,5,8),\nu_{151}=0\) | −1,219,762,335 | **757,557** |
| \((1,6), E=(1,2,7,8),\nu_{151}=0\) | −380,984,781 | 349,748,499 |
| \((1,14), E=(1,2,4,7)\) | −3,383,384,604 | 13,335,116,037 |

The first two refinements work for **
```

Claim-marker lines:
```text
analysis/research/r12_conditional_fibers_348497/README.md:3: **66 rows are certified on one common parent across all 180 original branches.** The fixed set is the certified 65 plus row **167**. The corrected full replay checked 342 outer leaves, retained the joint 5/29 condition, and found a minimum 
analysis/research/r12_conditional_fibers_348497/README.md:27: When a bound is insufficient, the checker freezes \(\nu_{2251}\), then \(\nu_{163}\) if needed. Row 163 shares \(y\bmod3\) and reads \(x\bmod81\). Each point in the pair grid has nine compatible \(x\bmod81\) lifts, so the checker removes it
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "common-parent exact joined fibers",
 "headline": "Exact joined-fiber counts with immutable anchor masks certify the full 66-row common-parent extension across all phases and inherited branches.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  302,
  307
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "covered physical rows",
   "value": "348,497 of the 348,511"
  },
  {
   "name": "restored rows",
   "value": "66"
  },
  {
   "name": "refined leaves",
   "value": "342"
  },
  {
   "name": "original branches",
   "value": "180"
  },
  {
   "name": "minimum margin in units 10^-12",
   "value": "757,557"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Largest all-phase coverage established in the batch; #323 certifies an extra row only phase-locally. The earlier ledger obstruction remains scoped to its original laws.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_conditional_fibers_348497/README.md",
   "quote": "The corrected full replay checked 342 outer leaves, retained the joint 5/29 condition, and found a minimum margin of **757,557** in units of \\(10^{-12}\\). This"
  },
  {
   "line": 5,
   "path": "analysis/research/r12_conditional_fibers_348497/README.md",
   "quote": "For every one of the 36 phases and every independently specified native row-target vector, the certificate supplies one common parent satisfying the inherited panel and"
  },
  {
   "line": 32,
   "path": "analysis/research/r12_conditional_fibers_348497/README.md",
   "quote": "The independent full root replay in `replay_log.txt` verifies 66 restored rows, hence 348,497 of the 348,511 panel rows. It leaves 14 gaps, largest 523. Recreate"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "common-parent native row panel",
 "headline": "Exact joined native fibers restore one more row, certifying 348,497 out of 348,511 panel rows across all phases and original branches.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  302,
  307
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "certified rows",
   "value": "348,497"
  },
  {
   "name": "open rows",
   "value": "14"
  },
  {
   "name": "original branches",
   "value": "180"
  },
  {
   "name": "minimum margin",
   "value": "757,557"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The common parent can vary with phase and the row-target vector. The replay corrects the immutable anchor masks.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_conditional_fibers_348497/README.md",
   "quote": "66 rows are certified on one common parent across all 180 original branches"
  },
  {
   "line": 32,
   "path": "analysis/research/r12_conditional_fibers_348497/README.md",
   "quote": "348,497 of the 348,511 panel rows"
  }
 ]
}
```

## PR #326: Lower the actual asymptotic exception bound below 226.779 ppm
https://github.com/Samsen879/a303656/pull/326 | head d500629173b7 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/research/r12_combined_tail_226779ppm/README.md`

```text
# An actual asymptotic exception ceiling below 226.779 ppm

沿用 #238 的五行选择器、条件逆矩和真实整数转移，重算有限尾后，**A303656 在 \(X<n\le2X\) 的例外比例上极限严格低于 226.779 ppm，每个固定模 \(216\) 切片严格低于 229.498 ppm**。精确上界分别为 \(226778648205542/10^{18}\) 和 \(229497335790477/10^{18}\)。这两个界均小于只替换 \(p=36343\) 时的上界。它们是渐近上界，例外密度是否为零仍然开放。

有限复验独立重算了旧的 330,484 行、贡献排序及替换量。选择规则固定为旧贡献最大的 40 行，再并入完全新鲜和部分共享两类各自最大的 15 行，去重后共 66 行。五行种子、逆矩和 \(10^7\) 以上的解析尾沿用冻结版本。 [#238 冻结验证器](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/verify_228.py) · [#166 冻结证书](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665)

### 完整前缀下的分类与界

对惯性素数 \(p>35801\)，设 \(A=\operatorname{ord}_p(9)\)、\(B=\operatorname{ord}_p(5^{18})\)。令 \(U,V\) 分别为从 \(7\) 起所有先前惯性行的两轴阶数的最小公倍数。计算
\[
a=A/\gcd(A,U),\qquad b=B/\gcd(B,V).
\]
给定完整旧指数纤维后，新标签是两个独立均匀子群陪集元素的和，陪集大小恰为 \(a,b\)。这是分别对两轴应用 CRT 的结果。旧目标给定后，旧存活事件在每个这样的纤维上恒定。

| 分类 | 判据 | 全有限尾 | 旧贡献前 40 行 |
|---|---|---:|---:|
| 完全新鲜 | \((a,b)=(A,B)\) | 38,137 | 4 |
| 部分共享 | \((a,b)\ne(A,B)\)，且 \(\max(a,b)>1\) | 39,008 | 0 |
| 全共享 | \(a=b=1\) | 253,339 | 36 |

固定相位和完整旧目标历史。令 \(m\) 为旧存活质量，\(S=m/\delta\) 为归一化质量，\(w_t\) 为存活指数的新标签分布。新目标在 \(\mathbb F_p\) 均匀，因此
\[
\operatorname{Var}(\Delta S\mid\mathcal F_{p^-})
=\frac{pS}{\delta(p-1)^2}\,m\left(\sum_t w_t^2-\frac1p\right).
\]
括号连同 \(m\) 有两种可取最小值的上界。

- **纤维碰撞。** 令 \(\nu_\xi\) 为旧指数纤维 \(\xi\) 上的标签分布。由凸性，
  \[
  m\left(\sum w_t^2-\frac1p\right)
  \le \int_{\rm 存活}\
```

Claim-marker lines:
```text
analysis/research/r12_combined_tail_226779ppm/README.md:1: # An actual asymptotic exception ceiling below 226.779 ppm
analysis/research/r12_combined_tail_226779ppm/README.md:3: 沿用 #238 的五行选择器、条件逆矩和真实整数转移，重算有限尾后，**A303656 在 \(X<n\le2X\) 的例外比例上极限严格低于 226.779 ppm，每个固定模 \(216\) 切片严格低于 229.498 ppm**。精确上界分别为 \(226778648205542/10^{18}\) 和 \(229497335790477/10^{18}\)。这两个界均小于只替换 \(p=36343\) 时的上界。它们是渐近上界，例外密度是否为零仍然开放。
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "combined complete-prefix variance tail",
 "headline": "Complete-prefix fibre averaging and actual prior atom bounds replace certified upper summands across the finite tail, lowering the actual exception ceiling.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  166,
  208,
  212,
  238
 ],
 "supersedes": [
  319
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "value": "226778648205542/10^{18}"
  },
  {
   "name": "fixed-slice ceiling",
   "value": "229497335790477/10^{18}"
  },
  {
   "name": "new additive tail numerator",
   "unit": "per 10^24",
   "value": "271772074279126736580"
  },
  {
   "name": "recomputed finite rows",
   "value": "330,484"
  },
  {
   "name": "exact selected rows",
   "value": "66"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#327 imports this exact additive ledger and subtracts certified summands from it. The comparison to #319 concerns the one-row ceiling.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_combined_tail_226779ppm/README.md",
   "quote": "精确上界分别为 \\(226778648205542/10^{18}\\) 和 \\(229497335790477/10^{18}\\)。这两个界均小于只替换 \\(p=36343\\) 时的上界。它们是渐近上界，例外密度是否为零仍然开放。"
  },
  {
   "line": 5,
   "path": "analysis/research/r12_combined_tail_226779ppm/README.md",
   "quote": "330,484 行、贡献排序及替换量。选择规则固定为旧贡献最大的 40 行，再并入完全新鲜和部分共享两类各自最大的 15 行，去重后共 66 行。五行种子、逆矩和 \\(10^7\\) 以上的解析尾沿用冻结版本。 [#238 冻结验证器](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/verify_228.py) · [#166 冻结证书](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665)"
  },
  {
   "line": 63,
   "path": "analysis/research/r12_combined_tail_226779ppm/README.md",
   "quote": "the exact posterior is `(131/1341)*(9/981)` because the distribution of the relevant u residue retains one of nine classes. The included root log uses this corrected"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ppm chain",
 "headline": "Exact complete-prefix averaging lowers the actual asymptotic exception ceilings overall and on each fixed mod-216 slice via finite-tail replacement.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  166,
  208,
  212,
  238
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "value": "226778648205542/10^{18}"
  },
  {
   "name": "slice ceiling",
   "value": "229497335790477/10^{18}"
  },
  {
   "name": "replayed tail rows",
   "value": "330,484"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "Reuses the existing selector and inverse moment. Later numeric improvements may retain its argument.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_combined_tail_226779ppm/README.md",
   "quote": "沿用 #238 的五行选择器、条件逆矩和真实整数转移，重算有限尾后，**A303656 在 \\(X<n\\le2X\\) 的例外比例上极限严格低于 226.779 ppm，每个固定模 \\(216\\) 切片严格低于 229.498 ppm**。精确上界分别为 \\(226778648205542/10^{18}\\) 和 \\(229497335790477/10^{18}\\)。这两个界均小于只替换 \\(p=36343\\) 时的上界。它们是渐近上界，例外密度是否为零仍然开放。"
  },
  {
   "line": 5,
   "path": "analysis/research/r12_combined_tail_226779ppm/README.md",
   "quote": "有限复验独立重算了旧的 330,484 行、贡献排序及替换量。选择规则固定为旧贡献最大的 40 行，再并入完全新鲜和部分共享两类各自最大的 15 行，去重后共 66 行。五行种子、逆矩和 \\(10^7\\) 以上的解析尾沿用冻结版本。 [#238 冻结验证器](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/verify_228.py) · [#166 冻结证书](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665)"
  },
  {
   "line": 63,
   "path": "analysis/research/r12_combined_tail_226779ppm/README.md",
   "quote": "Run `python replay.py` for the entire finite ledger, the 66 ranked exact rows, and the actual posterior example. In that example the exact posterior is"
  }
 ]
}
```

## PR #327: A303656: exact fresh-row second moments give a 226.437 ppm bound
https://github.com/Samsen879/a303656/pull/327 | head 1fb41d9aaa02 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r12_fully_fresh_second_moment/README.md`

```text
# A303656: exact conditional second moments for fully fresh rows

This note uses the same bounded phase selector and genuine-integer transfer as [#238](https://github.com/Samsen879/a303656/pull/238), [#208](https://github.com/Samsen879/a303656/pull/208) and [#212](https://github.com/Samsen879/a303656/pull/212). It replaces a linear conditional variance estimate at 38,137 rows of the [#326 tail certificate](https://github.com/Samsen879/a303656/tree/d500629173b741501781f839e681b50d8471c9e7) by an exact multiplicative second-moment recurrence. This is not a pointwise result, a zero-density claim, or a finite-X threshold.

## A transferable step

In a fixed phase, let the exponent pair be Haar on the product of the two inverse limits of the exponent order coordinates. At an inert prime p, the target is uniform on F_p, independent of past target residues by CRT. Given the complete target history before p, let S be the normalized surviving mass, and w_t be its normalized mass lying on current label value t (so sum w_t = S). The next mass is (p/(p-1))(S-w_T), where T is the uniform target residue. It has conditional expectation S. Its increment has conditional variance

    p/(p-1)^2 * (sum_t w_t^2 - S^2/p).

If the current orders of 9 and 5^18 are separately coprime to the corresponding complete previous order LCMs, the normalized surviving mass factors across both new exponent coordinates, irrespective of the values of the past targets. In particular, w_t = S nu(t), with nu the pr
```

Claim-marker lines:
```text
analysis/r12_fully_fresh_second_moment/README.md:3: This note uses the same bounded phase selector and genuine-integer transfer as [#238](https://github.com/Samsen879/a303656/pull/238), [#208](https://github.com/Samsen879/a303656/pull/208) and [#212](https://github.com/Samsen879/a303656/pull
analysis/r12_fully_fresh_second_moment/README.md:15: Fix the entire history at Y = 35801. Write W = E(S^2 | F_Y) and m = S_Y. At a fully fresh row, replace W by (1+d)W. At all other rows retain the linear bound c*S from #326, which gives an additive increment at most c*m by the martingale pro
analysis/r12_fully_fresh_second_moment/README.md:21: - Overall limit superior of the actual integer exception fraction in X < n <= 2X: at most 226436847965759 / 10^18 (less than 226.437 ppm).
analysis/r12_fully_fresh_second_moment/README.md:22: - Limit superior within each fixed mod-216 slice, normalized by its number of integers: at most 229147939726336 / 10^18 (less than 229.148 ppm).
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "fresh-row multiplicative second moments",
 "headline": "Exact conditional second moments on fully fresh rows replace matched additive ledger costs, producing a mixed multiplicative-linear tail and a smaller actual density bound.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  208,
  212,
  238,
  326
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "value": "226436847965759 / 10^18"
  },
  {
   "name": "fixed-slice ceiling",
   "value": "229147939726336 / 10^18"
  },
  {
   "name": "fully fresh rows removed",
   "value": "38,137"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3725 wave3 X5"
 ],
 "confidence": "HIGH",
 "notes": "The fresh-row tail is reused in #336 and #340 and is on the quantitative spine named by the seed.",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/r12_fully_fresh_second_moment/README.md",
   "quote": "This is an exact conditional statement, not an independence assumption for survival events. It applies after seed phase selection because that selection reads only old"
  },
  {
   "line": 15,
   "path": "analysis/r12_fully_fresh_second_moment/README.md",
   "quote": "Fix the entire history at Y = 35801. Write W = E(S^2 | F_Y) and m = S_Y. At a fully fresh row, replace W"
  },
  {
   "line": 21,
   "path": "analysis/r12_fully_fresh_second_moment/README.md",
   "quote": "- Overall limit superior of the actual integer exception fraction in X < n <= 2X: at most 226436847965759 / 10^18 (less than 226.437 ppm)."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "fully fresh second moment ppm",
 "headline": "An exact multiplicative second-moment step for fully fresh rows sharpens the limiting actual exceptional fraction below 226.437 ppm overall.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  208,
  212,
  238,
  326
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall limsup",
   "value": "226436847965759 / 10^18"
  },
  {
   "name": "fixed-slice limsup",
   "value": "229147939726336 / 10^18"
  },
  {
   "name": "subtracted fully fresh rows",
   "value": "38,137"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A historical local improvement using the existing transfer and tail inputs. The shared-row control limits the multiplier to fully fresh rows.",
 "evidence": [
  {
   "line": 21,
   "path": "analysis/r12_fully_fresh_second_moment/README.md",
   "quote": "226436847965759 / 10^18 (less than 226.437 ppm)"
  },
  {
   "line": 22,
   "path": "analysis/r12_fully_fresh_second_moment/README.md",
   "quote": "229147939726336 / 10^18 (less than 229.148 ppm)"
  }
 ]
}
```

## PR #331: A303656: certify fixed 67-row CRT extension across all branches
https://github.com/Samsen879/a303656/pull/331 | head 2ee6df41e8c5 | created 2026-11-29 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/r12_global_67_crt/README.md`

```text
# Fixed 67-row common-parent certificate across all phases

This extends the fixed set in [#321](https://github.com/Samsen879/a303656/pull/321) by physical row 191. Together with the inherited panel it certifies 348,498 of 348,511 physical rows up to five million, leaving the thirteen gaps {37,41,47,59,83,103,107,139,223,367,439,499,523}. The claim is for every native target vector and each phase, on one common CRT parent. It retains the inherited joint 5/29 condition and arbitrary qualified finite wings, as all new row periods are within the same frozen parent. It is not a bound on the exponents relative to a prescribed integer n and does not assert that the remainder of n is a two-square norm.

The verified replay checks all 180 original branches via 333 leaves, with minimum 8,375,768 units of 10^-12 at phase (1,9), E=(0,3,6,7), actual n=123 mod 133. The previously known failing (1,14), E=(0,2,3,6) branch, n=3 mod 133, improves from -6,128,963,774 in the old ledger to 8,546,743,854. The direct phases (1,5), (1,7), (1,17) each test all 133 native target pairs and retain least legal-choice margins above zero. The complete phase (1,0) continues to use the separately checked [#323](https://github.com/Samsen879/a303656/pull/323) gate.

## How the new guard works

Enumerate the profiles left by exact masks for rows 11 and 151 on the 125 by 125 guard grid; keep the full five-component counts for x mod 5, not one nominal loss or a best single stripe. The total guard loss uses the m
```

Claim-marker lines:
```text
analysis/r12_global_67_crt/README.md:5: The verified replay checks all 180 original branches via 333 leaves, with minimum 8,375,768 units of 10^-12 at phase (1,9), E=(0,3,6,7), actual n=123 mod 133. The previously known failing (1,14), E=(0,2,3,6) branch, n=3 mod 133, improves fr
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "fixed all-phase 67-row frontier",
 "headline": "Shared-stripe guards and marginal-preserving weights certify the same 67 additional rows for every phase and target branch, reaching 348,498 total native rows.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  302,
  307,
  321,
  323
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint native rows",
   "value": "348,498"
  },
  {
   "name": "eligible rows",
   "value": "348,511"
  },
  {
   "name": "original branches",
   "value": "180"
  },
  {
   "name": "replay leaves",
   "value": "333"
  },
  {
   "name": "least margin",
   "value": "8,375,768"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The all-phase frontier is the base used by subsequent local fixed-68 attempts. The existing phase-(1,0) gate is a needed input.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_global_67_crt/README.md",
   "quote": "This extends the fixed set in [#321](https://github.com/Samsen879/a303656/pull/321) by physical row 191. Together with the inherited panel it certifies 348,498 of 348,511 physical"
  },
  {
   "line": 5,
   "path": "analysis/r12_global_67_crt/README.md",
   "quote": "The verified replay checks all 180 original branches via 333 leaves, with minimum 8,375,768 units of 10^-12 at phase (1,9), E=(0,3,6,7), actual"
  },
  {
   "line": 11,
   "path": "analysis/r12_global_67_crt/README.md",
   "quote": "On the 405 by 3 mixed grid, first remove the actual row-163 target and keep the mass recovered relative to its worst"
  },
  {
   "line": 17,
   "path": "analysis/r12_global_67_crt/README.md",
   "quote": "Recreate the pinned order tables and helper directory using [#302](https://github.com/Samsen879/a303656/pull/302), [#307](https://github.com/Samsen879/a303656/pull/307), and the files in [#321](https://github.com/Samsen879/a303656/tree/0f80d1032d969c542fc281ba352ddb0c33dcd3fb/analysis/research/r12_conditional_fibers_348497) and [#323](https://github.com/Samsen879/a303656/tree/6558e876a6d3ea258d623357688dfecf2eb0de29/analysis/research/r12_crt_join_phase_local_67). Copy guard67.py and global67.py"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "common-parent CRT coverage",
 "headline": "Adding physical row 191 to the inherited panel certifies native common-parent coverage across all branches and leaves 13 physical rows uncovered.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  302,
  307,
  321,
  323
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "covered rows",
   "value": "348,498"
  },
  {
   "name": "total rows",
   "value": "348,511"
  },
  {
   "name": "branches",
   "value": "180"
  },
  {
   "name": "leaves",
   "value": "333"
  },
  {
   "name": "minimum margin",
   "unit": "10^-12",
   "value": "8,375,768"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The extension retains the inherited panel and wings. Coverage concerns native target vectors on a common CRT parent.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_global_67_crt/README.md",
   "quote": "it certifies 348,498 of 348,511 physical rows up to five million, leaving the thirteen gaps {37,41,47,59,83,103,107,139,223,367,439,499,523}. The claim is for every native target vector and"
  },
  {
   "line": 5,
   "path": "analysis/r12_global_67_crt/README.md",
   "quote": "The verified replay checks all 180 original branches via 333 leaves, with minimum 8,375,768 units of 10^-12 at phase (1,9), E=(0,3,6,7), actual n=123 mod 133."
  }
 ]
}
```

## PR #439: Compress the index-7 obstruction to a literal cubic convolution jet
https://github.com/Samsen879/a303656/pull/439 | head 26c05f3a53d0 | created 2026-11-29 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/index7_cubic_jet_closure/README.md`

```text
**The literal catalog index-7 seed has no \(11\)-adic lift in the fixed evaluator.** The earlier parent partition is exhaustive, and both remaining branches are now excluded. For the rank-zero \(m=7\) branch, I traced the \(8z^3\) carry to four terms of the original convolution. The identity holds on the larger ninth-layer chart, before imposing the norm-pair condition.

### Where the cubic comes from

Set \(p=11\). Use \(k=(1740,1722,1688,1362)\), twist \(1\), gauge \(x_1=1\), and zero-based original rows. On the unreduced ninth-layer chart of #427, write \(r=R+f(s,W)\) and \(z=V+g(s,W)\). Keep \((s,W,I,J,r)\) fixed. Increasing \(z\) by one moves the five physical free coordinates \(27,\ldots,31\) by
\[
p^3\delta(s),\qquad \delta(s)=9\bigl(8,-5,5-4p(10+7s),0,1\bigr).
\]
This follows directly from \(T=9(pV-10-10s-3s^2)\) and \(d=4(pR-(5+5s)W-(10+7s)T)\). [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Ninth-layer chart #427](https://github.com/Samsen879/a303656/pull/427)

Introduce a formal displacement \(t\delta(s)\) in the free coordinates and solve the original 27 regular equations in \((\mathbb Z/121)[t]/(t^4)\). For the literal evaluator let \(A_i,B_i,C_i\) be its convolution coefficients. Original row 28 is
\[
F_{28}=[T^{29}](AB-C^2)=\sum_{i=13}^{16}(A_iB_{29-i}-C_iC_{29-i}).
\]
The four contributions to its \(t^3\) coefficient are:

| \(s\) | \(i=13,14,15
```

Claim-marker lines:
```text
analysis/index7_cubic_jet_closure/README.md:27: This replaces the 1,380 separate norm-pair node checks with **158 graph evaluations and two mod-121 jets**. The original-coordinate controls include a point failing only row 28, a matched point also failing row 14, and a point on the larger
analysis/index7_cubic_jet_closure/README.md:35: The later entries use the previously checked exact transitions on those two disjoint strata. At level five only \(m=0,7\) remain on the rank-zero side, alongside all 110 rank-one parents. At level six \(m=0\) fails and 77 rank-one parents r
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-7 literal field-seed closure",
 "headline": "The exhaustive parent partition rules out the full pinned index-7 seed, with a cubic in four original convolution terms closing the final rank-zero route.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  217,
  397,
  401,
  403,
  407,
  410,
  412,
  415,
  420,
  423,
  427,
  431
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "graph evaluations",
   "value": "158"
  },
  {
   "name": "previous norm-pair checks",
   "value": "1,380"
  },
  {
   "name": "fourth-layer parents",
   "value": "231"
  },
  {
   "name": "eleventh-layer parents",
   "value": "0"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Full seed-level terminal result. Earlier supporting transitions account for exhaustion and the final rank-one veto; this PR verifies entry coverage and the rank-zero cubic on the larger chart.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index7_cubic_jet_closure/README.md",
   "quote": "seed has no"
  },
  {
   "line": 1,
   "path": "analysis/index7_cubic_jet_closure/README.md",
   "quote": "The earlier parent partition is exhaustive, and both remaining branches are now excluded."
  },
  {
   "line": 27,
   "path": "analysis/index7_cubic_jet_closure/README.md",
   "quote": "This replaces the 1,380 separate norm-pair node checks with **158 graph evaluations and two mod-121 jets**."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-7 cubic lift closure",
 "headline": "Two literal cubic jets and earlier lift transitions certify that the fixed index-7 catalog seed has no eleventh-layer roots.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  394,
  397,
  410,
  426,
  427
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "graph evaluations",
   "value": "158"
  },
  {
   "name": "jet modulus",
   "value": "121"
  },
  {
   "name": "eleventh-layer parents",
   "value": "0"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This removes a pinned catalog seed. The replay inherits earlier checked transitions.",
 "evidence": [
  {
   "line": 27,
   "path": "analysis/index7_cubic_jet_closure/README.md",
   "quote": "158 graph evaluations and two mod-121 jets"
  },
  {
   "line": 41,
   "path": "analysis/index7_cubic_jet_closure/README.md",
   "quote": "This closes the literal seed"
  }
 ]
}
```

## PR #488: Transfer complete normalized inert profiles across subpolynomial cutoffs
https://github.com/Samsen879/a303656/pull/488 | head 3952a3bc2afe | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/banded_full_profile_moments/README.md`

```text
**完整归一化画像可以跨过相距幂次的两个移动截点。** 设 \(J\) 是固定模 \(216\) 切片中的实际整数数目。对 #438 的平方自由惯性模画像，若 \(U\to\infty\)、\(U\le V\) 且 \(\log V=o(\log J)\)，则
\[
\|\Phi_V-\Phi_U\|_{2,\mathrm{actual}}\longrightarrow0.
\]
两张画像分别纳入截至 \(U,V\) 的**全部**惯性行。例如可取 \(U=V^{1/3}\)，此时两截点之间的归一化乘子并不趋于 \(1\)，所以这个结论用到了归一化抵消。在平均核心权重为正的切片上，还得到以旧画像平方为权重的相对转移。

### 实际窗口上的分带比较

固定核心余类 \(b\bmod1728\)。沿用原画像，记
\[
\Phi_A(n)=\sum_\phi w_\phi(b)\,
\mathbb E_{u,v}\prod_{\substack{7\le p\le A\\ p\equiv3\bmod4}}
\left(1+\frac1p-I_{p,\phi}(n;u,v)\right).
\]
同一对指数为所有行生成标签。记 \(W_b=\sum_\phi w_\phi(b)\)，并用实际窗口中的核心纤维大小 \(J_b\) 作外层权重。核心相位、权重和行因子与 [#438 的固定版本](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/tilted_blocks.py) 相同。

比较 \(\mathbb E_\Omega(\Phi_A\Phi_B)\) 的实际值与 CRT 值，其中 \(A,B\le V\)。**CRT 值仍用实际的 \(J_b/J\) 混合**，只在每个核心纤维内将奇素数目标改为均匀 CRT。固定两份相位和指数后，抽出归一化常数 \(C_A C_B\)，其中 \(C_A=\prod_{p\le A,\ p\equiv3(4),\ p\ge7}(1+1/p)\)。余下因子写作 \(1-D_p(n)\)。这里 \(0\le D_p\le1\)，且每个 \(D_p\) 最多支撑在两个模 \(p\) 余类。

把素数分到
\[
\mathcal I_j=(V^{2^{-j-1}},V^{2^{-j}}],\qquad
k_j=2(s+j),
\]
在下端低于 \(7\) 时停止。令 \(T_j=\prod_{p\in\mathcal I_j}(1-D_p)\)，\(U_j\) 是截到偶数阶 \(k_j\) 的 Bonferroni 上式，\(Q_j\) 是其 \(k_j\) 阶基本对称和。软权重版 Bonferroni 可由独立抽薄直接得到，故 \(0\le T_j\le U_j\) 且 \(U_j-T_j\le Q_j\)。逐点有
\[
\prod_j U_j-\sum_j Q_j\prod_{i\ne j}U_i
\ \le\ \prod_j T_j\ \le\ \prod_j U_j.
\]

令 \(m_j=2\sum_{p\in\mathcal I_j}1/p\) 及
\[
\varepsilon=\sum_j e^{7m_j/5}\frac{m_j^{k_j}}{k_j!}.
\]
在 CRT 下，每带 \(\mathbb E T_j\ge e^{-7m_
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete normalized profile cutoff transfer",
 "headline": "All inert rows between growing subpolynomial cutoffs transfer in actual-slice L2, including cutoff pairs with a fixed power gap.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  438
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "This transfers the complete normalized profile, including nontrivial bands. The argument retains cross terms and applies on fixed mod-216 slices.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/banded_full_profile_moments/README.md",
   "quote": "**完整归一化画像可以跨过相距幂次的两个移动截点。** 设 \\(J\\) 是固定模 \\(216\\) 切片中的实际整数数目。对 #438 的平方自由惯性模画像，若 \\(U\\to\\infty\\)、\\(U\\le V\\) 且 \\(\\log V=o(\\log J)\\)，则"
  },
  {
   "line": 3,
   "path": "analysis/banded_full_profile_moments/README.md",
   "quote": "\\|\\Phi_V-\\Phi_U\\|_{2,\\mathrm{actual}}\\longrightarrow0."
  },
  {
   "line": 5,
   "path": "analysis/banded_full_profile_moments/README.md",
   "quote": "两张画像分别纳入截至 \\(U,V\\) 的**全部**惯性行。例如可取 \\(U=V^{1/3}\\)，此时两截点之间的归一化乘子并不趋于 \\(1\\)，所以这个结论用到了归一化抵消。在平均核心权重为正的切片上，还得到以旧画像平方为权重的相对转移。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "moving inert-profile cutoffs",
 "headline": "Full normalized squarefree inert profiles on an actual mod-216 slice agree asymptotically in mean square across two subpolynomial cutoffs.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  438
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The compared objects are profiles, with no conclusion about the actual discrepancy.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/banded_full_profile_moments/README.md",
   "quote": "\\|\\Phi_V-\\Phi_U\\|_{2,\\mathrm{actual}}\\longrightarrow0."
  },
  {
   "line": 5,
   "path": "analysis/banded_full_profile_moments/README.md",
   "quote": "两张画像分别纳入截至 \\(U,V\\) 的**全部**惯性行。例如可取 \\(U=V^{1/3}\\)，此时两截点之间的归一化乘子并不趋于 \\(1\\)，所以这个结论用到了归一化抵消。在平均核心权重为正的切片上，还得到以旧画像平方为权重的相对转移。"
  },
  {
   "line": 71,
   "path": "analysis/banded_full_profile_moments/README.md",
   "quote": "当 \\(\\log V=o(\\log J)\\) 时，取 \\(s=\\lfloor\\log J/(32\\log V)\\rfloor\\)。此时 \\(s\\to\\infty\\)、\\(M\\le J^{1/4}\\) 最终成立。各带 \\(m_j=O(1)\\)，故 \\(\\varepsilon\\to0\\)。上面的实际矩比较于是给出所述 \\(L^2\\) 转移。这个证明也适用于相同窗口的任意三组旧、新、交叉矩，未假设实窗上的均匀相关。"
  }
 ]
}
```

## PR #503: Sharpen the typical certificate bound using stopped digit exposure
https://github.com/Samsen879/a303656/pull/503 | head 13959bd7a9ac | created 2026-11-29 | disputed fields: route, status | SPINE DISAGREEMENT

Main document: `analysis/adaptive-shared-period-digits/README.md`

```text
**The bound improves at the same \(5/3\) exponent.** Let \(L=\log X\), \(\ell=\log L\), and let \(M_*(H)\) be the least deterministic local CRT certificate modulus for the actual shift \(H=3^c+5^d\). For absolute constants \(C>0\) and \(\alpha>0\), all but a vanishing fraction of the distinct shifts \(H\le X\) satisfy
\[
\boxed{\displaystyle M_*(H)>L^{5/3}\exp\!\bigl(-C\ell^{1-\alpha}\bigr).}
\]
This improves the previous loss \(\exp(-C\ell/\log\ell)\). It comes from exposing only the digits needed for each rejection and sharing small factors of the Euler periods. The proof reaches \(\xi=1-\ell^{-\alpha}\). The exact critical value \(\xi=1\) remains open here.

## Stopped exposure with a shared period

As before, an optimum modulus has form \(M=2^a m^2\), with \(m\) inert-supported. Expose all rows at primes \(\le Z\) in full. For a prime \(p>Z\), let \(2i_p\) be its currently exposed depth, initially zero. Take
\[
K=\prod_{3\le q\le y,\ q\ {\rm prime}}q,\qquad
G_p=\gcd(p-1,K),\qquad
V=\prod_{i_p>0}\frac{p^{i_p}}{\sqrt{G_p}}.
\]
The factor \(G_p\) is charged **once per prime**, including when a later step returns to that prime.

Here is the compression bound for a partial class that admits some actual shift. Put \(D_0=\operatorname{lcm}(2,K,\{p-1:p\text{ is a small odd row}\})\). The common period
\[
D=\operatorname{lcm}\bigl(D_0,\{\varphi(p^{2i_p}):i_p>0\}\bigr)
\]
satisfies \(D\le D_0V^2\). Indeed, adjoining each \(\varphi(p^{2i_p})\) to a multiple of \(D_0\) costs a factor
```

Claim-marker lines:
```text
analysis/adaptive-shared-period-digits/README.md:1: **The bound improves at the same \(5/3\) exponent.** Let \(L=\log X\), \(\ell=\log L\), and let \(M_*(H)\) be the least deterministic local CRT certificate modulus for the actual shift \(H=3^c+5^d\). For absolute constants \(C>0\) and \(\al
analysis/adaptive-shared-period-digits/README.md:5: This improves the previous loss \(\exp(-C\ell/\log\ell)\). It comes from exposing only the digits needed for each rejection and sharing small factors of the Euler periods. The proof reaches \(\xi=1-\ell^{-\alpha}\). The exact critical value
analysis/adaptive-shared-period-digits/README.md:51: Take \(Z=\lfloor\ell^{1/3}\rfloor\). The total weight of return actions, summed over all increments \(r\), is at most \(\sum_{i_p>0}1/p\). The contribution from \(Z<p\le\ell\) is at most \(\tfrac12\log3+o(1)\) by partial summation of the pr
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "stopped digit-exposure modulus bound",
 "headline": "Sharing Euler-period factors and stopping digit exposure strengthens the loss term in the best stated almost-all lower bound for the least CRT certificate modulus.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  498
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "leading modulus exponent",
   "value": "5/3"
  },
  {
   "name": "stopping parameter",
   "value": "ξ=1−ℓ^(−α)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The strongest lower bound in this batch for the same deterministic certificate model. The exact critical stopping parameter remains open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/adaptive-shared-period-digits/README.md",
   "quote": "\\boxed{\\displaystyle M_*(H)>L^{5/3}\\exp\\!\\bigl(-C\\ell^{1-\\alpha}\\bigr).}"
  },
  {
   "line": 5,
   "path": "analysis/adaptive-shared-period-digits/README.md",
   "quote": "This improves the previous loss \\(\\exp(-C\\ell/\\log\\ell)\\). It comes from exposing only the digits needed for each rejection and sharing small factors of the Euler periods."
  },
  {
   "line": 9,
   "path": "analysis/adaptive-shared-period-digits/README.md",
   "quote": "As before, an optimum modulus has form \\(M=2^a m^2\\), with \\(m\\) inert-supported. Expose all rows at primes \\(\\le Z\\) in full. For a prime \\(p>Z\\),"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "deterministic certificate modulus",
 "headline": "Stopped digit exposure improves the loss at exponent five-thirds in an almost-all lower bound for deterministic CRT certificate moduli of actual shifts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "modulus exponent",
   "value": "5/3"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The modulus result leaves the critical loss and first-witness height open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/adaptive-shared-period-digits/README.md",
   "quote": "\\boxed{\\displaystyle M_*(H)>L^{5/3}\\exp\\!\\bigl(-C\\ell^{1-\\alpha}\\bigr).}"
  },
  {
   "line": 5,
   "path": "analysis/adaptive-shared-period-digits/README.md",
   "quote": "This improves the previous loss \\(\\exp(-C\\ell/\\log\\ell)\\). It comes from exposing only the digits needed for each rejection and sharing small factors of the Euler periods."
  },
  {
   "line": 98,
   "path": "analysis/adaptive-shared-period-digits/README.md",
   "quote": "The result concerns certificate modulus. It gives no witness-height bound or prescribed-target exclusion."
  }
 ]
}
```

## PR #524: Exclude every nonzero integral target in the common-trace model
https://github.com/Samsen879/a303656/pull/524 | head 7007851290bd | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-global-common-trace-integrality-veto/README.md`

```text
**The only integral trace is \(Z=0\).** More strongly, every nonzero rational solution of
\[
A^2=1+125Z^2,\qquad B^2=1+250Z^2
\]
gives nonintegral \(Z\) and nonintegral \(t=500Z^4+180Z^2\). This closes the integer question for this common-trace model, with or without the frozen condition \(v_7(t)\ge4\). The proof uses neither a height bound nor a Mordell–Weil generator.

The frozen condition forces the double coset **after a rational 2-torsion translation**. It does not force the original point to be a double. For example, \([2]P+(0,0)\) has \(x=7200/2401\), which is not a rational square, and has the same \(t\) as \([2]P\), with \(v_7(t)=4\).

### 1. Normalize the two square-class branches

For \(Z\ne0\), put
\[
s=\frac{5Z}{A+1},\qquad v=B(1-5s^2),\qquad
x=\frac{v+1}{2s^2}+\frac{15}{2},\qquad y=\frac{x}{s}.
\]
Then \(v^2=25s^4+30s^2+1\), so \(s^2(x-5)(x-10)=x\). This gives a point on \(E:y^2=x(x-5)(x-10)\), with \(x\notin\{0,5,10\}\) and
\[
Z=\frac{2y}{5V(x)},\qquad V(x)=x^2-20x+50.
\]

For \(a=0,5,10\), translation by \(T_a=(a,0)\) sends
\[
(x,y)\longmapsto
\left(a+\frac{\beta}{x-a},-\frac{\beta y}{(x-a)^2}\right),
\qquad \beta=\prod_{b\ne a}(a-b).
\]
Direct substitution gives \(V(x(T_a+Q))(x-a)^2=V(a)V(x(Q))\). Thus translation changes \(Z\) by the signs \(-,-,+\), respectively, and preserves \(t\).

The square class of \(x\) is one of \(1,2,5,10\). Indeed \(x>0\), its negative valuations are even by the monic cubic equation, and its positive valuations outside 2 and 5 are
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "common-trace integrality",
 "headline": "Torsion translations and exact denominators show that only the zero trace gives an integral target in the simultaneous Pell model.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [
  522
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "only integral trace",
   "value": "0"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Closes the simultaneous common-trace model without a height bound or a Mordell–Weil generator.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/h91-global-common-trace-integrality-veto/README.md",
   "quote": "gives nonintegral \\(Z\\) and nonintegral \\(t=500Z^4+180Z^2\\). This closes the integer question for this common-trace model, with or without the frozen condition \\(v_7(t)\\ge4\\). The"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Normalizes all rational trace points by explicit torsion translations and proves both remaining square-class branches have an uncancelled denominator. Closes this simultaneous Pell"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "global common-trace model",
 "headline": "Torsion normalization and denominator obstructions in both square-class branches rule out every nonzero integral target of the simultaneous H91 common-trace model.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a no-go for a proposed H91 construction, including outside the frozen 7-adic condition.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-global-common-trace-integrality-veto/README.md",
   "quote": "The only integral trace"
  },
  {
   "line": 5,
   "path": "analysis/h91-global-common-trace-integrality-veto/README.md",
   "quote": "This closes the integer question for this common-trace model"
  }
 ]
}
```

## PR #547: Exhaust H91 uniform norm offsets on every fixed rational-lift cover
https://github.com/Samsen879/a303656/pull/547 | head 625de45795f0 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-all-degree-fixed-cover-obstruction/README.md`

```text
**The eight positive offsets are exhaustive for fixed algebraic-cover identities with infinitely many literal rational lifts.** This holds at every finite cover degree. In particular, no such cover adds one of the four offsets \(2,9,10,25\). The obstruction combines integrality on the Pell torus, odd-degree norm descent, and four small-prime witnesses.

Precisely, let \(X/\mathbb Q\) be a fixed smooth geometrically integral curve with a nonconstant map to the compactified Pell conic
\[
T:\ Y^2-5W^2=1.
\]
Suppose \(t(W/5)+e=A^2+B^2\) on \(X\), with \(A,B\in\mathbb Q(X)\), where \(t(z)=500z^4+180z^2\). If infinitely many points of the literal progression
\[
Y+W\sqrt5=\beta^{R+Mk},\qquad \beta=9+4\sqrt5,\quad k\ge0
\]
have rational lifts on \(X\), then for \(0\le e\le44\) the offset must be in \(\{0,4,5,16,17,18,26,29\}\). The constants \(R,M\) are pinned in the replay.

### Integral lifts force a translated power map

Pass to the smooth projective model of \(X\), and let \(X^\circ\) be the preimage of \(T\). The map \(X^\circ\to T\) is finite. Its affine coordinate ring has finitely many generators integral over \(\mathbb Q[Y,W]/(Y^2-5W^2-1)\). Clear the constant denominators in their monic equations by inverting a fixed finite set \(S\) of primes. At a rational lift of a literal integral Pell point, each generator then takes a rational value integral over \(\mathbb Z[S^{-1}]\), hence in \(\mathbb Z[S^{-1}]\). This denominator control applies even if the displayed norm coordina
```

Claim-marker lines:
```text
analysis/h91-all-degree-fixed-cover-obstruction/README.md:1: **The eight positive offsets are exhaustive for fixed algebraic-cover identities with infinitely many literal rational lifts.** This holds at every finite cover degree. In particular, no such cover adds one of the four offsets \(2,9,10,25\)
analysis/h91-all-degree-fixed-cover-obstruction/README.md:34: In every row \(t(U)+e\) has valuation one. Both \(U/\beta^R\) and \(\beta^M\) have order dividing \(h\) modulo \(p^2\), so \(U/u_*\) does too for **every** literal translate. Since \(h\) is odd, \(U/u_*\) is a \(2^j\)-th power for every \(j
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "fixed algebraic-cover norms",
 "headline": "Every fixed finite-degree algebraic cover with infinitely many literal rational lifts is barred from adding any of the four missing offsets to the eight-positive orbit.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded offsets",
   "value": "2,9,10,25"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The all-degree obstruction is limited to one fixed cover and the eight-positive orbit.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Siegel reduces infinite integral lifts to translated power maps, odd-degree norm descent removes the odd part, and four native inert witnesses reject all"
  },
  {
   "line": 1,
   "path": "analysis/h91-all-degree-fixed-cover-obstruction/README.md",
   "quote": "**The eight positive offsets are exhaustive for fixed algebraic-cover identities with infinitely many literal rational lifts.** This holds at every finite cover degree."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "fixed algebraic cover obstruction",
 "headline": "A fixed algebraic cover with infinitely many literal rational lifts can realize only the eight old uniform norm offsets at any finite cover degree.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "offset range",
   "value": "0\\le e\\le44"
  },
  {
   "name": "excluded target offsets",
   "value": "2,9,10,25"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Rules out adding offsets through the fixed rational-lift-cover method on the old progression. A different torus has different local tests.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-all-degree-fixed-cover-obstruction/README.md",
   "quote": "**The eight positive offsets are exhaustive for fixed algebraic-cover identities with infinitely many literal rational lifts.** This holds at every finite cover degree. In particular,"
  },
  {
   "line": 11,
   "path": "analysis/h91-all-degree-fixed-cover-obstruction/README.md",
   "quote": "have rational lifts on \\(X\\), then for \\(0\\le e\\le44\\) the offset must be in \\(\\{0,4,5,16,17,18,26,29\\}\\). The constants \\(R,M\\) are pinned in the replay."
  }
 ]
}
```

## PR #553: Identify the exact pi-over-two gap in native Boolean pair sieving
https://github.com/Samsen879/a303656/pull/553 | head d0fe6d7d5825 | created 2026-11-29 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/native-boolean-pair-sieve-pi-gap/README.md`

```text
切片 \(4\bmod216\) 的同模 16 支撑族，实际布尔原始对和满足
\[
\boxed{\qquad
\frac{\mathcal H}{16}
\ \le\ \liminf_X B_X^+
\ \le\ \limsup_X B_X^+
\ \le\ \frac{\pi\mathcal H}{32}.
\qquad} \tag{1}
\]
\(\mathcal H\) 是下文定义的同一个**共享指数相位**常数。左端是全部固定惯性坐标所捕获的投影能量。右端来自在实际活跃进程内施行的 Selberg 上界筛。若要在补完这些局部投影后证明中心化抵消，需要把右端降到左端。目前这一步留下的乘法缺口为 \(\pi/2\)。

## 实际进程与相位常数

令 \(L=\log X\)、\(M_X=L^2/(\log3\log5)\)。\(B_X^+\) 是
\[
\frac{L}{M_X^2}\sum_{(s,t)}
 \mathbb E_{\substack{X<n\le2X\\ n\equiv4\bmod216}}
 \mathsf b(n-s)\mathsf b(n-t),
\]
其中和取有序标签对。两个标签均不超过 \(2X\)，四个指数均为奇数，两个 \(3\) 幂指数至少为 3，两个坐标分别不同、标签数值不同，且 \(s\equiv t\bmod16\)。

给定一对，令 \(t_+=\max(s,t)\)、\(h=|s-t|/4>0\)。实际活跃目标满足 \(n\equiv t_++4\bmod16\)，在切片内恰为一个模 432 进程。除以 4 后，两项是 \(\mathsf b(u),\mathsf b(u+h)\)，其中
\[
\frac{X-t_+}{4}<u\le\frac{2X-t_+}{4},
\]
且 \(u\) 在一个模 108 余类内。\(u,u+h\) 都是模 3 单位和模 4 的 \(1\) 类。活跃进程有 \(X/432+O(1)\) 个样本，切片共有 \(X/216+O(1)\) 个样本。

设 \(\mathcal I=\{p\ge7:p\equiv3\bmod4\}\)，并令
\[
\Gamma(h)=\prod_{p\in\mathcal I}\sum_{j=0}^{v_p(h)}p^{-j},
\qquad
\mathcal H=\sum_{\substack{e\ge1\\p\mid e\Rightarrow p\in\mathcal I}}
                  \frac{\rho(e)}e.
\]
\(\rho(e)\) 是两条独立标签 \(3\cdot9^u+5\cdot25^v\bmod e\) 数值相等的概率。每条标签的 \(u,v\) 各在其**整个模 \(e\) 周期**上取值，各素数行共用相应指数。

对固定的 \(e\)，\(\operatorname{ord}_e(9)\) 和 \(\operatorname{ord}_e(25)\) 都为奇数，所以记录模 16 支撑的 \(u+v\bmod2\) 与完整模 \(e\) 相位精确分离。四个奇指数和相同支撑合计占有序对的 \(1/32\)。端点与共有指数的删减为 \(O(L^3)\)，相同数值的删减为 \(O(L^2)\)，因而
\[
\frac1{M_X^2}\#\{(s,t):e\mid h\}\longrightarrow \frac{\rho(e)}{32}. \tag{2}
\]

### 权重尾的统一控
```

**pass1**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "native Boolean pair sieve constant",
 "headline": "The complete fixed-local projection lower bound and a genuine Selberg upper bound involve one shared-phase constant and differ by precisely a factor of pi over two.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "upper bound factor over projection lower bound",
   "value": "\\pi/2"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The same shared-phase constant supports both ends. Later native Boolean estimates use this quantitative baseline.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "the same convergent shared-phase constant."
  },
  {
   "line": 10,
   "path": "analysis/native-boolean-pair-sieve-pi-gap/README.md",
   "quote": "乘法缺口为 \\(\\pi/2\\)。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "BOOLEAN_SIEVE",
 "route_proposal": null,
 "subroute": "actual Boolean pair bounds",
 "headline": "On the native 4 mod 216 slice, the true Boolean pair sum is bounded by the shared-phase projection and Selberg constants with a pi-over-two gap.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "upper-to-lower factor",
   "value": "\\pi/2"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The upper and lower bounds are proved. Centered cancellation would require closing the quantitative gap.",
 "evidence": [
  {
   "line": 4,
   "path": "analysis/native-boolean-pair-sieve-pi-gap/README.md",
   "quote": "\\frac{\\mathcal H}{16}"
  },
  {
   "line": 7,
   "path": "analysis/native-boolean-pair-sieve-pi-gap/README.md",
   "quote": "\\ \\le\\ \\frac{\\pi\\mathcal H}{32}."
  },
  {
   "line": 10,
   "path": "analysis/native-boolean-pair-sieve-pi-gap/README.md",
   "quote": "目前这一步留下的乘法缺口为"
  }
 ]
}
```

