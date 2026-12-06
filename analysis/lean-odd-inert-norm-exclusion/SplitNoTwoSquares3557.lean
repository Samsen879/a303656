import OddInertNorm
import NativeSplit3557

namespace SplitNoTwoSquares3557

open NestedSplit3557 SplitReflection3557 OddInertNorm
open SplitLabels3563 (label)
open PellReduction3558 (SquareTest)

def Excluded (s : Int) (j : Nat) : Prop :=
  0<height (orbit j)-s ∧ ¬ TwoSquares (height (orbit j)-s)

theorem mark_excludes {w : InertMark} {s : Int} {j : Nat} (hw : w.Holds s j) :
    Excluded s j :=
  ⟨hw.1,odd_integer_depth (Int.le_of_lt hw.1) w.ordinaryPrime w.inert w.odd hw.2⟩

/-- A common refined progression excludes each of the three classified
    shifts and keeps both full matrix returns and all inherited properties. -/
theorem split_exclusions_on_returns {m : Int} {e k : Nat}
    (hk : 0<k) (he : MatrixReturn m e) (hstep : MatrixReturn m k)
    (forbidden : List Nat) (P : Nat → Prop) (hP : ∀ r, P (e+k*r)) :
    ∃ i h : Nat, 0<h ∧ MatrixReturn m (e+k*i) ∧ MatrixReturn m (k*h) ∧
      (∀ r, MatrixReturn m (e+k*(i+h*r)) ∧ P (e+k*(i+h*r)) ∧
        Excluded 34 (e+k*(i+h*r)) ∧ Excluded 52 (e+k*(i+h*r)) ∧
        Excluded 754 (e+k*(i+h*r))) ∧
      ∀ A B : Nat, 32<label A B → (∃ R : Int, SquareTest (label A B) R) →
        ∀ r, Excluded (label A B) (e+k*(i+h*r)) := by
  obtain ⟨i,h,a,b,c,hh,_,_,_,he',hs',hmarks,hlabels⟩ :=
    all_split_labels_on_returns hk he hstep forbidden P hP
  refine ⟨i,h,hh,he',hs',?_,?_⟩
  · intro r
    obtain ⟨hr,hp,h34,h52,h754⟩ := hmarks r
    exact ⟨hr,hp,mark_excludes h34,mark_excludes h52,mark_excludes h754⟩
  · intro A B h32 hsq r
    obtain ⟨w,_,hw⟩ := hlabels A B h32 hsq
    exact mark_excludes (hw r)

open NativeSplit3557 (base stride BaseLocks matrix_returns actual_six_locks)

/-- The same refinement specialized to the actual #3557 full-return
    progression. The archived locks at 2, 6 and 10 remain on the same subset. -/
theorem archived_split_exclusions :
    ∃ i h : Nat, 0<h ∧ MatrixReturn 30 (base+stride*i) ∧ MatrixReturn 30 (stride*h) ∧
      (∀ r, MatrixReturn 30 (base+stride*(i+h*r)) ∧ BaseLocks (base+stride*(i+h*r)) ∧
        Excluded 34 (base+stride*(i+h*r)) ∧ Excluded 52 (base+stride*(i+h*r)) ∧
        Excluded 754 (base+stride*(i+h*r))) ∧
      ∀ A B : Nat, 32<label A B → (∃ R : Int, SquareTest (label A B) R) →
        ∀ r, Excluded (label A B) (base+stride*(i+h*r)) :=
  split_exclusions_on_returns (by decide : 0<stride) matrix_returns.1 matrix_returns.2
    [47,59,251] BaseLocks (fun r => (actual_six_locks r).2.1)

end SplitNoTwoSquares3557

#print axioms SplitNoTwoSquares3557.mark_excludes
#print axioms SplitNoTwoSquares3557.split_exclusions_on_returns
#print axioms SplitNoTwoSquares3557.archived_split_exclusions
