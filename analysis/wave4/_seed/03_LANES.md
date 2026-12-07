# Wave 4 · Lane specifications

Each lane has fixed targets, a menu of sub-tasks, deliverables and a kill
rule. Every session prompt names exactly one sub-task. The prompt templates are
in `prompts/`, and the living state of each lane is in `frontier/<lane>.md`.

Slot budget: the share of web Pro sessions over the whole wave, adjusted at
gates.

| Lane | Targets | Budget | Template |
|---|---|---|---|
| A · 2D distortion | D-CRIT, D-INC, D-CORR, D-ARITH, D-TAIL, D-HEAD, N-COND, R-FAMILY, N-FULL | ~50% | `LANE_A_distortion.txt` |
| B · Integrality descent | DESCENT | ~10% | `LANE_B_descent.txt` |
| C · Structure and construction | EQBASE, Y-WEAK, Y-STRONG | ~15% | `LANE_C_structure_construct.txt` |
| L · Literature | LIT | ~10%, front-loaded | `LANE_L_literature.txt` |
| E · Pointwise scouting | PTW-SCOUT | ≤ 5% | `LANE_E_pointwise_scout.txt` |
| R · Referee, red team | all claims | 20–25% | `REFEREE.txt`, `REDTEAM.txt` |
| S · Synthesis | gate decisions | at G1–G4 | `SYNTHESIS_GATE.txt` |
| X · Codex | SIM, INC-CENSUS, UNK3, HEAD-DATA, tooling | 6 concurrent | `codex/*.md` |

---

## Lane A · 2D distortion method

**Purpose.** Build an adaptive-measure (distortion) proof that fibre families
cannot cover. This is the only known family of methods that defeats "measure
sums diverge" situations while using integrality, and Proposition H does not
apply to it.

**Dictionary (starting point; a session may change it but must justify the
change).**

1. `G = Z/N3 × Z/N5 = ∏_ℓ G_ℓ` with `G_ℓ = Z/ℓ^{a_ℓ} × Z/ℓ^{b_ℓ}`; all `ℓ` are odd.
2. `F_p` depends only on the coordinates `ℓ ∈ supp(p)`. Inside `G_ℓ` it
   depends only on the first `e = v_ℓ(h3(p))` digits of the `a`-coordinate and
   the first `f = v_ℓ(h5(p))` digits of the `b`-coordinate.
3. Reveal coordinates in a fixed order (by prime `ℓ`, by prime power `ℓ^j`, or
   another documented order). A fibre belongs to the round of its last revealed
   coordinate.
4. Above `x ∈ G_{<k}`, the trace of `F_p` on the revealed coordinate is
   `{(X, Y) ∈ A_x μ_{ℓ^e} × B_x μ_{ℓ^f} : X + Y = z_p}`, lifted. Its relative
   size is `τ_p(x) = N_p(x)/ℓ^{e+f}`. The local bounds L4, SC, Wronskian,
   Garcia–Voloch and Heath-Brown–Konyagin apply to `N_p(x)`.
5. BBMST Lemma 3.2 holds verbatim for any product space. If
   `Σ_k E_{P_{k−1}}[α_k²]/(4δ_k(1 − δ_k)) < 1`, there is no cover. Here
   `α_k(x)` is the covered fraction of the fibre above `x` in round `k`.
6. The difficulty is bounding `E_{P_{k−1}}[α_k²]` for the actual distorted
   measures, uniformly in all targets.

**Obstacles.**

- **O1 (correlation).** Traces of distinct primes in the same round may
  correlate under `P_{k−1}` when their supports overlap.
- **O2 (arithmetic).** Round masses involve primes whose two orders are
  simultaneously smooth. Rigorous counts need input of Pomerance–Shparlinski
  or gcd type, and that input must be effective.
- **O3 (head).** The rounds with small `ℓ` carry mass > 1. They must be
  certified for all targets, while still delivering the density bounds the
  tail needs.

**Sub-tasks.** Each round picks one or two of these.

| ID | Sub-task | Target | Typical round |
|---|---|---|---|
| A1 | Formulate and prove the generic 2D criterion with explicit `Φ_k`. Fix the coordinate order and the `δ_k` schedule, list every input, and run a back-of-envelope evaluation with the dossier §4 numbers. | D-CRIT | R1 |
| A2 | Trace lemma for all exponent types `(e, f)`, `z = 0` lines, same and different cosets; equidistribution of `F_p` over classes of lower coordinates; transfer rules that avoid pitfall P-proj. | D-INC | R1–R2 |
| A3 | Prove `E_{P_{k−1}}[τ_p τ_{p'}] ≤ (1 + η) w_p w_{p'} + err` for distinct primes in one round, or construct a configuration that breaks it and repair the method (different order, exact conditioning on shared small primes, weighted distortion). | D-CORR | R2–R4 |
| A4 | Determine the minimal arithmetic input and prove effective bounds on round masses. Tools: primitive divisors, Brun–Titchmarsh, Pomerance–Shparlinski, character sums. GRH versions are allowed if labelled. | D-ARITH | R2–R8 |
| A5 | Assemble the tail theorem for primes whose periods have only large prime factors. | D-TAIL | R6–R14 |
| A6 | Design and prove a certified head procedure valid for all targets; specify the Codex computations exactly. | D-HEAD | R10–R20 |
| A7 | Assemble the full or conditional result. | N-FULL, N-COND | R14+ |
| A8 | Natural restricted families (squarefree periods, periods coprime to 3, primitive-root primes). | R-FAMILY | any |

**Interaction with Codex.**

- X01 checks every claimed trace bound.
- X02 measures the inflation of `E[α_k²]` over `M(k)²`, which is the evidence
  for O1.
- X05 supplies head catalogues and round masses for O2 and O3.
- A lane-A session that proposes a computation must state it precisely enough
  for a Codex card.

**Success signals.** D-CRIT and D-INC accepted by R6. X02 inflation stays
bounded in the tail. D-TAIL accepted by R14–R18.

**Kill rule.** At G1 lane A drops to one slot if either holds:

- X02 shows unbounded inflation that no documented repair fixes;
- D-CRIT cannot be stated with explicit `Φ_k` after three sessions.

At G2 or G3 it drops to zero slots if no Tier-A sub-target is accepted.

---

## Lane B · Integrality descent

**Purpose.** Decide whether the Theorem F / N2a descent can work. Extract
reusable lemmas for lane A, for example the CRT escape and the classification
at `t = M`.

**Inputs.** Theorem F, L3 (both versions), §5.3 count, SC, the N2a card and
report, and the pitfalls P-z0 and P-proj.

| ID | Sub-task | Target |
|---|---|---|
| B0 | Referee the N2a candidate and extract lemmas usable in lane A. This is the first round's optional fifth slot. | DESCENT |
| B1 | Prove `S_L ∖ K ≠ ∅` for `t = M` with an arbitrary lower family (all V/H, `m ∣ A₀`, all `d_p = 1`). | DESCENT |
| B2 | A route for `t > M`, or a negative structural theorem: an explicit family with `t > M` where every local count is satisfied but no descent step applies. | DESCENT |

**Kill rule.** After B0 and at most two further sessions without an accepted
general statement, the lane goes on HOLD. Lemmas already extracted move to
lane A.

---

## Lane C · Structure and construction (Y side)

**Purpose.** Hedge against (N) being false. Explain the equal-base mechanisms
and rule them out for (9, 25), and design and verify structured covering
searches.

| ID | Sub-task | Target |
|---|---|---|
| C1 | Equal-base mechanisms (Crocker 1971 Fermat divisibility; Crocker 2008 / Platt–Trudgian scaling by 4; A303637), stated precisely; a theorem excluding the analogous constructions for (9, 25) within a defined class. The class must include zero-target lines, alignment when `9 ∈ ⟨25⟩ mod p` (the fibre then looks equal-base), Fermat-type divisibility, and product and tower constructions. | EQBASE |
| C2 | Design structured search families for Codex X03 (smooth odd periods with rich prime supply, line-based layouts, alignment families), each with a reason why a cover would most likely appear there and the exact solver encoding. | Y-WEAK |
| C3 | If any cover is found: verify the converse (sibling criterion, dossier §2.4) and the genuine-lift requirements. | Y-STRONG |

**Kill rule.** C1 gets at most three sessions. C2 runs only while X03 has
families in which the fibre-bound sum is ≥ 1. If X03 finds no family with
fibre-bound sum ≥ 1 that is not excluded by Theorem A, the lane goes on HOLD
at G2.

---

## Lane L · Literature (browsing allowed)

**Purpose.** Position (N) and inventory the exact tools. The memo must answer:

- **Q1.** Is positive density of odd `n` not of the form `p + 2^a + 2^b` open
  as of 2026? Is any covering construction, or any non-existence result, known
  for its two-parameter covering problem?
- **Q2.** Status of Platt–Trudgian's Question 2 (density of integers that are
  not `x² + y² + 2^a + 2^b`), and of `x² + y² + 2^k`.
- **Q3.** Literature on covering congruences in two exponential parameters
  with different bases (`a^m + b^n`), including Sierpiński-type and
  Romanoff-type results for `a^m + b^n`.
- **Q4.** The distortion method beyond cosets: coverings by curves, polynomial
  images or other structured non-coset sets; the exact scope of arXiv:2611.03290
  and of Cremona–Koymans.
- **Q5.** Exact statements and ranges of the bounds for `x + y = z` with
  `x ∈ uG`, `y ∈ u'G'`, including **different** subgroups `G ≠ G'`:
  Garcia–Voloch, Heath-Brown–Konyagin, Shkredov–Vyugin, Corvaja–Zannier,
  Betsumiya–Hirasaka–Komatsu–Munemasa, Mattarei.
- **Q6.** Effective bounds or averages for `gcd(a^m − 1, b^n − 1)`, and for
  the number or reciprocal mass of primes with both `ord_p a` and `ord_p b`
  small or smooth. Include the exact range of Pomerance–Shparlinski Theorem 3,
  and Kurlberg–Pomerance, Erdős–Murty and Matthews.
- **Q7.** Results on sums of two squares plus sparse exponential sets
  (`2^k`, `3^a + 5^b`, …): almost-all or every-n theorems; Sun's papers on
  A303656 and relatives.
- **Q8.** Progress in 2024–2026 on the odd covering problem, on minimum
  modulus for restricted families, and on coverings with bounded index
  multiplicity.

**Verdict required.** Is (N), or an obviously equivalent statement, a
recognized open problem? Is it implied or contradicted by a known theorem?

**Deliverable.** `LIT` memo with every citation checked at the source (page or
section number), an "unverified" list, and the verdict.

**Kill rule.** At most two sessions in Phase 1, plus targeted follow-up
questions later (at most one session every six rounds).

---

## Lane E · Pointwise scouting

**Purpose.** Keep a small watch on every-n. One session every 4–6 rounds.

**Questions.**

- Is there any theorem of the form "every large `n` lies in `A + B`", where
  `A` has `(log n)^{O(1)}` elements and `B` is a density-zero multiplicative
  set such as sums of two squares?
- Is there any conditional every-n theorem for A303656-type problems under a
  standard hypothesis?
- Is there any algebraic identity that produces representations for structured
  infinite families of `n`?

"Nothing new" is an acceptable answer. The closed averaging routes must not be
re-entered.

**Kill rule.** Two consecutive "nothing new" memos → HOLD until G4.

---

## Lane R · Referee and red team

- Every card claiming PROVED, CONDITIONAL or NEGATIVE STRUCTURAL on a Tier-S or
  Tier-A target gets **two** independent referees. At least one should be from
  a different model family; the owner routes it to a Claude session.
- Tier-B claims get **one** referee.
- FINITE claims get a Codex replay instead of a referee unless the
  computation encodes a non-trivial reduction.
- **Red team** sessions do not referee line by line. They attack one lemma or
  one inequality with small cases and computations, and look for the
  configuration that breaks it.
- Referee verdicts: ACCEPT, ACCEPT WITH CORRECTIONS (with corrected
  statement), UNJUSTIFIED, REJECT. A claim becomes ACCEPTED only when the
  required number of referees accept, after corrections are verified.
  Disagreement → a third referee. A claim rejected twice is archived, and its
  approach may not be resubmitted without a new idea stated in the prompt.

---

## Lane S · Synthesis (gates only)

**Inputs.** All cards and referee cards since the last gate, Codex summaries,
`targets.json`, the frontier notes, and `05_GATES_AND_KILL.md`.

**Output.** A decision card covering:

- target status changes;
- lane slot allocation for the next phase;
- killed or held lanes;
- owner escalations.

The synthesis session applies the written rules; it does not invent new
criteria. If it thinks a rule is wrong, it says so in a separate section for
the owner.
