module

public import A303656lean.PlusPanel
public import A303656lean.EnergyExample

/-! Positive coefficients, a nonsquare panel, and a lossless submatrix. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Grid AC.Positive

theorem coeff_example :
    b 3 3 = (3/4) * (√3 - 1)^2 + 1/4 ∧ 0 < b 3 3 ∧
    0 < b 2 1 ∧ 0 < b 9 15 ∧ 0 < b 37 1 := by
  refine ⟨?_,b_pos (by decide) (by decide),b_pos (by decide) (by decide),
    b_pos (by decide) (by decide),b_pos (by decide) (by decide)⟩
  have h := b_corner (by decide : Nat.Prime 3) 0 0
  norm_num [schedC] at h
  exact h

theorem E3_example :
    Tplus 9 (multiplicity both) = 64/243 ∧
    Tplus 3 (E1 3) = 4/27 ∧ Tplus 3 (E1 3) ≤ Tplus 9 (E1 3) ∧
    ¬PlusCondition 3 (4/27) := by
  refine ⟨?_,?_,E3_mono (E1_nonneg 3) (by decide : 3 ≤ 9),
    mt plus_implies_equal E2_example.2.2⟩
  · rw [← E3_equal_panel (V := both) (M := 9) (by simp [both,D7,D19])
      (by simp [both,periods7.1,periods7.2,periods19.1,periods19.2]),both_price]
  · rw [E1_eq,← Tplus_congr (fun A ha => jointCut_multiplicity (L := 3) ha),joint3,
      ← E3_equal_panel (V := {p7}) (M := 3) (by simp [D7])
      (by simp [periods7.1,periods7.2]),bill7]

theorem nonSquare31 :
    p31.h ≠ p31.g ∧ 0 < tailBill {p31} ∧
    tailBill {p31} ≤ Tplus 15 (multiplicity {p31}) ∧
    Z (row (cells 15) 5) (multiplicity {p31}) 5 2 1 = 0 := by
  refine ⟨by rw [periods31.1,periods31.2]; decide,?_,E3_panel ?_,?_⟩
  · rw [tailBill_pairs,sum_singleton,sum_singleton]
    exact edge_self_pos _
  · intro p hp
    obtain rfl := mem_singleton.mp hp
    change p31.h.lcm p31.g ≤ 15
    rw [periods31.1,periods31.2]
    decide
  · exact Z_zero (M := 15) (filter_subset ..) _ _ _ _
      (by simp [mem_odds,Nat.odd_iff])

theorem positive_cut_example :
    Beyond (10^7) {large} ∧ 0 < tailBill {large} ∧
    tailBill {large} ≤ Tplus large.grid.D (E1 (10^7)) := by
  refine ⟨actual_tail_nonempty.1,actual_tail_nonempty.2.1,
    (tailBill_mono ?_).trans (E3_cut (10^7) large.grid.D)⟩
  exact singleton_subset_iff.mpr (mem_jointCut.mpr ⟨by decide,le_rfl⟩)

end AC.Small
