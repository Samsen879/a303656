module

public import A303656lean.EqualRatio
public import A303656lean.ShapeExample

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset AC.Ratio

theorem E6_example :
    Acoef 9 3 (count (multiplicity both)) 1 = 4/9 ∧
    scalar 9 (count (multiplicity both)) = 64/243 ∧
    pairCost 9 3 (count (multiplicity both)) flat flat = 16/81 ∧
    (∑ q ∈ heads 9, κ (schedC q) *
      ∑ s ∈ shapes 9, ∑ t ∈ shapes 9, pairCost 9 q (count (multiplicity both)) s t) = 64/243 := by
  have h : ∀ p ∈ both, p.grid.D ≤ 9 := by simp [both,D7,D19]
  have hs : ∀ p ∈ both, p.h = p.g := by simp [both,periods7.1,periods7.2,periods19.1,periods19.2]
  have hb : 1 ∈ rests 9 3 := mem_filter.mpr
    ⟨mem_lows.mpr (by decide),show Ratio.largest 1 < 3 by simp [Ratio.largest]⟩
  have hq : 3 ∈ heads 9 := mem_heads.mpr (by decide)
  have hw := Y2_example.2.2.2.2
  refine ⟨?_,(E6_panel h hs).trans both_price,?_,?_⟩
  · rw [W_flat (mem_heads.mp hq).1 hb] at hw
    simpa using hw
  · have hm : ∀ p ∈ both, p.grid ∈ band 9 3 flat :=
      fun p hp => (mem_filter.mp (layer719 p hp)).1
    rw [pairCost_eq flat_reduced flat_reduced hq,← group_pairs hm (fun A B => A.core B 3)]
    have e := bill3 (Subset.refl both) (by simp [both])
    rw [both_price,round_E4,round3 (Subset.refl both)] at e
    linarith
  · rw [← cellBill_shapes,← group_cells h,both_price]

end AC.Small
