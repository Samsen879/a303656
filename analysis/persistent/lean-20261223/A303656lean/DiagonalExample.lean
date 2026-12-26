module

public import A303656lean.Diagonal
public import A303656lean.PlusExample

/-! Real square cells of size 3, 9 and 405. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Grid Energy

set_option maxRecDepth 8000 in
def p811 : IP := ⟨811,by decide⟩

theorem order405 {x : ZMod 811} (h : x^405 = 1)
    (h3 : x^135 ≠ 1) (h5 : x^81 ≠ 1) : orderOf x = 405 := by
  refine orderOf_eq_of_pow_and_pow_div_prime h (fun p hp hd => ?_)
  rw [show 405 = 5 * 3^4 by decide] at hd
  rcases hp.dvd_mul.mp hd with h|h
  · obtain rfl := (Nat.prime_dvd_prime_iff_eq hp (by decide : Nat.Prime 5)).mp h
    exact h5
  · obtain rfl := (Nat.prime_dvd_prime_iff_eq hp (by decide : Nat.Prime 3)).mp
      (hp.dvd_of_dvd_pow h)
    exact h3

set_option maxRecDepth 8000 in
set_option maxHeartbeats 800000 in
theorem square811 : p811.grid = square35 4 := by
  apply Grid.ext
  · change orderOf (9 : ZMod 811) = 405
    exact order405 (by decide) (by decide) (by decide)
  · change orderOf (25 : ZMod 811) = 405
    exact order405 (by decide) (by decide) (by decide)

theorem E7_example :
    p811 ∈ nativeCell 3 (square35 4) ∧
    multiplicity {p811} (square35 4) = 1 ∧
    selfCost (square35 4) (multiplicity {p811}) < 11/250 ∧
    multiplicity {p811} (square35 4) <
      √((11/250 : ℝ) * ((5 * 3^4 : ℕ) : ℝ) * 5 / (κ (schedC 5) * I 3)) := by
  have h : multiplicity {p811} (square35 4) = 1 := by
    simp [multiplicity,agreeCell,filter_singleton,square811]
  have t : selfCost (square35 4) (multiplicity {p811}) < 11/250 := by
    obtain ⟨_,ht,hm,hp,hr⟩ := square35_data (by decide : 0 < 4)
    rw [selfCost,ht,hm,hp,hr,h,threeI]
    norm_num [κ,schedC]
  exact ⟨mem_nativeCell.mpr ⟨by decide,square811⟩,h,t,
    square35_lt (by decide) (multiplicity_nonneg _ _) t⟩

theorem E5_example :
    (∑ A ∈ cells 9, selfCost A (multiplicity both)) ≤ 64/243 ∧
    0 < ∑ A ∈ cells 9, selfCost A (multiplicity both) := by
  constructor
  · exact (E5_finite _ (multiplicity_nonneg both)).trans_eq
      (strict719.2.2.2.2.1.symm.trans both_price)
  · have h : multiplicity both p7.grid = 1 := by
      have e : p19.grid ≠ p7.grid := by rw [square7,sq19]; decide
      simp [multiplicity,agreeCell,both,filter_insert,filter_singleton,e]
    have hm : p7.grid ∈ cells 9 := mem_cells.mpr ⟨p7.valid,by rw [D7]; decide⟩
    have eq (A : Grid) : selfCost A (multiplicity both) =
        multiplicity both A * multiplicity both A * A.edge A := (self_cell ..).symm
    refine sum_pos' ?_ ⟨_,hm,?_⟩
    · intro A _
      rw [eq]
      exact mul_nonneg (mul_self_nonneg _) (edge_nonneg ..)
    · rw [eq,h,one_mul,one_mul]
      exact edge_self_pos _

end AC.Small
