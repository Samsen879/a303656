module

public import A303656lean.ShiftCongruence
public import A303656lean.PrimeLog

/-! Control divisors above exp(√k), with k the shorter side of the box,
by the logarithmic moment already available in the Romanoff argument. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Limit Window Romanoff Filter Topology

def budget (k : ℕ) := 2 * log k + 4 * log 5

def largeErr (k : ℕ) := 2 * (10 + 8 * budget k) * budget k / √k

theorem prime_budget {X m : ℕ} (hw : 0 < width 5 X) (hm : m ≤ 2*X) :
    primeWeight m ≤ budget (width 5 X) := by
  let k := width 5 X
  have hk : (1:ℝ) ≤ k := by exact_mod_cast hw
  have h₅ : 0 ≤ log 5 := log_nonneg (by norm_num)
  by_cases hn : m = 0
  · simp only [hn,primeWeight,Nat.primeFactors_zero,sum_empty,budget]
    exact add_nonneg (mul_nonneg (by norm_num) (log_natCast_nonneg _))
      (mul_nonneg (by norm_num) h₅)
  have hl : log m / k ≤ 4 * log 5 := by
    rw [div_le_iff₀ (Nat.cast_pos.mpr hw : 0 < (k:ℝ))]
    have hh := (log_le_log (Nat.cast_pos.mpr (Nat.pos_of_ne_zero hn))
      (Nat.cast_le.mpr hm)).trans (log_upper (by omega))
    refine hh.trans ?_
    change ((k:ℝ)+3) * log 5 ≤ _
    nlinarith
  unfold primeWeight budget
  rw [← sum_filter_add_sum_filter_not _ (· ≤ k)]
  apply add_le_add (Tail.prime_log hw _ (fun p hp =>
    ⟨Nat.prime_of_mem_primeFactors (mem_filter.mp hp).1,(mem_filter.mp hp).2⟩))
  refine le_trans ?_ hl
  let t := m.primeFactors.filter (fun p => ¬p ≤ k)
  have hs : ∑ p ∈ t, log p ≤ log m :=
    (sum_le_sum_of_subset_of_nonneg (filter_subset ..)
      (fun p _ _ => log_natCast_nonneg p)).trans (sum_prime_log hn)
  refine le_trans ?_ (div_le_div_of_nonneg_right hs (Nat.cast_nonneg _))
  rw [sum_div_by]
  apply sum_le_sum
  intro p hp
  exact div_le_div_of_nonneg_left (log_natCast_nonneg _) (Nat.cast_pos.mpr hw)
    (Nat.cast_le.mpr (le_of_not_ge (mem_filter.mp hp).2))

theorem large_divisors {X m : ℕ} (hw : 0 < width 5 X) (hm : m ≤ 2*X)
    (s : Finset ℕ) (hs : s ⊆ m.divisors) (hd : ∀ d ∈ s, exp (√(width 5 X)) < d) :
    (∑ d ∈ s, 1 / (d:ℝ)) ≤ largeErr (width 5 X) := by
  have hp := prime_budget hw hm
  have hq := (weight_bound m).trans
    (add_le_add_right (mul_le_mul_of_nonneg_left hp (by norm_num : (0:ℝ) ≤ 8)) 10)
  rw [largeErr,le_div_iff₀ (sqrt_pos.mpr (Nat.cast_pos.mpr hw)),mul_comm, mul_sum]
  calc
    _ ≤ ∑ d ∈ s, log d / d := by
      apply sum_le_sum
      intro d h
      have hh := log_le_log (exp_pos _) (hd d h).le
      rw [log_exp] at hh
      rw [mul_one_div]
      exact div_le_div_of_nonneg_right hh (Nat.cast_nonneg _)
    _ ≤ ∑ d ∈ m.divisors, log d / d :=
      sum_le_sum_of_subset_of_nonneg hs (fun d _ _ =>
        div_nonneg (log_natCast_nonneg _) (Nat.cast_nonneg _))
    _ ≤ _ := (log_weight m).trans (mul_le_mul
      (mul_le_mul_of_nonneg_left hq (by norm_num)) hp (primeWeight_nn _)
      (mul_nonneg (by norm_num) ((weight_nn m).trans hq)))

theorem largeErr_limit : Tendsto largeErr atTop (𝓝 0) := by
  have hn : Tendsto (fun k : ℕ => (k:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hq : 0 < (1/4:ℝ) := by norm_num
  let t (k : ℕ) := (k:ℝ) ^ (1/4:ℝ)
  have ht : Tendsto t atTop atTop := (tendsto_rpow_atTop hq).comp hn
  have hc (a : ℝ) : Tendsto (fun k => a/t k) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop ht
  have hl : Tendsto (fun k : ℕ => log k / t k) atTop (𝓝 0) :=
    (isLittleO_log_rpow_atTop hq).tendsto_div_nhds_zero.comp hn
  have hb : Tendsto (fun k => budget k / t k) atTop (𝓝 0) := by
    simpa only [budget,add_div,mul_div_assoc (2:ℝ), mul_zero,zero_add] using
      (hl.const_mul 2).add (hc (4*log 5))
  have hd := (((hc 10).add (hb.const_mul 8)).const_mul 2).mul hb
  simp only [mul_zero,add_zero] at hd
  refine hd.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with k hk
  have he : √(k:ℝ) = t k*t k := by
    rw [sqrt_eq_rpow,show (1/2:ℝ) = 1/4 + 1/4 by norm_num,
      rpow_add (Nat.cast_pos.mpr hk)]
  rw [largeErr,he]
  ring

theorem shortErr_limit :
    Tendsto (fun k : ℕ => (1 + √(k:ℝ)) / k) atTop (𝓝 0) := by
  have hn : Tendsto (fun k : ℕ => (k:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have h₁ : Tendsto (fun k : ℕ => 1/(k:ℝ)) atTop (𝓝 0) := tendsto_const_nhds.div_atTop hn
  have h₂ : Tendsto (fun k : ℕ => 1/√(k:ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_sqrt_atTop.comp hn)
  have h := h₁.add h₂
  rw [add_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with k hk
  rw [add_div,add_right_inj,div_eq_div_iff (sqrt_pos.mpr (Nat.cast_pos.mpr hk)).ne'
    (Nat.cast_pos.mpr hk : (0:ℝ) < k).ne',one_mul,mul_self_sqrt (Nat.cast_nonneg _)]

end AC.Corr
