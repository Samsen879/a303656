module

public import A303656lean.BoxMoment

/-! The second moment on the original closed interval. The lower bound
uses only the unconditional first moment. The upper bound uses the
uniform correlation estimate, with the weighted strip controlled before
passing to the limit. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Window Limit Filter Topology

theorem balanced_sq (u v : ℝ) {t : ℝ} (ht : 0 < t) :
    (u+v)^2 ≤ (1 + 1/t)*u^2 + (1+t)*v^2 := by
  field_simp
  nlinarith [sq_nonneg (u-t*v)]

theorem weighted_bound {X : ℕ} (hw : 0 < width 5 X) {t : ℝ} (ht : 0 < t) :
    empirical (fun n => (W n)^2) X ≤
      (1+1/t) * moment X (box X) + (1+t) * moment X (strip X) := by
  simp only [moment,empirical,← mul_div_assoc,← add_div,mul_sum,← sum_add_distrib]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  refine sum_le_sum fun n hn => ?_
  exact (pow_le_pow_left₀ (W_nonneg n) (block_bounds hw hn).2 2).trans (balanced_sq _ _ ht)

theorem W_upper {A : ℝ} (ha : 0 < A) (hu : uniform A) {b : ℝ} (hb : C < b) :
    ∀ᶠ X in atTop, empirical (fun n => (W n)^2) X < b := by
  obtain ⟨c,hc,hcb⟩ := exists_between hb
  have hh : Tendsto (fun k : ℕ => 1/√(k:ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop)
  have ht := ((hh.const_add 1).mul_const c).add (shortErr_limit.const_mul (1296*D))
  rw [add_zero,one_mul,mul_zero,add_zero] at ht
  have hw := width_top (by decide : 1 < 5)
  filter_upwards [box_upper ha hu hc,(ht.comp hw).eventually_lt_const hcb,
    hw.eventually (eventually_ge_atTop 1),eventually_ge_atTop 1] with X h₁ h₂ h₃ h₄
  have hpos := sqrt_pos.mpr (Nat.cast_pos.mpr h₃)
  refine lt_of_le_of_lt (weighted_bound h₃ hpos) ?_
  refine lt_of_le_of_lt (add_le_add (mul_le_mul_of_nonneg_left h₁.le (by positivity))
    (mul_le_mul_of_nonneg_left (strip_estimate h₄ h₃) (by positivity))) ?_
  change (1+1/√(width 5 X))*c + (1296*D)*((1+√(width 5 X))/width 5 X) < b at h₂
  exact lt_of_eq_of_lt (by ring) h₂

end AC.Corr

namespace AC.Limit

open Finset Filter Topology

theorem mixed_lower (q : ℕ+) (X : ℕ) :
    2 * empirical (fun n => W n * profile q n) X -
      empirical (fun n => (profile q n)^2) X ≤ empirical (fun n => (W n)^2) X := by
  have h : 0 ≤ empirical (errorAt W q) X :=
    div_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _)
  rw [expand_error] at h
  linarith

theorem W_lower {b : ℝ} (hb : b < C) :
    ∀ᶠ X in atTop, b < empirical (fun n => (W n)^2) X := by
  obtain ⟨j,hj⟩ := (C_eq.1.eventually_const_lt hb).exists
  let q := fac j
  have ht := ((first_mixed (first_W q)).const_mul 2).sub (second_periodic q)
  rw [show 2 * second q - second q = second q by ring] at ht
  exact (ht.eventually_const_lt hj).mono fun X h => h.trans_le (mixed_lower q X)

theorem second_of_uniform {A : ℝ} (ha : 0 < A) (hu : Corr.uniform A) : Second := by
  exact tendsto_order.mpr ⟨fun _ => W_lower,fun _ => Corr.W_upper ha hu⟩

theorem second_of_Chamizo (hc : Corr.Chamizo2022) : Second := by
  obtain ⟨A,ha,hu⟩ := Corr.specialize hc
  exact second_of_uniform ha hu

theorem I3_of_Chamizo (hc : Corr.Chamizo2022) : I3 := by
  exact (I3_iff_second first_W).mpr (second_of_Chamizo hc)

theorem V_of_Chamizo (hc : Corr.Chamizo2022) : V := by
  exact V_by_moments first_W (second_of_Chamizo hc)

end AC.Limit
