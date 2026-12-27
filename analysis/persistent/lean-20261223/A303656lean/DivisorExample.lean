module

public import A303656lean.CorrTail
public import A303656lean.RomanoffExample

/-! Finite checks for the nonunit period and for both sides of the
exponential cutoff in the empirical divisor tail. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Corr Limit Window Local Romanoff Real

theorem row120 :
    axis 120 5 = 2 ∧ (¬120 ∣ gap ((0,1),0,0)) ∧
    ((range 9).filter fun j => 120 ∣ gap ((0,1),0,j)).card = 4 ∧
    ((range 9).filter fun j => 120 ∣ gap ((0,1),0,j)).card ≤ 9 / axis 120 5 + 1 ∧
    mean (pairBox 7813) (fun z => bit (120 ∣ gap z)) ≤ 3/4 := by
  have hw : width 5 7813 = 4 := by decide
  have h := congruence_mean (X := 7813) (d := 120) (by omega) (by decide)
  rw [periods120.2,hw] at h
  exact ⟨periods120.2,by decide,by decide,row_card (by decide) _ _ _,h.trans (by norm_num)⟩

theorem split30 :
    gap ((3,1),0,0) = 30 ∧ tailMass 2 30 = 3/5 ∧
    3 ∈ middle 2 4 ∧ 5 ∈ middle 2 4 ∧ 15 ∉ middle 2 4 ∧
    1/15 ≤ largeErr 4 ∧
    0 < mean (pairBox 7813) (fun z => tailMass 2 (gap z)) ∧
    mean (pairBox 7813) (fun z => tailMass 2 (gap z)) ≤
      leftover 2 + (1 + √(4:ℝ)) / 4 + largeErr 4 := by
  have hw : width 5 7813 = 4 := by decide
  have hp : 0 < width 5 7813 := by omega
  have h₀ : gap ((3,1),0,0) = 30 := by decide
  have h₁ : tailMass 2 30 = 3/5 := by
    rw [tailMass,show tailDiv 2 30 = {3,5,15} by decide]
    norm_num
  have hs : √((4:ℕ):ℝ) = 2 := by
    rw [sqrt_eq_iff_eq_sq (by positivity) (by norm_num)]
    norm_num
  have he : 5 < exp (√((4:ℕ):ℝ)) ∧ exp (√((4:ℕ):ℝ)) < 15 := by
    rw [hs,show (2:ℝ) = 1+1 by norm_num,exp_add]
    constructor <;> nlinarith [exp_one_gt_d9,exp_one_lt_three,exp_pos 1]
  have h₅ : 5 ≤ ⌊exp (√((4:ℕ):ℝ))⌋₊ := Nat.le_floor (by simpa using he.1.le)
  have ht : 15 ∉ middle 2 4 := fun h => he.2.not_ge (by
    simpa using (Nat.le_floor_iff (exp_pos _).le).mp (mem_Icc.mp h).2)
  refine ⟨h₀,h₁,mem_Icc.mpr ⟨by decide,(by decide : 3 ≤ 5).trans h₅⟩,
    mem_Icc.mpr ⟨by decide,h₅⟩,ht,?_,?_,?_⟩
  · have h := large_divisors hp (by decide : 30 ≤ 2*7813) {15} (by decide) (by
      intro d hd
      rw [mem_singleton.mp hd,hw]
      simpa using he.2)
    rw [hw,sum_singleton,Nat.cast_ofNat] at h
    exact h
  · refine div_pos ?_ (Nat.cast_pos.mpr (pairBox_pos hp))
    have hz : ((3,1),(0,0)) ∈ pairBox 7813 := by
      simp only [pairBox,box,mem_product,mem_range]
      decide
    refine lt_of_lt_of_le ?_ (single_le_sum (f := fun z => tailMass 2 (gap z))
      (fun _ _ => tailMass_nn ..) hz)
    rw [h₀,h₁]
    norm_num
  simpa only [hw,Nat.cast_ofNat] using tail_bound hp 2

end AC.Small
