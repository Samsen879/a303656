module

public import A303656lean.MainAverage

/-! Sum a uniform off-diagonal correlation estimate. All numerical
collisions, including those at different indices, stay in tieMass. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Limit Window Filter Topology

theorem mean_box (X : ℕ) (f : Index × Index → ℝ) :
    mean (pairBox X) f = (∑ z ∈ pairBox X, f z) / ((box X).card:ℝ)^2 := by
  rw [mean,pairBox,card_product,Nat.cast_mul,sq]

theorem avg_error {X : ℕ} (hw : 0 < width 5 X) {R : ℝ} (hr : 0 ≤ R)
    (h : ∀ z ∈ unequal X, |value X z - scale X * coeff (gap z)| ≤ R) :
    |moment X (box X) - scale X * mainAvg X| ≤ tieMass X + R := by
  let f (z : Index × Index) := value X z - scale X * coeff (gap z)
  have ht : ∑ z ∈ ties X, |f z| = ∑ z ∈ ties X, value X z := by
    apply sum_congr rfl
    intro z hz
    have hg : gap z = 0 := Nat.dist_eq_zero (mem_filter.mp hz).2
    have hc : coeff (gap z) = 0 := by simp [hg,coeff]
    rw [show f z = value X z by simp [f,hc],value,abs_of_nonneg (corr_nonneg ..)]
  have hu : ∑ z ∈ unequal X, |f z| ≤ ∑ _z ∈ pairBox X, R :=
    (sum_le_sum h).trans (sum_le_sum_of_subset_of_nonneg (filter_subset ..) fun _ _ _ => hr)
  have hs : |∑ z ∈ pairBox X, f z| ≤
      (∑ z ∈ ties X, value X z) + ∑ _z ∈ pairBox X, R := by
    refine (abs_sum_le_sum_abs f _).trans ?_
    rw [← sum_filter_add_sum_filter_not _ (fun z => shift z.1 = shift z.2)]
    exact add_le_add ht.le hu
  have he : moment X (box X) - scale X * mainAvg X = mean (pairBox X) f := by
    rw [moment_eq,mainAvg,mean_box,mean_box,← mul_div_assoc,← sub_div,mul_sum,pairBox,
      ← sum_sub_distrib]
  rw [he,mean_box,abs_div,abs_of_nonneg (sq_nonneg ((box X).card:ℝ))]
  refine (div_le_div_of_nonneg_right hs (sq_nonneg ((box X).card:ℝ))).trans_eq ?_
  rw [add_div,← mean_box X (fun _ => R),mean_const (pairBox_pos hw)]
  rfl

theorem moment_error {A : ℝ} (ha : 0 < A) (hu : uniform A) {X : ℕ} (hw : 0 < width 5 X) :
    |moment X (box X) - scale X * mainAvg X| ≤ tieMass X + rem A X := by
  refine avg_error hw (rem_nn ha X) ?_
  intro z hz
  obtain ⟨hp,he⟩ := mem_filter.mp hz
  obtain ⟨hi,hj⟩ := mem_product.mp hp
  exact corr_error_dist ha hu (by unfold shift; positivity) (by unfold shift; positivity)
    (short_shift hi) (short_shift hj) he

theorem box_upper {A : ℝ} (ha : 0 < A) (hu : uniform A) {b : ℝ} (hb : C < b) :
    ∀ᶠ X in atTop, moment X (box X) < b := by
  obtain ⟨c,hc,hcb⟩ := exists_between hb
  have ht := (scale_limit.mul_const c).add (tieMass_limit.add (rem_limit A))
  rw [one_mul,add_zero,add_zero] at ht
  filter_upwards [main_upper hc,ht.eventually_lt_const hcb,
    (width_top (by decide : 1 < 5)).eventually (eventually_ge_atTop 1)] with X hm hx hw
  have hh := (abs_le.mp (moment_error ha hu hw)).2
  have h := mul_le_mul_of_nonneg_left hm.le (scale_nn X)
  linarith

end AC.Corr
