module

public import A303656lean.Remainder
public import A303656lean.DiagonalExample

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset AC.Positive

theorem E8_example :
    Disjoint ({p7} : Panel) {p19} ∧
    Tplus 9 (multiplicity {p7}) = 4/27 ∧ Tplus 9 (multiplicity {p19}) = 4/243 ∧
    tailBill both ≤ 4/27 + 2 * √(4/27 * (4/243 : ℝ)) + 4/243 ∧
    4/27 + 2 * √(4/27 * (4/243 : ℝ)) + 4/243 = tailBill both ∧
    0 < (E1 3 - multiplicity {p7}) p19.grid := by
  have hd : Disjoint ({p7} : Panel) {p19} := by simp [ne719]
  have hu : ∀ p ∈ ({p7} : Panel), p.grid.D ≤ 9 := by simp [D7]
  have hv : ∀ p ∈ ({p19} : Panel), p.grid.D ≤ 9 := by simp [D19]
  have h₁ := (E3_equal_panel hu (by simp [periods7.1,periods7.2])).symm.trans bill7
  have h₂ := (E3_equal_panel hv (by simp [periods19.1,periods19.2])).symm.trans bill19
  refine ⟨hd,h₁,h₂,?_,?_,?_⟩
  · have h := E8_panels hd (M := 9) (by simp [D7,D19]) bill7.le h₁.le h₂.le
    simpa only [singleton_union,both] using h
  · rw [both_price,show (4/27:ℝ) * (4/243) = (4/81:ℝ)^2 by norm_num,
      Real.sqrt_sq (by norm_num)]
    norm_num
  · have h : p7.grid ≠ p19.grid := by rw [square7,sq19]; decide
    have hm : p19 ∈ nativeCell 3 p19.grid := mem_nativeCell.mpr ⟨by decide,rfl⟩
    have hh := card_pos.mpr (show (nativeCell 3 p19.grid).Nonempty from ⟨p19,hm⟩)
    simp [E1_eq,multiplicity,agreeCell,h,filter_singleton,nativeCount,hh]

end AC.Small
