module

public import A303656lean.ThreeProportion

@[expose] public noncomputable section

namespace AC.Small

open Local

theorem three_safe_examples :
    (∀ b, 0 < threeBeta 5 1 1 b) ∧ mass3 5 1 1 = 4/3 ∧
    (∀ b, 0 < threeBeta 5 3 0 b) ∧ mass3 5 3 0 = 4/3 := by
  obtain ⟨h,e⟩ := L2_three_safe (A := 1) (j := 1) (by decide : 1 ≤ 5)
    (Or.inr (by decide))
  exact ⟨h,e,L2_three_safe (by decide) (Or.inl (by decide))⟩

theorem three_deep :
    badFraction3 4 25 0 = 20/27 ∧ mass3 4 25 0 = 1/3 ∧
    threeBeta 4 25 0 0 = 0 ∧ 0 < threeBeta 4 25 0 1 ∧
    0 < threeBeta 4 25 0 4 ∧ threeBeta 4 25 0 10 = 0 := by
  have h := L2_three (A := 25) (j := 0) (by decide : 1 ≤ 4) (by decide)
  have he : (power5 0 1 : ZMod (3^4)) = ((25:ℤ) : ZMod (3^4)) := by decide
  refine ⟨by rw [h.2.1]; norm_num,h.2.2.2,
    (three_point he 0).mpr ⟨0,by decide,by decide,by decide⟩,?_,?_,
    (three_point he 10).mpr ⟨2,by decide,by decide,by decide⟩⟩
  · rw [threeBeta,Int.cast_sub,he,sub_self]
    exact beta_zero_residue
  · exact beta_even (p := 3) (t := 2) (a := 25 - power5 0 4)
      (by decide) (by decide) (by decide) _

theorem three_first :
    badFraction3 1 1 0 = 0 ∧ mass3 1 1 0 = 1/3 ∧
    0 < threeBeta 1 1 0 1 ∧ threeBeta 2 1 0 1 = 0 := by
  have h := L2_three (A := 1) (j := 0) (by decide : 1 ≤ 1) (by decide)
  refine ⟨by rw [h.2.1]; norm_num,h.2.2.2,beta_prime (p := 3) _,?_⟩
  rw [threeBeta,beta_inert (by decide : 3 % 4 = 3)]
  exact ⟨1,by decide,by decide,by decide⟩

end AC.Small
