# Wave 4 · Target registry

This file is generated from `targets.json` by `tools/render_targets.py`. Edit the
JSON, then re-render. A session result counts only if it advances one of
these IDs; anything else is recorded as DRIFT. Statements change only through
an owner-approved gate decision (`05_GATES_AND_KILL.md`).

Tiers: **S** decisive · **A** major theorem or method · **B** supporting ·
**C** exploratory. Lanes: A distortion · B descent · C structure and
construction · L literature · E pointwise scouting · X Codex computation ·
OWNER the project owner.

Registry version 2026-12-07.

| ID | Tier | Lane | Priority | Status | Title |
|---|---|---|---|---|---|
| `N-FULL` | S | A | 1 | OPEN | Prove (N) for every parity class |
| `N-COND` | A | A | 2 | OPEN | (N) under a standard hypothesis |
| `Y-STRONG` | S | C | 2 | OPEN | Explicit pretend-model zero |
| `Y-WEAK` | A | C | 3 | OPEN | Explicit native covering of one class |
| `D-CRIT` | A | A | 1 | OPEN | 2D distortion criterion |
| `D-INC` | A | A | 1 | OPEN | Trace and equidistribution lemma |
| `D-CORR` | A | A | 1 | OPEN | Correlation of traces under distortion (obstacle O1) |
| `D-ARITH` | A | A | 2 | OPEN | Arithmetic input on round masses (obstacle O2) |
| `D-TAIL` | A | A | 1 | OPEN | Tail theorem (Hough-Nielsen analogue) |
| `D-HEAD` | A | A | 2 | OPEN | Certified head |
| `R-FAMILY` | A | A | 3 | OPEN | (N) for a natural infinite family |
| `DESCENT` | B | B | 3 | OPEN | Close or kill the integrality descent |
| `LIT` | B | L | 1 | OPEN | Literature positioning |
| `EQBASE` | B | C | 2 | OPEN | Equal-base contrast |
| `SIM` | B | X | 1 | OPEN | Distortion feasibility simulations |
| `INC-CENSUS` | B | X | 1 | OPEN | Trace census |
| `UNK3` | B | X | 4 | OPEN | Decide the three UNKNOWN finite instances |
| `HEAD-DATA` | B | X | 2 | OPEN | Head catalogues and round-mass data |
| `PTW-SCOUT` | C | E | 5 | OPEN | Every-n scouting |
| `HUMAN-REVIEW` | B | OWNER | 1 | OPEN | Human review of A2, V and C21 |

## `N-FULL` · Prove (N) for every parity class

- **Tier / lane / priority / status:** S / A / 1 / OPEN
- **Statement:** For every c in {0,1}^2, every finite set T of inert primes and every choice of targets z_p in F_p, the fibres F_p^c(z_p), p in T, do not cover Z/N3 x Z/N5 (dossier 2.2).
- **Why it matters:** With A2 and V this gives density(E) = 0 unconditionally.
- **Acceptance:** Complete proof; two independent referee ACCEPT verdicts, at least one from a different model family; all finite computations replayed by Codex with certificates; owner informed before any status change.
- **Does not count:** proofs for restricted families (use R-FAMILY, D-TAIL); conditional proofs (use N-COND); measure or union-bound budgets.
- **Depends on:** `D-CRIT`, `D-INC`, `D-CORR`, `D-ARITH`, `D-HEAD`

## `N-COND` · (N) under a standard hypothesis

- **Tier / lane / priority / status:** A / A / 2 / OPEN
- **Statement:** Prove (N) assuming an explicitly stated standard hypothesis (for example GRH for the relevant Kummer fields, or a precisely stated distribution statement for primes with small or smooth orders of 9 and 25).
- **Why it matters:** Replaces the current hypothesis (at most 146 joint-nonregular primes) by a standard one.
- **Acceptance:** Proof; two referee ACCEPT verdicts; the hypothesis is stated verbatim and is standard or visibly simpler than the Wieferich-count hypothesis.
- **Does not count:** hypotheses that assume (N), LP or a covering-free statement in disguise.
- **Depends on:** `D-CRIT`, `D-INC`, `D-CORR`

## `Y-STRONG` · Explicit pretend-model zero

- **Tier / lane / priority / status:** S / C / 2 / OPEN
- **Statement:** An explicit native covering (c, T, z) with a machine-checkable certificate, together with a verified converse step (dossier 2.4) that turns it into a pretend-model zero.
- **Why it matters:** Shows local methods cannot prove LP without information on joint-nonregular primes; ends the almost-all route at the conditional theorem.
- **Acceptance:** Codex-verified certificate on the full torus; referee ACCEPT of the converse step; owner informed.
- **Does not count:** coverings in non-native models (other bases, all primes, toy periods); fractional coverings.

## `Y-WEAK` · Explicit native covering of one class

- **Tier / lane / priority / status:** A / C / 3 / OPEN
- **Statement:** An explicit native covering of one parity class by inert fibres, with certificate, without the converse step.
- **Why it matters:** Refutes (N) as stated and would redirect the whole program.
- **Acceptance:** Codex-verified certificate; owner informed.
- **Does not count:** one-parameter (line) coverings; coverings using p = 3 or non-inert primes.

## `D-CRIT` · 2D distortion criterion

- **Tier / lane / priority / status:** A / A / 1 / OPEN
- **Statement:** A complete theorem: for fibre families on G = prod_l (Z/l^a_l x Z/l^b_l) revealed by a fixed coordinate order, if sum_k Phi_k < 1 then the union does not cover, where Phi_k are explicit, computable upper bounds valid for all targets, built from (i) uniform pair correlations of traces, (ii) density inflation on supports, (iii) diagonal sup-norms.
- **Why it matters:** The framework in which N-FULL, D-TAIL and N-COND are assembled; circumvents Proposition H because the measures depend on the revealed targets.
- **Acceptance:** Full proof; one referee ACCEPT (two if used for an S claim); a worked numerical instance by Codex (X02).
- **Does not count:** restating BBMST Lemma 3.2 without the 2D second-moment bound; criteria that require fixed-measure union bounds.

## `D-INC` · Trace and equidistribution lemma

- **Tier / lane / priority / status:** A / A / 1 / OPEN
- **Statement:** Bounds for the trace N_p(x) of an inert fibre on an l-primary slice for every exponent type (e, f) = (v_l(h3), v_l(h5)), every target including z = 0, same and different cosets; plus equidistribution of F_p over classes of lower coordinates in the form D-CRIT needs. Pitfalls P-z0 and P-proj (dossier 3) must be handled.
- **Why it matters:** Supplies the diagonal and local inputs of D-CRIT.
- **Acceptance:** Proof; one referee ACCEPT; zero violations in the Codex census X01.
- **Does not count:** single M x M block bounds already known (L4, SC, Wronskian) without the transfer the criterion needs.

## `D-CORR` · Correlation of traces under distortion (obstacle O1)

- **Tier / lane / priority / status:** A / A / 1 / OPEN
- **Statement:** For distinct primes p, p' in the same round, a bound E_{P_{k-1}}[tau_p tau_p'] <= (1 + eta) w_p w_p' + err with explicit eta depending only on the shared support, valid for all targets and all earlier targets; or an explicit configuration showing that no such bound holds, with a modified method.
- **Why it matters:** Makes E[alpha_k^2] close to the squared round mass, which is what the planning numbers assume.
- **Acceptance:** Proof or counterexample; one referee ACCEPT; numerical check against X02.
- **Does not count:** bounds valid only for the uniform measure without the distortion step.
- **Depends on:** `D-INC`

## `D-ARITH` · Arithmetic input on round masses (obstacle O2)

- **Tier / lane / priority / status:** A / A / 2 / OPEN
- **Statement:** An effective bound on the round masses M(k) = sum over p in round k of w_p^c (for the coordinate order chosen in D-CRIT), strong enough that sum_{k > k0} M(k)^2 is explicitly small; unconditional, or under GRH with the dependence stated.
- **Why it matters:** Controls the infinitely many primes whose periods are simultaneously smooth.
- **Acceptance:** Proof with explicit constants and ranges; one referee ACCEPT; agreement with HEAD-DATA numerics.
- **Does not count:** ineffective bounds presented as sufficient for combination with a computed head; heuristic Dickman-function estimates.

## `D-TAIL` · Tail theorem (Hough-Nielsen analogue)

- **Tier / lane / priority / status:** A / A / 1 / OPEN
- **Statement:** There is an explicit L0 such that no covering of any class exists with T contained in {p inert : every prime factor of h3(p)h5(p) exceeds L0} (or the prime-power analogue).
- **Why it matters:** First genuinely new non-covering theorem in the native problem that measure methods cannot give; shows coverings must use primes with a small prime in their periods.
- **Acceptance:** Proof; two referee ACCEPT verdicts; explicit L0.
- **Does not count:** statements restricted to |T| bounded; statements restricted to a finite catalogue.
- **Depends on:** `D-CRIT`, `D-INC`, `D-CORR`, `D-ARITH`

## `D-HEAD` · Certified head

- **Tier / lane / priority / status:** A / A / 2 / OPEN
- **Statement:** A certified procedure, valid for all targets, that processes the head rounds (small primes l in supp(p)) and outputs exactly the input the tail stage needs (positive mass and density bounds of the distorted measure on the relevant coordinates).
- **Why it matters:** Head rounds carry mass > 1 and are borderline for crude constants; combined with D-TAIL this gives N-FULL.
- **Acceptance:** Proof of the procedure; Codex certificates; one referee ACCEPT.
- **Does not count:** head computations for one target choice; Theorem A style non-covering of the head without the quantitative output.
- **Depends on:** `D-CRIT`, `HEAD-DATA`

## `R-FAMILY` · (N) for a natural infinite family

- **Tier / lane / priority / status:** A / A / 3 / OPEN
- **Statement:** (N) for all T in a natural infinite family not implied by D-TAIL, for example: all periods squarefree; all periods coprime to 3; every p with h3(p) = (p-1)/2 or h5(p) = (p-1)/2.
- **Why it matters:** Partial non-covering theorems with different structure (analogues of BBMST squarefree, Hough-Nielsen).
- **Acceptance:** Proof; one referee ACCEPT.
- **Does not count:** families with bounded |T| or bounded H_p.

## `DESCENT` · Close or kill the integrality descent

- **Tier / lane / priority / status:** B / B / 3 / OPEN
- **Statement:** Either prove S_L minus K nonempty for t = M with an arbitrary lower family (N2a gap) and give a route for t > M, or prove a negative structural theorem showing the Theorem F descent cannot close for t > M.
- **Why it matters:** The existing integrality route; decides whether it deserves slots.
- **Acceptance:** Proof or negative theorem; one referee ACCEPT.
- **Does not count:** new finite panels without a general statement.

## `LIT` · Literature positioning

- **Tier / lane / priority / status:** B / L / 1 / OPEN
- **Statement:** A memo answering Q1-Q8 of lane L with exact citations, and a verdict: is (N), or an obviously equivalent statement, a recognized open problem, or implied by or contradicting a known theorem?
- **Why it matters:** Decides early whether the program is attacking a recognized hard problem and which tools exist.
- **Acceptance:** Memo with verified citations; spot-checked by a referee session.
- **Does not count:** unverified citations; surveys without verdicts.

## `EQBASE` · Equal-base contrast

- **Tier / lane / priority / status:** B / C / 2 / OPEN
- **Statement:** Explain the mechanisms behind exceptional families for equal bases (Crocker 1971/2008, Platt-Trudgian, A303637) and prove that the analogous mechanisms cannot produce a covering for (9, 25) within a precisely defined class of constructions (zero-target lines, alignment when 9 lies in <25> mod p, Fermat-type divisibility, product and tower constructions).
- **Why it matters:** Rules out the natural Y constructions and isolates what a proof of (N) must exploit.
- **Acceptance:** Theorem with a precise class definition; one referee ACCEPT.
- **Does not count:** informal discussion.

## `SIM` · Distortion feasibility simulations

- **Tier / lane / priority / status:** B / X / 1 / OPEN
- **Statement:** Codex X02: exact distorted measures on finite families, adversarial targets, measured inflation of E[alpha_k^2] over the independence prediction, for several coordinate orders and delta schedules.
- **Why it matters:** Gate G1 evidence for or against the main bet.
- **Acceptance:** Reproducible scripts, tables, and a one-page summary.
- **Depends on:** `codex:X00`

## `INC-CENSUS` · Trace census

- **Tier / lane / priority / status:** B / X / 1 / OPEN
- **Statement:** Codex X01: maxima and distributions of slice traces N_p(x) by exponent type, target and coset type; violations of every proved bound must be zero.
- **Why it matters:** Tests D-INC and finds counterexamples to false lemmas fast.
- **Acceptance:** Reproducible scripts and tables.
- **Depends on:** `codex:X00`

## `UNK3` · Decide the three UNKNOWN finite instances

- **Tier / lane / priority / status:** B / X / 4 / OPEN
- **Statement:** Codex X04: base-2 N = 630 and N = 6930, and the alpha-line N = 3465; each with a cover certificate or a checkable UNSAT proof.
- **Why it matters:** Closes open finite controls used for calibration.
- **Acceptance:** Certificates verified by an independent checker.

## `HEAD-DATA` · Head catalogues and round-mass data

- **Tier / lane / priority / status:** B / X / 2 / OPEN
- **Statement:** Codex X05: complete lists of primes in the head rounds (for example all inert p with h3, h5 dividing 45045), exact weights, round masses under several coordinate orders, and the list of primes with both orders below Y.
- **Why it matters:** Input for D-HEAD and D-ARITH.
- **Acceptance:** Reproducible data with independent verification of the catalogues.
- **Depends on:** `codex:X00`

## `PTW-SCOUT` · Every-n scouting

- **Tier / lane / priority / status:** C / E / 5 / OPEN
- **Statement:** A memo identifying any genuinely new pointwise mechanism or a conditional every-n theorem under a standard hypothesis; 'nothing new' is an acceptable answer.
- **Why it matters:** Keeps a small watch on the conjecture itself.
- **Acceptance:** Memo with verified citations.
- **Does not count:** averaging arguments of the closed types.

## `HUMAN-REVIEW` · Human review of A2, V and C21

- **Tier / lane / priority / status:** B / OWNER / 1 / OPEN
- **Statement:** An outside human number theorist checks A2 (priority 1), C21/R(146) (priority 2) and V, using the wave 3 W manuscript.
- **Why it matters:** Every almost-all conclusion of wave 4 rests on A2 and V.
- **Acceptance:** Written feedback from the reviewer.
- **Does not count:** further AI-only referee rounds.
