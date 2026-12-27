module

public import A303656lean.WindowFirst

/-! The external correlation estimate of Lane V, §2.1. Closed sums include
the origin. The use of the estimate for two prefixes is proved separately. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Limit
open scoped Classical

/-- S(x,m) of the V audit, PDF p. 7 lines 16–19, 56–58. -/
def S (x m : ℕ) := ∑ t ∈ range (x+1), (r2 t:ℝ) * r2 (t+m)

def sigma (u : ℕ) := ∑ d ∈ u.divisors, (d:ℝ)

/-- Main term per unit length, V audit, PDF p. 7 lines 21–23.
The absolute value is essential at odd m. -/
def coeff (m : ℕ) :=
  8 * |(2:ℝ)^(m.factorization 2 + 1) - 3| * sigma (ordCompl[2] m) / m

def E (x m : ℕ) := S x m - (x:ℝ)*coeff m

/-- The four ranges of (E1), in order, after θ = 7/64.
V audit, PDF p. 7 lines 28–55. -/
def branches (x m : ℝ) :=
  if m ^ (117/64:ℝ) ≤ x then x ^ (2/3:ℝ)
  else if m ^ (89/64:ℝ) ≤ x then m ^ (39/128:ℝ) * x ^ (1/2:ℝ)
  else if m ≤ x then m ^ (7/96:ℝ) * x ^ (2/3:ℝ)
  else m ^ (13/32:ℝ) * x ^ (1/3:ℝ)

/-- F. Chamizo, The Additive Problem for the Number of Representations
as a Sum of Two Squares, Mediterr. J. Math. 19 (2022), article 44,
17 pp., DOI 10.1007/s00009-021-01959-3, Theorem 1.1 with Lemma 2.3.
Frozen source a303656_lane_v_audit_20261112.pdf, PDF p. 7 (printed p. 6),
(E1), lines 13–58. Integer endpoints x ≥ 1 and positive shifts m.
The constant may depend on ε only. -/
def Chamizo2022 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ A : ℝ, 0 < A ∧ ∀ x m : ℕ, 1 ≤ x → 1 ≤ m →
    (m:ℝ) ^ (-ε) * |E x m| ≤ A * branches x m

def kappa (m : ℕ) : ℝ :=
  if m.factorization 2 = 0 then 1 else 2 - 3/(2:ℝ)^(m.factorization 2)

def oddDiv (m : ℕ) := m.divisors.filter fun d => ¬2 ∣ d

def oddMass (m : ℕ) := ∑ d ∈ oddDiv m, 1/(d:ℝ)

theorem kappa_bounds (m : ℕ) : 1/2 ≤ kappa m ∧ kappa m < 2 := by
  unfold kappa
  split
  · norm_num
  next h =>
    have hp : (2:ℝ) ≤ 2^(m.factorization 2) := by
      exact le_self_pow₀ (by norm_num) h
    have hb : 3/(2:ℝ)^(m.factorization 2) ≤ 3/2 := by gcongr
    constructor
    · linarith
    exact sub_lt_self _ (by positivity)

theorem oddDiv_eq {m : ℕ} (hm : m ≠ 0) : oddDiv m = (ordCompl[2] m).divisors := by
  ext d
  simp only [oddDiv,mem_filter,Nat.mem_divisors,hm,ne_eq,(Nat.ordCompl_pos 2 hm).ne',
    not_false_eq_true,and_true]
  constructor
  · rintro ⟨hd,h⟩
    have hc := (Nat.prime_two.coprime_iff_not_dvd.mpr h).symm
    exact (hc.pow_right (m.factorization 2)).dvd_of_dvd_mul_left
      (by rw [Nat.ordProj_mul_ordCompl_eq_self]; exact hd)
  intro hd
  exact ⟨hd.trans (Nat.ordCompl_dvd ..),fun he =>
    (Nat.prime_two.coprime_iff_not_dvd.mp (Nat.coprime_ordCompl Nat.prime_two hm))
      (he.trans hd)⟩

theorem sigma_div {u : ℕ} (hu : 0 < u) :
    sigma u / u = ∑ d ∈ u.divisors, 1/(d:ℝ) := by
  rw [sigma,← Nat.sum_div_divisors u (fun d => (d:ℝ)),sum_div_by]
  apply sum_congr rfl
  intro d hd
  rw [div_eq_div_iff (Nat.cast_pos.mpr hu).ne'
    (Nat.cast_pos.mpr (Nat.pos_of_mem_divisors hd)).ne',one_mul,← Nat.cast_mul,
    Nat.div_mul_cancel (Nat.dvd_of_mem_divisors hd)]

theorem coeff_eq {m : ℕ} (hm : 0 < m) :
    coeff m = 8 * kappa m * oddMass m := by
  have hu := Nat.ordCompl_pos 2 hm.ne'
  have h₁ : ((2:ℝ)^(m.factorization 2) * ↑(ordCompl[2] m)) = m := by
    exact_mod_cast Nat.ordProj_mul_ordCompl_eq_self m 2
  have h₂ : |(2:ℝ)^(m.factorization 2 + 1)-3| =
      kappa m * (2:ℝ)^(m.factorization 2) := by
    rw [kappa]
    split
    next h => rw [h]; norm_num
    next h =>
      have hp : (2:ℝ) ≤ 2^(m.factorization 2) := le_self_pow₀ (by norm_num) h
      rw [pow_succ,abs_of_nonneg (by linarith),sub_mul,div_mul_cancel₀ _ (by positivity)]
      ring
  rw [coeff,h₂,oddMass,oddDiv_eq hm.ne',← sigma_div hu]
  conv => lhs; arg 2; rw [← h₁]
  field_simp

end AC.Corr
