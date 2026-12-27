# Wave 4 · Round 0, Round 1 and the default plan to G1

## Round 0 · setup (no Pro sessions)

1. Wait until the overnight archive merge has finished and `main` is stable.
2. Create `wave4/integration` from `main`.
3. Commit this package to `analysis/wave4/_seed/` unchanged, and verify
   `SHA256SUMS`.
4. Copy to the live locations:
   - `targets.json` and `02_TARGETS.md` → `analysis/wave4/`
   - `frontier/*.md` → `analysis/wave4/frontier/`, renamed `A.md`, `B.md`,
     `C.md`, `L.md`, `E.md`
   - `tools/*` → `analysis/wave4/tools/`
   - `schema/*` → `analysis/wave4/schema/`
5. Create empty `ROUND_LOG.md` and `DIGEST.md`.
6. Start Codex X00 part 1 (core module and tests) and X06 (integration
   tooling).
7. Run G0 (`05_GATES_AND_KILL.md`).

## Round 1 · assignments

| Slot | Lane / sub-task | Target | Browsing | Attach |
|---|---|---|---|---|
| S1 | A / A1 | D-CRIT | Only the papers listed in the lane A template | dossier, `frontier/A.md` |
| S2 | A / A2 | D-INC | Same | dossier, `frontier/A.md`, W3 L1 report, REF-N1a card |
| S3 | L / Q1–Q8 | LIT | On | dossier, `frontier/L.md` |
| S4 | C / C1 | EQBASE | Only the papers listed in the lane C template | dossier, `frontier/C.md` |
| S5 (queued) | B / B0 (N2a referee and extraction) | DESCENT | Off | dossier, `frontier/B.md`, N2a `card.zh.md`, `report.zh.md`, `n2a_replay.py` |

### `{{TASK}}` texts for Round 1

Paste each verbatim into the `== TASK ==` block.

**S1 · A1 · D-CRIT**

> Produce a precise 2D distortion criterion for inert fibre families.
>
> (1) Fix notation following the lane dictionary. Choose a coordinate order,
> by prime or by prime power, and justify it. Allow round-dependent `δ_k`.
>
> (2) State and prove the analogue of BBMST Lemma 3.2 in this setting:
> - the distortion preserves the measure of `Q_{k−1}`-measurable sets;
> - `P_k(B_k) ≤ E_{k−1}[α_k²]/(4δ_k(1 − δ_k))`;
> - non-covering follows when the sum is < 1.
>
> Show exactly where the dependence on targets enters, and why
> Proposition H does not apply.
>
> (3) Prove a density-inflation lemma, the analogue of BBMST Lemma 4.2: the
> marginal of `P_{k−1}` on any finite set of revealed coordinates is at most
> `∏(1 − δ_j)⁻¹` times uniform. Use it to bound
> `E_{P_{k−1}}[α_k²] ≤ Φ_k := diagonal + pair terms`, where
> - the diagonal is `Σ_p ‖τ_p‖_∞ · infl(supp p) · w_p`;
> - the pair terms are `Σ_{p≠p'} infl(supp p ∪ supp p') · E_μ[τ_p τ_{p'}]`.
>
> (4) List precisely the inputs that remain: the pair correlations
> (D-CORR), the trace sup-norms (D-INC), the round masses (D-ARITH) and the
> head (D-HEAD).
>
> (5) Using the dossier §4 numbers, estimate `Σ_k Φ_k` for two or three
> `δ` schedules, and say where the estimate is borderline.
>
> Full proofs for (2) and (3). A precise list for (4).

**S2 · A2 · D-INC**

> Prove the trace lemmas the criterion needs.
>
> (1) For an inert `p`, a prime `ℓ ∈ supp(p)` with `(e, f) = (v_ℓ h3, v_ℓ h5)`
> and a lower state `x`, write `N_p(x)` as a count of `X + Y = z_p` in
> `A_x μ_{ℓ^e} × B_x μ_{ℓ^f}`. Classify the cases:
> - `(e, 0)`, `(0, f)`, and `e, f ≥ 1`;
> - `z = 0` versus `z ≠ 0`;
> - same versus different cosets.
>
> Give the best provable sup-norm bound in each case, reducing to L4, SC,
> the Wronskian bound, Garcia–Voloch or Heath-Brown–Konyagin. For `e ≠ f`,
> say how you pass to `μ_{ℓ^{max(e,f)}}`, and state every range condition.
>
> (2) Equidistribution over lower coordinates: for a set `S` of lower states
> (a union of cosets of a subgroup of `∏_{ℓ'∈supp p, ℓ'≠ℓ} G_ℓ'`), bound the
> deviation of `μ(F_p ∩ S)/μ(S)` from `μ(F_p)`, in the form a second-moment
> argument can use. Prove one version by character sums when
> `h3·h5 ≫ p^{3/2}`, and one by incidence bounds when the subgroups are small.
>
> (3) Treat pitfalls P-z0 and P-proj explicitly: what transfers to higher
> digits and lift sections, and what does not.
>
> (4) Specify the numerical checks Codex X01 should run: parameter ranges and
> expected maxima.

**S3 · L · LIT**

> Answer Q1–Q8 of lane L.
>
> For each question give:
> - a verdict;
> - the exact citation (journal, year, theorem or proposition number, page);
> - the statement with exact hypotheses;
> - whether you verified it in the source.
>
> Keep an "unverified" list. End with the positioning verdict: is (N), or an
> obviously equivalent statement, a recognized open problem, or implied or
> contradicted by a known theorem?

**S4 · C1 · EQBASE**

> (a) State the exact mechanisms of:
> - Crocker 1971 (`p + 2^a + 2^b`; `2^{2^s} + 1` divides `2^a + 2^b` when `b − a = 2^s t` with `t` odd);
> - Crocker 2008 / Platt–Trudgian (`x² + y² + 2^a + 2^b`, scaling by 4);
> - A303637.
>
> For each, name the structural feature used: a common base, a multiplicative
> relation between the two exponential terms, or a factorization of the sum.
>
> (b) Define a class `𝒞` of covering constructions for (9, 25) containing
> every analogue you can formulate:
> - zero-target lines;
> - primes with `9 ∈ ⟨25⟩ (mod p)`, where the fibre becomes equal-base (write the transformation);
> - Fermat-type divisibility;
> - product and tower constructions from 1D coverings.
>
> (c) Prove that no member of `𝒞` covers a parity class, or isolate the
> sub-class you cannot decide and specify it as a Codex search family with
> the exact encoding. A useful fact: on the class `(u, v) ≡ (0, 0)` modulo
> `(N3, N5)`, every fibre value equals `3^{c1} + 5^{c2} ∈ {2, 4, 6, 8}`, so
> that class is never on a zero-target line.

**S5 · B0 · DESCENT (queued)**

> Referee the N2a candidate (card, report and replay) with the rules of
> `REFEREE.txt`, giving a verdict for each claim. Then extract every lemma that
> is correct and usable outside the `t = M` setting (CRT escape, the
> classification of exact tilings, the bound on fillable classes per row).
> Rewrite each as a standalone statement with hypotheses, in a form a
> distortion argument could cite. Say whether B1 (`S_L ∖ K ≠ ∅` for a general
> lower family) looks within reach, and why.

### Codex in Round 1

| Card | Starts | Depends on | Estimate |
|---|---|---|---|
| X00 part 1: core module and tests | R0 | — | 2–4 h |
| X06: integration tooling (validators, PR flow, log templates) | R0 | — | 2 h |
| X01: trace census v1 | after X00 part 1 | X00 | 4–8 h |
| X02: distortion simulator v0 | after X00 part 1 | X00 | 1 day |
| X05: round masses to `10⁹` and the head catalogue for `N = 45045` | R1 | X00 | 1–2 days |
| X04: the three UNKNOWN instances | R1 | — | ≤ 2 days, checkpointed |

## Default plan R2–R6

The plan adapts to referee outcomes. A failed precondition shifts the
schedule by one round; it does not trigger skipping ahead.

| Round | S1 | S2 | S3 | S4 | S5 (queued) |
|---|---|---|---|---|---|
| R2 | A3 · D-CORR (uses R1 S1/S2) | A4 · D-ARITH scoping | R · referee R1-S1 (D-CRIT) | L · follow-up on unverified items, or R · referee R1-S2 | X · red team on D-INC with X01 data |
| R3 | A1/A2 revisions per referee | A4 · D-ARITH | R · second referee for D-CRIT (cross-model via owner if possible) | C2 · search families for X03 | R · referee R2 claims |
| R4 | A5 · tail theorem assuming D-ARITH as a hypothesis | A3 or A4 continuation | R | C1 follow-up or B1 (only if B0 recommended it) | R |
| R5 | A5 | A4 | R | E · first scouting memo | R |
| R6 | A · open gap from the frontier note | A · open gap or A8 | R | R or C | Synthesis G1 once the R6 cards are in |

G1 runs as soon as the R6 cards and their Codex verifications are in.
