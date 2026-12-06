import GaussianUnit5
import LowSquareClasses

namespace A3Closure3560

open PellReduction3558 (SquareTest)

/-- The a=3 slice above the original strict shift bound. -/
theorem a3_iff (b : Nat) (hs : 32<(3:Int)^3+(5:Int)^b) :
    (∃ r : Int, SquareTest ((3:Int)^3+(5:Int)^b) r) ↔ b=2 := by
  constructor
  · rintro ⟨r,h⟩
    obtain ⟨hb,he,v,_,hv⟩ := LowSquareClasses.a3_necessary hs h
    have exp : b-1=2*((b-2)/2)+1 := by omega
    rw [exp] at hv
    have ht := (GaussianUnit5.residual_odd_iff ((b-2)/2)).mp ⟨v,hv⟩
    omega
  · intro h
    subst b
    exact ⟨120,by unfold SquareTest; decide⟩

theorem a3_after_two (b : Nat) (r : Int) (hb : 2 < b) :
    ¬ SquareTest ((3:Int)^3+(5:Int)^b) r := by
  intro h
  have he : (5:Int)^b=125*(5:Int)^(b-3) := by
    calc
      _ = (5:Int)^(3+(b-3)) := congrArg (fun n : Nat => (5:Int)^n) (by omega)
      _ = _ := by rw [Int.pow_add]; rfl
  have hp : 0 < (5:Int)^(b-3) := Int.pow_pos (by decide)
  have hs : 32<(3:Int)^3+(5:Int)^b := by
    change 32<27+(5:Int)^b
    omega
  have hh := (a3_iff b hs).mp ⟨r,h⟩
  omega

theorem slice_controls :
    SquareTest ((3:Int)^3+(5:Int)^2) (-120) ∧
    ¬ SquareTest ((3:Int)^3+(5:Int)^4) 0 := by
  constructor
  · unfold SquareTest
    decide
  · exact a3_after_two 4 0 (by decide)

#print axioms a3_iff
#print axioms a3_after_two
#print axioms slice_controls

end A3Closure3560
