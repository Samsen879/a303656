module

public import A303656lean.Same
public import A303656lean.RatioExample

@[expose] public noncomputable section

namespace AC

open Finset Grid AC.Ratio

theorem Ratio.E6_square (M : ℕ) (C : Shape → ℕ → ℝ) :
    scalar M C = ∑ q ∈ heads M, κ (schedC q) * Y4 M q C flat := by
  rw [scalar]
  refine sum_congr rfl fun q hq => ?_
  have h := (mem_heads.mp hq).1
  rw [Y4_eq _ flat_reduced.2.2 h,scalar_pair h]

namespace Small

theorem Y4_example :
    Y4 9 3 (count (multiplicity both)) flat = 16/81 ∧
    (∑ q ∈ heads 9, κ (schedC q) * Y4 9 q (count (multiplicity both)) flat) = 64/243 ∧
    (∀ M, 135 ≤ M → Y4 M 5 (count (multiplicity {p271})) skew' = 4/405) := by
  refine ⟨?_,?_,?_⟩
  · rw [Y4_eq _ flat_reduced.2.2 (by decide)]
    exact E6_example.2.2.1
  · rw [← E6_square]
    exact E6_example.2.1
  · intro M hm
    have hq : 5 ∈ heads M := mem_heads.mpr ⟨by decide,by decide,le_trans (by decide) hm⟩
    have h : ∀ p ∈ ({p271} : Panel), p.grid ∈ band M 5 skew' := by
      intro p hp
      obtain rfl := mem_singleton.mp hp
      rw [mem_band,mem_cells]
      exact ⟨⟨p271.valid,skew'_data.2.2.1.trans_le hm⟩,skew'_data.2.2.2.2.1,skew'_data.1⟩
    rw [Y4_finite skew'_reduced hq,← group_pairs h (fun A B => A.core B 5),
      sum_singleton,sum_singleton,skew_cross.2.2]

theorem Y4_cut :
    Y4 3 3 (native 3) flat = 1/9 ∧ JS 9 9 = 6 := by
  have hq : 3 ∈ heads 3 := mem_heads.mpr (by decide)
  refine ⟨?_,coeff_single_example.2.2.2.2.2.2⟩
  have hm : p7.grid ∈ band 3 3 flat := by
    rw [mem_band,mem_cells]
    exact ⟨⟨p7.valid,D7.le⟩,top7,shape7.1⟩
  have h (A : Grid) (ha : A ∈ band 3 3 flat) : E1 3 A = multiplicity {p7} A := by
    rw [E1_eq,← jointCut_multiplicity (mem_band.mp ha).1,joint3]
  have hw : ∀ p ∈ ({p7} : Panel), p.grid ∈ band 3 3 flat := by simpa using hm
  rw [Y4_native flat_reduced hq,← price719.2.2.2]
  have e := group_pairs hw (fun A B => A.core B 3)
  rw [sum_singleton,sum_singleton] at e
  rw [e]
  exact sum_congr rfl fun A ha => sum_congr rfl fun B hb => by rw [h A ha,h B hb]

end Small

end AC
