module

public import A303656lean.ShiftTies
public import A303656lean.WeightExample

/-! An actual repeated shift, a boundary exponent whose residual is
the origin, and a finite count of pairs of equal norms. -/

@[expose] public noncomputable section

namespace AC.Small

open Window Limit Corr Finset

theorem twins5 :
    (EqualNorm.twins 5).card = 113 ∧
    (∑ m ∈ range 6, (r2 m:ℝ)^2) ≤ 1280*5*(1+Real.log (2*5)) ∧ corr 2 2 2 = 33/2 := by
  refine ⟨?_,?_,?_⟩
  · rw [EqualNorm.twins_card]
    decide
  · simpa using EqualNorm.diagonal (by decide : 0 < 5)
  rw [corr,empirical,show Icc (2:ℕ) (2*2) = {2,3,4} by decide]
  norm_num [move,W_values.1,W_values.2.1,show r2 2 = 4 by decide]

theorem strip64 :
    (4,0) ∈ strip 64 ∧ move (shift (4,0)) 82 = 1 ∧
    0 < moment 64 (strip 64) ∧ moment 64 (strip 64) ≤ 1296*D/width 5 64 := by
  have h : (4,0) ∈ strip 64 := by decide
  have hm : move (shift (4,0)) 82 = 1 := by
    norm_num [shift,move,W_values.1]
  have hw : 0 < width 5 64 := by decide
  refine ⟨h,hm,?_,strip_estimate (by decide) hw⟩
  apply div_pos _ (by norm_num : 0 < ((64:ℕ):ℝ))
  have hp : 0 < num (strip 64) 82 :=
    lt_of_lt_of_le (show 0 < move (shift (4,0)) 82 by rw [hm]; norm_num)
      (single_le_sum (f := fun z => move (shift z) 82) (fun _ _ => move_nn ..) h)
  have hb : 0 < block (strip 64) 64 82 := div_pos hp (Nat.cast_pos.mpr (box_pos hw))
  exact lt_of_lt_of_le (pow_pos hb 2)
    (single_le_sum (f := fun n => (block (strip 64) 64 n)^2)
      (fun _ _ => sq_nonneg _) (show 82 ∈ Icc (64:ℕ) (2*64) by decide))

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1200000 in
theorem tie28 :
    shift (1,2) = 28 ∧ shift (3,0) = 28 ∧
    reconstruct (2,2) = ((1,2),(3,0)) ∧
    ((1,2),(3,0)) ∈ ties 1563 ∧ ((3,0),(1,2)) ∈ ties 1563 ∧
    (box 1563).card = 15 ∧ (ties 1563).card = 17 ∧
    (ties 1563).card ≤ 3*(box 1563).card := by
  have hb : box 1563 = range 5 ×ˢ range 3 := by
    rw [box,show width 3 1563 = 5 by decide,show width 5 1563 = 3 by decide]
  refine ⟨by decide,by decide,reconstruct_eq (i := 1) (j := 2) (k := 3) (l := 0)
    (by decide) (by decide),?_,?_,?_,?_,tie_count _⟩
  all_goals simp only [ties,pairBox,hb,card_product,card_range]
  all_goals decide

end AC.Small
