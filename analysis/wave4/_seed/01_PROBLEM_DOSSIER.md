# A303656 · Wave 4 problem dossier

Shared context for every wave-4 session (web Pro, Codex, referees). Version
2026-12-07.

**Status line.** A303656 is **UNRESOLVED**. There is no general proof and no
certified counterexample. Every result below was produced and checked by AI
models together with exact programs. No human mathematician has reviewed any
of it, and only a few statements are formalized (Lean: the two nonzero-target
L4 bounds and some finite statements).

Frozen inputs (cite these commits; do not cite moving branch heads):

| Source | Commit |
|---|---|
| ACP packet, handoff note (PR #50 head) | `4548059e32dbbec29cc6bf597bea3591698a380c` |
| Wave 3 integration (R1–R4, N1a, REF-N1a, L1, X1–X6, TRIAGE, W) | `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa` |
| N2a candidate | `eb24e40d765d1a0129b92f494878d22613a6d346` |
| Consolidation ledger K03c / spine K04 | `23c93daa73601fbb96e9c6b3910756960722777c` |
| main (after the archive pilot of 2026-12-06) | `e83962aace059b3a08ae62b92471b2947725df1a` |

---

## 1. The conjecture and what the project has

**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.

### 1.1 Two layers of the core difficulty

- **Every n (the conjecture itself).** For a fixed `n` there are only
  `Θ((log n)²)` residuals `n − 3^c − 5^d`. Sieve, circle-method and
  second-moment arguments average over `n` and do not reach a single `n`. The
  pointwise routes N-001…N-010, PF-N-001…PF-N-004 and the L5,3 lemma are
  closed. Comparable "sparse set plus sums of two squares, for every n"
  statements appear to be open in general. Wave 4 gives this layer a small
  scouting budget only (lane E).
- **Almost all n.** The chain in §1.2 reduces "density(E) = 0" to a finite
  two-parameter covering question (N) (§2). This is the main target of wave 4.

### 1.2 The chain from (N) to almost-all

Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
| R(146), genuine model | A genuine finite zero needs ≥ 147 distinct joint-nonregular inert primes `p` with `p² ∣ q` (Haar-only version: 30; C22: 23) | Conditional on C21 (H1) rigidity and (H2) regular averaging; wave 3 R3: ACCEPT with wording corrections |
| Fact | A joint-nonregular prime satisfies `3^{p−1} ≡ 5^{p−1} ≡ 1 (mod p²)`. Only two base-3 Wieferich primes (11 and 1006003) are known below `9.7·10¹⁴`, and neither is base-5 Wieferich, so no joint-nonregular prime is known | Verified for the named primes |

**Conditional theorem (wave 3 W manuscript).** If at most 146 primes
`p ≡ 3 mod 4` are joint-nonregular, then `#(E ∩ [2, x]) = o(x)`.

**Unconditional quantitative results (frozen in wave 4).** The limsup of the
exceptional proportion is below 664.964 ppm, overall and in every class mod
216 (#166 → #197 → #208 → #212, refereed). The replayed spine continues to
`< 224.201827084073` ppm (#2056; its arithmetic was independently replayed,
but not every analytic step was refereed). **Do not work on this route in wave 4.**

---

## 2. The core problem (N)

### 2.1 Notation (ACP packet §1.1)

- **Inert prime:** a prime `p > 3` with `p ≡ 3 (mod 4)`; then `v₂(p − 1) = 1`.
- `h3(p) = ord_p 9 = oddpart(ord_p 3)` and `h5(p) = ord_p 25 = oddpart(ord_p 5)`.
  Both are **odd** and both divide `(p − 1)/2`. Put `H_p = max(h3, h5)`.
  `supp(p)` is the set of primes dividing `h3(p)·h5(p)`; all of them are odd.
- **Parity class** `c = (c1, c2) ∈ {0,1}²`: the exponents are `α = c1 + 2a` and
  `β = c2 + 2b`.
- **Fibre:** `F_p^c(z) = {(a, b) ∈ Z/h3 × Z/h5 : 3^{c1}·9^a + 5^{c2}·25^b ≡ z (mod p)}`,
  read as a periodic subset of `Z²` (or of `Ẑ²`). For fixed `p` and `c`, the
  fibres over `z ∈ F_p` partition the class.
- **Weight:** `w_p^c = max_z |F_p^c(z)| / (h3·h5) ≤ 1/H_p`.
- **Row structure.** In row `a`, the fibre is either empty or exactly one
  residue class `b ≡ β_p(a) (mod h5(p))`, where
  `25^{β_p(a)} ≡ (z − 3^{c1}9^a)/5^{c2}`. Symmetrically, each column holds at
  most one class mod `h3(p)`.

### 2.2 The statement

**ACP_c(T, z).** Fix a class `c`, a finite set `T` of distinct inert primes,
and targets `z = (z_p)_{p∈T}` with `z_p ∈ F_p`. Put `N3 = lcm h3(p)` and
`N5 = lcm h5(p)`. Is `⋃_{p∈T} F_p^c(z_p) = Z/N3 × Z/N5`?

**(N).** For every `c ∈ {0,1}²`, every `T` and every `z`, the answer is no.
Equivalently:

```
∀c ∀T ∀(z_p)_{p∈T} ∃(u, v) ∈ Z/N3 × Z/N5 ∀p ∈ T :  3^{c1}·9^u + 5^{c2}·25^v ≢ z_p (mod p).
```

**CRT form.** There is no integer `Z` and finite set `T` of inert primes such
that for every `(α, β)` in a parity class, `Z − 3^α − 5^β` is divisible by
some `p ∈ T`.

Points to keep exact:

1. Each `z_p` is fixed once. It is the same in every lower fibre and every
   row, and the avoider `(u, v)` must work for all primes simultaneously.
2. LP only needs (N) for the classes not killed by the 2-adic and prime-3 rules
   (L2 in §3). Proving all four classes is the clean target.
3. Covering supports must be counted **inclusion-minimally**. Adding primes to a
   cover keeps it a cover, so "Y-finite / Y-infinite" refer to minimal supports.

### 2.3 What each answer means

- **(N) true** ⇒ LP holds unconditionally ⇒ (with A2 and V) density(E) = 0.
  This would be an unconditional almost-all theorem for A303656.
- **(N) false** ⇒ a covering exists in the pretend model. A genuine zero would
  then need such a covering by actual joint-nonregular primes. Local methods
  cannot prove LP, unless every minimal covering can be confined to an
  explicit finite list of primes that is then checked directly (Y-finite).

### 2.4 The converse caveat

An ordinary covering of a single class does **not** automatically give a
pretend zero. The proven sufficient condition is that the same targets cover
both `β`-classes of one `α`-parity. In the exact form of the wave 3 R2
"sibling criterion", fix the odd-prime outputs `y`. Let `W_ij(y)` be the set
of `β mod 3^h` labels in class `(i, j)` that carry a common odd-prime
survivor, where `h = v₃(ord_m 25)` and `m` is the product of the fixed inert
prime powers. The criterion asks for some `i, b ∈ {0,1}` and one center
`L mod 3^h` with `W_{i,1−b}(y) = ∅` and
`W_{ib}(y) ⊆ {t ≠ L : v₃(t − L) even}`.
([R2 card](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md))

### 2.5 Why the problem is two-dimensional

Restricted to one row, a covering is an ordinary 1D covering system with one
residue class per prime. Such systems exist here: a `β`-line is covered by 18
inert primes with `lcm h5 = 315`. Any proof of (N) must use how the row class
`β_p(a)` moves with `a`, which is a discrete logarithm of an affine function of
`9^a`, together with the fact that each `z_p` is fixed across all rows.

---

## 3. Established facts about coverings

All entries are candidates unless marked otherwise. "ACP" means the PR #50
packet `REPORT.md`; "W3" means the wave 3 integration branch.

| Name | Statement | Status / source |
|---|---|---|
| L1 (lift) | The bad set of every inert prime, regular or not, lies in a fibre `F_p(a mod p)`. For a pretend joint-nonregular prime, a suitable lift `a mod p²` makes the whole fibre bad. | PROVED, ACP §1.2 |
| L2 (2 and 3) | 2-adic: on class `c`, `s` is Haar on `r_c + 8Z₂` with `r_00 = 2, r_10 = 4, r_01 = 6, r_11 = 0`. Class `c` is killed by the 2-norm iff `(a − r_c) mod 8 ∈ {3, 6, 7}` (`k ≥ 3`). Prime 3: `s ≡ 5^β (mod 3^k)`; if `3 ∣ a` there is no zero from 3; otherwise the bad set depends only on the parity and 3-adic coordinate of `β`. | PROVED + brute force, ACP §1.3 |
| P1 | `f_q(a) = 0` ⇒ a parity class unaffected by 2 and 3 is covered by inert fibres (`a` odd: two classes remain and 3 affects at most one `β`-parity; `a` even: three remain). | Forward direction ACCEPTED (W3 R4); converse see §2.4 |
| L3 (richness) | In an inclusion-minimal cover with fixed targets, every odd prime `ℓ` dividing some `h3·h5` is used by ≥ `ℓ` active primes. Second count: for each coordinate `i ∈ {3, 5}` reaching the top level `J_i = max_p v_ℓ(h_i(p)) > 0`, at least `ℓ` primes reach `J_i` in that coordinate. | PROVED (ACP §2; both versions W3 R4) |
| L4 | `M` odd prime, `p ≡ 1 (mod M)`, `A = uμ_M`, `B = u'μ_M`, `N(z) = #{(x,y) ∈ A×B : x + y = z}`. `z = 0`: `N ∈ {0, M}`, a full line. `z ≠ 0`: `N ≤ M − 1`; `N ≤ (M − 1)/2` if `A ≠ B`; `N ≤ M − 2` if `A = B` and `M ≥ 5`. | PROVED; the two nonzero bounds are formalized in Lean (W3 X6) |
| SC | For odd `M > 1`, `M ∣ p − 1`, `H ≤ F_p^×` of order `M`, `u, z ≠ 0`: `#{(x, y) ∈ (uH)² : x + y = z} ≤ (M + 1)/2`. Equality occurs, for example `p = 11, M = 5, u = 1, z = 2` (3 solutions). Known result (Betsumiya–Hirasaka–Komatsu–Munemasa, Thm 1.1(i), cyclotomic numbers; needs `p ≥ 2M + 1`). | KNOWN / PROVED; refereed (W3 N1a + REF-N1a) |
| Wronskian bound | `M` odd prime, `4M < p`, `e = (p − 1)/M ≥ 4`, `I = 1_{z/u ∈ H}`: `5N ≤ 2M + 4 − 4I`. At index 2: `N = (M − χ(w))/2`. | Local proof (W3 L1); REF-N1a did not sign off the five-column Wronskian |
| Theorem F | On a fresh `M`-fibre, `M` active traces cover `Z_M²` iff each has measure exactly `1/M` and they are pairwise disjoint. Then every trace is a line of type V (`X = c`), H (`Y = c`) or S (`z = 0`, `X − vY = c`), and all `M` lines are parallel and of one type. | PROVED, ACP §2 |
| §5.3 count | On one first-level plane, if `M + s` traces cover the `M²` points, `L` of them are full lines, and the rest have ≤ `(M + 1)/2` points each, then `L ≥ M − s − ⌊2s/(M − 1)⌋`. For `s = 0` all lines are parallel. It does **not** choose a shared avoider across lower fibres and primes. | REF-N1a verdict |
| Pitfall P-z0 | A nonempty zero target is a full line (`M` points); e.g. `p = 7, c = (0,1), z = 0` is `u ≡ 1 + 2v (mod 3)`. Any count or descent that drops this line is invalid. | REF-N1a |
| Pitfall P-proj | Bounds for one `M × M` coset block do not transfer to higher levels, low-digit projections or arbitrary lift sections. `p = 19, M = 3, c = (0,0), z = 2`: 5 points on the 9×9 quotient, 4 points in the mod-3 projection, 3 on a given lift section, 2 on the legal terminal block. | REF-N1a, reproduced in `tools/test_fibrekit.py` |
| Complete catalogue | All inert `p` with `H_p < B` divide `gcd(∏_{h odd<B}(3^{2h} − 1), ∏_{h odd<B}(5^{2h} − 1))`. `B = 16384`: 2216 inert primes (largest 103,859,419). `B = 32768`: 4161 inert primes (largest 2,094,938,071); the gcd has 445,503 bits and 5,709 distinct prime factors. Union-bound sums `Σ w_p^c` over `B = 32768`: 1.17 / 1.71 / 1.75 / 1.58 for classes 00 / 01 / 10 / 11. | FINITE COMPUTATION, independently verified (ACP §3.1; W3 R3) |
| Theorem A | For every class there is no covering using only primes with `H_p < 16384`. So every covering, and every genuine zero, uses some `p` with `H_p ≥ 16384`, in particular `p ≥ 32771`. The `B = 32768` core (593 primes) has no certificate. | PROVED + FINITE COMPUTATION (ACP §3.2; W3 X2 fallback) |
| R(146), pure model | Every covering (`Q = ∅`) uses at least 147 fibres, including one with `H_p ≥ 16384`. Tightest margin: class 11, `M = t = 83`, margin `1070605184859/10¹⁵`. | PROVED + FINITE COMPUTATION; W3 R3 ACCEPT |
| Proposition H | For any fixed probability measure `μ`, `Σ_p max_z μ(F_p(z)) ≥ Σ_p 1/p`. The 19,789 inert primes `7 ≤ p ≤ 473899` make the right side ≥ 1. So no union bound, LP dual or fixed-measure certificate can prove (N) on that pool. It does **not** exclude arguments that use compatibility between the fixed targets, row by row or adaptively. | PROVED NEGATIVE STRUCTURAL THEOREM (ACP; W3 TRIAGE §4) |
| One-parameter controls | A `β`-line (fixed `α`) is covered by 18 inert primes (`N = 315`, explicit). The `α`-line with `h3 ∣ 315` is not. | FINITE COMPUTATION (ACP §3.5; W3 X4) |
| X4 | 16 native 2D negative controls (periods 315, 945, 3465, 15015; inert primes only) have no cover; exact fibre-bound proofs, the largest fibre-bound sum being `1652/1815`. | FINITE COMPUTATION (W3 X4) |
| X3 / X3b | SC census: 579,174 pairs `(M, p)` with zero violations. All-`p` certificates for all 45 prime orders `5 ≤ M ≤ 211`. | FINITE COMPUTATION / CERTIFICATE (W3) |
| UNKNOWN instances | Base-2 `N = 630`, `N = 6930`; the `α`-line `N = 3465`. CP-SAT returned UNKNOWN. | Open (W3 X2) |
| Corollary F' | If the lower good set `U` has `μ(U) > 1/3`, then `t = M ≥ 13` actives cannot cover the fresh fibres above `U`. | PROVED (ACP §2) |
| N2a | With `t = M` and a lower survivor, the top primes can only all be type V or all type H; each real row then has at most one class mod `m` (`m ≥ 3`) that the top primes can fill. Gap: `S_L ∖ K ≠ ∅` for a general lower family is unproved, and `t > M` is open. | CANDIDATE, unrefereed ([card](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)) |

---

## 4. Planning heuristic: round masses (NOT a theorem)

`data/round_mass/` (scripts and outputs in this package) computes, for every
inert `p ≤ 10⁷`:

- `top(p)`, the largest prime factor of `h3·h5`, used as a round index in the
  BBMST style;
- the weight `w_p^c`, computed **exactly** for `p ≤ 30000` and replaced by the
  crude bound `1/H_p` above that.

The round mass is `M_c(ℓ) = Σ_{top(p) = ℓ} w_p^c`.

| Class | First moment `Σ_ℓ M(ℓ)` | `Σ_ℓ M(ℓ)²` | `Σ_{ℓ>13} M(ℓ)²` | `Σ_{ℓ>31} M(ℓ)²` | Head mass `Σ_{ℓ≤31} M(ℓ)` |
|---|---|---|---|---|---|
| 00 | 1.723 | 0.160 | 0.0081 | 0.0033 | 0.874 |
| 01 | 2.226 | 0.292 | 0.0164 | 0.0073 | 1.189 |
| 10 | 2.244 | 0.330 | 0.0155 | 0.0059 | 1.250 |
| 11 | 2.085 | 0.222 | 0.0178 | 0.0067 | 1.077 |

The largest rounds are `ℓ = 3` (mass 0.30–0.46), `ℓ = 5` (0.22–0.23),
`ℓ = 11` (0.10–0.21) and `ℓ = 7` (0.08–0.13). Round 3 below `10⁷` consists of
`p = 7, 19, 163, 487, 1459, 39367` (all of the form `2·3^k + 1`). Round 5 has
20 primes below `10⁷`: `11, 31, 151, 251, 271, 751, 811, 2251, …`. With the
crude weights, `ℓ·M(ℓ)` stays bounded (maximum about 2.5–3.2, mean 0.5–1.3),
which is consistent with `M(ℓ) ≈ C/ℓ`.

**Reading.**

- The first moment exceeds 1, so union bounds fail; this is consistent with
  Proposition H.
- The sum of squared round masses is well below 1, and the tail `ℓ > 31`
  contributes under 0.01.
- The BBMST criterion (§5.1) charges each round about its squared coverage,
  not its coverage. That is why the distortion method is the main bet.

**Caveats.**

- `X` is finite.
- Tail weights are crude upper bounds.
- `E[α_k²] ≈ M(ℓ_k)²` assumes near-independence of distinct traces, which is
  obstacle O1.
- The criterion constants `4δ(1 − δ)` and the density inflation `(1 − δ)^{−|supp|}`
  make the head rounds borderline unless they are treated exactly.

---

## 5. Methods and literature anchors

These are leads. **Verify every statement at the source before using it.**

### 5.1 The distortion method (main tool)

- R. Hough, *Solution of the minimum modulus problem for covering systems*,
  Ann. of Math. 181 (2015): the minimum modulus of a covering with distinct
  moduli is at most `10¹⁶`.
- Balister–Bollobás–Morris–Sahasrabudhe–Tiba (BBMST):
  - *Erdős covering systems*, Acta Math. Hungar. 161 (2020) 540–549, arXiv:2211.01417.
    Theorem 2.1 is a hyperplane covering of a product space. Lemma 3.2 is the
    criterion: if `(4δ(1 − δ))⁻¹ Σ_k E_{k−1}[α_k²] < 1`, there is no cover.
    Lemma 4.2: `P_k(A) ≤ ∏_{j∈F(A)} 1/((1 − δ)|S_j|)`. Lemma 4.1 is the second
    moment for non-parallel hyperplanes.
  - *On the Erdős covering problem: the density of the uncovered set*,
    Invent. Math. 228 (2022) 377–414, arXiv:1811.03547. General moduli; bound 616,000.
  - *The Erdős–Selfridge problem with square-free moduli*, Algebra Number
    Theory 15 (2021) 609–626: no covering with distinct odd squarefree moduli.
- Mechanism: reveal coordinates one round at a time, and let `α_k(x)` be the
  fraction of the fibre above `x` covered in round `k`. Move mass off covered
  points, capping the gain at `1/(1 − δ)`. Then `P_k(B_k) ≤ E_{k−1}[α_k²]/(4δ(1 − δ))`,
  and later rounds preserve it. The lemma holds for **any** product space
  and any sets measurable in the first `k` coordinates. The measures depend
  on the revealed targets, so **Proposition H does not apply to them**.
- Duan–Ge–Wang–Wang–Xue, *On covering systems over finite nilpotent groups
  and lattices*, arXiv:2611.03290. Distortion for cosets in finite nilpotent
  groups (Sylow decomposition). Theorem 1.4 allows repeated indices under a
  summability condition. It covers cosets only, not curve-like sets.
- R. Hough, P. Nielsen, *Covering systems with restricted divisibility*,
  Duke Math. J. 168 (2019): every distinct covering system has a modulus
  divisible by 2 or 3. Uses LLL / Shearer.
- Related: Cummings–Filaseta–Trifonov (squarefree, minimum modulus ≤ 118);
  arXiv:2611.15110 (if a distinct covering has only odd moduli then `45 ∣ lcm`);
  arXiv:2607.25628 (kernel-checked: an odd covering has lcm > 10000);
  Harrington–Sun–Wong (arXiv:2104.00602) and Schaumann–Wong
  (arXiv:2507.16135) on odd coverings with one repeated modulus;
  Cremona–Koymans, *Lattice coverings and homogeneous covering congruences*
  (arXiv:2601.03212).

### 5.2 Equations `x + y = z` in multiplicative subgroups and cosets

- Garcia–Voloch, *Fermat curves over finite fields*, J. Number Theory 30
  (1988): `|G ∩ (G + q)| ≤ 4|G|^{2/3}` for `|G| < (p − 1)/((p − 1)^{1/4} + 1)`.
- Heath-Brown–Konyagin, Quart. J. Math. 51 (2000): Stepanov's method,
  `|G ± G| ≫ |G|^{3/2}` for `|G| = O(p^{2/3})`.
- Shkredov–Vyugin, Mat. Sb. 203 (2012); Corvaja–Zannier and later work on
  `P(x, y) = 0` with `x ∈ g₁G`, `y ∈ g₂G`; Betsumiya–Hirasaka–Komatsu–Munemasa
  (cyclotomic numbers, behind SC); Mattarei (bounds used in W3 L1).
- Weil-type character sums give equidistribution when `h3·h5 ≫ p^{3/2}`.

### 5.3 Primes with simultaneously small or smooth orders

- Bugeaud–Corvaja–Zannier, Math. Z. 243 (2003): `gcd(aⁿ − 1, bⁿ − 1) < exp(εn)`
  for large `n` (ineffective). Corvaja–Zannier (2005) extend this to S-units,
  Levin (2019) to several variables; see also Ailon–Rudnick.
- Pomerance–Shparlinski, *Smooth orders and cryptographic applications*
  (ANTS 2002), Theorem 3. Already used in A2; check the exact ranges.
- Effectivity matters. A tail bound that holds only beyond an ineffective
  threshold cannot be combined with a computed head.

### 5.4 Analogues and positioning

- Erdős (1950): a covering system shows that a positive proportion of odd
  numbers are not `p + 2^k`.
- R. Crocker, Pacific J. Math. 36 (1971): infinitely many odd numbers are not
  `p + 2^a + 2^b` (Fermat-number divisibility when `b − a = 2^s t`).
  H. Pan, Acta Arith. 148 (2011): the count up to `x` is at least
  `x·exp(−C log x · log₄x/log₃x)`. Positive density appears to be open.
- Sun–Le (2001), Yuan (2004): `c(2^a + 2^b) + p^α` (coverings exist for
  suitable `c`).
- Crocker (2008), Platt–Trudgian (arXiv:1610.01672): infinitely many integers
  `2^α N₀` (`N₀ = 1151121374334`) are not sums of two squares and at most two
  powers of 2 (scaling by 4). Their Question 2 asks for the density, which is
  open.
- A303637 (`x² + y² + 2^z + 5·2^w`) has a counterexample at 18,836,421,387
  (equal base).
- (N) is the mixed-base, odd-period, two-parameter member of this family. The
  scaling tricks need equal bases and are unavailable for (3, 5) (target
  EQBASE).

---

## 6. Closed or frozen (do not re-enter)

- Exceptional-density ppm improvements (TRANSFER_DENSITY and BOOLEAN_SIEVE
  quantitative work).
- Raising root thresholds (23 → 147 → …) with measure budgets. Proposition H
  caps them.
- Pointwise every-n attacks with averaging tools (N-001…N-010,
  PF-N-001…PF-N-004, L5,3).
- Searching for real joint-Wieferich primes as a strategy.
- The GAP24, D13, H91, PELL_JR, CLASS8_Q4 and RANK7 lines, unless a session
  shows explicitly how the work serves a registered target.
- Restating the single-class converse as "iff".
- Re-deriving known results (L3, L4, SC, Theorem F, Proposition H) without new
  content.

---

## 7. Pinned sources

- ACP README: https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md
- ACP producer report: https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md
- Almost-all handoff: https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/docs/ALMOST_ALL_ROUTE_HANDOFF.md
- Wave 3 triage report: https://github.com/Samsen879/a303656/blob/b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa/analysis/wave3/TRIAGE/report.md
- Wave 3 R2 / R3 / R4 / REF-N1a / L1 / X4: under `analysis/wave3/` at `b8c83cd`
- N2a candidate: https://github.com/Samsen879/a303656/tree/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a
- Spine report (79 spine PRs): https://github.com/Samsen879/a303656/blob/23c93daa73601fbb96e9c6b3910756960722777c/analysis/consolidation/K04/SPINE_REPORT.md
- Earlier prompts: `docs/research_prompts/` at `4548059`
