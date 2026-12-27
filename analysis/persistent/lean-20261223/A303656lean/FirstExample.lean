module

public import A303656lean.WindowFirst
public import A303656lean.WeightExample

/-! Small exact cases for Lane V, including a nonunit base, the two
ends of the window, an origin, and a nonempty strip. -/

@[expose] public noncomputable section

namespace AC.Small

open Limit Local Window Disk Finset

theorem disk9 :
    (points 9).card = 29 ∧ (coset 3 (0,0) 9).card = 5 ∧
    countTo 3 1 5 = 8 ∧ countTo 3 0 0 = 1 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · change (∑ m ∈ range 6, (r2 m:ℝ) * bit ((m:ZMod 3)=1)) = 8
    norm_num [sum_range_succ,bit,show r2 4 = 4 by decide,W_values.2.1,
      show (4:ZMod 3) = 1 by decide,show (5:ZMod 3) ≠ 1 by decide,
      show (3:ZMod 3) ≠ 1 by decide,show (2:ZMod 3) ≠ 1 by decide]
    rw [ite_eq_left (by decide)]
    norm_num
  change (∑ m ∈ range 1, (r2 m:ℝ) * bit ((m:ZMod 3)=0)) = 1
  simp [W_values.1,bit]

theorem rect125 :
    (box 125).card = 3 ∧ (strip 125).card = 21 ∧
    (∀ n ∈ Icc 125 250, box 125 ⊆ domain n ∧ domain n ⊆ frame 125) ∧
    powerAt 3 3 0 = 0 ∧ (3:ZMod 3)^0 ≠ 0 := by
  refine ⟨?_,?_,fun _ h => domain_bounds h,?_,by decide⟩
  · rw [box_card]; decide
  · have h := frame_card 125
    rw [box_card,frame,card_product,card_range,card_range,
      show width 3 125 = 3 by decide,show width 5 125 = 1 by decide] at h
    omega
  have he : axis 3 3 = 1 := by
    have h := axis_pow Nat.prime_three (by decide : 1 ≠ (0:ℕ)) 3
    rw [pow_one] at h
    rw [h,termPeriod,ite_eq_left (dvd_refl _)]
  have hh := powerAt_congr 3 3 (i := 0) (j := 3) (by change 0 ≡ 3 [MOD axis 3 3]; rw [he]; decide)
  rw [hh,powerAt_eventual _ _ _ (by decide)]
  decide

theorem first_three :
    move 4 3 = 0 ∧ move 4 4 = 1 ∧
    empirical (progression W 3 0) 2 = 2 ∧
    empirical (progression W 3 1) 2 = 5/4 ∧
    empirical (progression W 3 2) 2 = 1/2 ∧ FirstAt W 3 := by
  have h₄ : W 4 = 5/2 := by
    rw [W,show totalR 4 = 5 by decide,show (domain 4).card = 2 by decide]
    norm_num
  refine ⟨by simp [move],by simp [move,W_values.1],?_,?_,?_,Window.first 3⟩
  change empirical (fun n => W n * bit ((n:ZMod 3)=0)) 2 = 2
  rotate_left
  change empirical (fun n => W n * bit ((n:ZMod 3)=1)) 2 = 5/4
  rotate_left
  change empirical (fun n => W n * bit ((n:ZMod 3)=2)) 2 = 1/2
  all_goals
    rw [empirical,show Icc (2:ℕ) (2*2) = {2,3,4} by decide]
    norm_num [progression,bit,W_values.2.2.1,W_values.2.2.2.1,h₄,
      show (4:ZMod 3) = 1 by decide,show (3:ZMod 3) = 0 by decide,
      show (2:ZMod 3) ≠ 0 by decide,show (2:ZMod 3) ≠ 1 by decide,
      show (0:ZMod 3) ≠ 2 by decide,show (1:ZMod 3) ≠ 2 by decide]
    repeat first | rw [ite_eq_left (by decide)] | rw [ite_eq_right (by decide)]
    norm_num

end AC.Small
