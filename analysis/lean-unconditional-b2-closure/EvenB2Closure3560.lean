import D14TwoAdic
import LowSquareClasses

namespace EvenB2Closure3560

open PellReduction3558 (SquareTest)

theorem even_residual_iff {a : Nat} (ha : a%4=2) :
    (∃ v : Int, (3:Int)^a-7=2*(v*v)) ↔ a=2 ∨ a=6 := by
  constructor
  · rintro ⟨v,h⟩
    obtain ⟨t,he,ht⟩ := OrientedNorm14.residual_unit ha h
    rcases (D14TwoAdic.unit_indices t).mp ht with h0|h1
    · exact Or.inl (by omega)
    · exact Or.inr (by omega)
  · rintro (h|h) <;> subst a
    · exact ⟨1,by decide⟩
    · exact ⟨19,by decide⟩

theorem even_b2_iff {a : Nat} (ha : a%2=0) (hs : 32 < (3:Int)^a+25) :
    (∃ r : Int, SquareTest ((3:Int)^a+25) r) ↔ a=2 ∨ a=6 := by
  constructor
  · intro h
    obtain ⟨hm,_,v,_,_,_,hV⟩ := (LowSquareClasses.b2_even_iff ha hs).mp h
    have h' : (3:Int)^a-7=2*(v*v) := by omega
    exact (even_residual_iff hm).mp ⟨v,h'⟩
  · rintro (h|h) <;> subst a
    · exact ⟨30,by unfold SquareTest; decide⟩
    · exact ⟨2850,by unfold SquareTest; decide⟩

/-- Full b=2 classification above the original strict shift bound. -/
theorem b2_iff (a : Nat) (hs : 32 < (3:Int)^a+25) :
    (∃ r : Int, SquareTest ((3:Int)^a+25) r) ↔ a=2 ∨ a=3 ∨ a=6 := by
  constructor
  · intro h
    by_cases ha : a%2=0
    · exact ((even_b2_iff ha hs).mp h).elim Or.inl (fun hx => Or.inr (Or.inr hx))
    · exact Or.inr (Or.inl ((LowSquareClasses.b2_odd_iff (by omega) hs).mp h))
  · rintro (h|h|h) <;> subst a
    · exact ⟨30,by unfold SquareTest; decide⟩
    · exact ⟨120,by unfold SquareTest; decide⟩
    · exact ⟨2850,by unfold SquareTest; decide⟩

theorem exact_signed_controls :
    SquareTest 34 (-30) ∧ SquareTest 52 120 ∧ SquareTest 754 (-2850) ∧
    (¬ ∃ r : Int, SquareTest ((3:Int)^10+25) r) := by
  refine ⟨?_,?_,?_,?_⟩
  · unfold SquareTest
    decide
  · unfold SquareTest
    decide
  · unfold SquareTest
    decide
  · intro h
    have hh := (b2_iff 10 (by decide)).mp h
    omega

#print axioms even_residual_iff
#print axioms even_b2_iff
#print axioms b2_iff
#print axioms exact_signed_controls

end EvenB2Closure3560
