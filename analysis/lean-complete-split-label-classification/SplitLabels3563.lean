import A3Closure3560
import HighBridge3558
import EvenA2Closure3560
import EvenB2Closure3560

namespace SplitLabels3563

open PellReduction3558 (SquareTest)

def label (a b : Nat) : Int := (3:Int)^a+(5:Int)^b

/-- The original labels in the original strict range, at exponent level. -/
theorem exponent_classification (a b : Nat) (hs : 32 < label a b) :
    (∃ r : Int, SquareTest (label a b) r) ↔
    b=2 ∧ (a=2 ∨ a=3 ∨ a=6) := by
  constructor
  · rintro ⟨r,hr⟩
    by_cases hsmall : b ≤ 1
    · exact False.elim (LowSlices3560.b_le1_excluded a b r hsmall hs hr)
    · by_cases htwo : b=2
      · subst b
        exact ⟨rfl,(EvenB2Closure3560.b2_iff a hs).mp ⟨r,hr⟩⟩
      · have hb : 3 ≤ b := by omega
        by_cases ha : 8 ≤ a
        · exact False.elim (HighBridge3558.original_high_excluded a b r ha hb hr)
        · have scope : (a=0 ∨ a=1 ∨ a=4 ∨ a=5 ∨ a=7) ∨ a=2 ∨ a=3 ∨ a=6 := by omega
          rcases scope with small|h2|h3|h6
          · exact False.elim (LowSlices3560.small_a_excluded small hs hr)
          · subst a
            exact False.elim (EvenA2Closure3560.a2_after_two b r (by omega) hr)
          · subst a
            exact False.elim (A3Closure3560.a3_after_two b r (by omega) hr)
          · subst a
            exact False.elim (htwo ((LowSlices3560.a6_iff r hs).mp hr).1)
  · rintro ⟨hB,hA|hA|hA⟩ <;> subst b <;> subst a
    · exact ⟨30,by unfold SquareTest label; decide⟩
    · exact ⟨120,by unfold SquareTest label; decide⟩
    · exact ⟨2850,by unfold SquareTest label; decide⟩

/-- Numerical shift classification. The strict bound is part of the statement. -/
theorem value_classification (a b : Nat) (hs : 32 < label a b) :
    (∃ r : Int, SquareTest (label a b) r) ↔
    label a b=34 ∨ label a b=52 ∨ label a b=754 := by
  constructor
  · intro h
    obtain ⟨eb,ea|ea|ea⟩ := (exponent_classification a b hs).mp h
    · subst a
      subst b
      exact Or.inl (by decide)
    · subst a
      subst b
      exact Or.inr (Or.inl (by decide))
    · subst a
      subst b
      exact Or.inr (Or.inr (by decide))
  · rintro (h|h|h) <;> rw [h] <;> unfold SquareTest
    · exact ⟨30,by decide⟩
    · exact ⟨120,by decide⟩
    · exact ⟨2850,by decide⟩

private theorem roots {s r k : Int} (h : 15*(s-4)*(s-32)=k*k) :
    SquareTest s r ↔ r=k ∨ r= -k := by
  unfold SquareTest
  rw [h]
  constructor
  · intro hr
    have hz : (r-k)*(r+k)=0 := by grind
    exact (Int.mul_eq_zero.mp hz).elim (fun hh => Or.inl (by omega)) (fun hh => Or.inr (by omega))
  · rintro (hr|hr) <;> rw [hr] <;> grind

/-- The classification with the exact signed square roots. -/
theorem signed_classification (a b : Nat) (r : Int) (hs : 32 < label a b) :
    SquareTest (label a b) r ↔
      (a=2 ∧ b=2 ∧ (r=30 ∨ r= -30)) ∨
      (a=3 ∧ b=2 ∧ (r=120 ∨ r= -120)) ∨
      (a=6 ∧ b=2 ∧ (r=2850 ∨ r= -2850)) := by
  constructor
  · intro h
    obtain ⟨eb,ea|ea|ea⟩ := (exponent_classification a b hs).mp ⟨r,h⟩
    · subst a
      subst b
      exact Or.inl ⟨rfl,rfl,(roots (s:=34) (k:=30) (by decide)).mp h⟩
    · subst a
      subst b
      exact Or.inr (Or.inl ⟨rfl,rfl,(roots (s:=52) (k:=120) (by decide)).mp h⟩)
    · subst a
      subst b
      exact Or.inr (Or.inr ⟨rfl,rfl,(roots (s:=754) (k:=2850) (by decide)).mp h⟩)
  · rintro (⟨ha,hb,h⟩|⟨ha,hb,h⟩|⟨ha,hb,h⟩)
    · subst a
      subst b
      exact (roots (s:=34) (k:=30) (by decide)).mpr h
    · subst a
      subst b
      exact (roots (s:=52) (k:=120) (by decide)).mpr h
    · subst a
      subst b
      exact (roots (s:=754) (k:=2850) (by decide)).mpr h

/-- Dropping the strict range would admit the false extra label 32. -/
theorem boundary_control :
    label 3 1=32 ∧ SquareTest (label 3 1) 0 ∧ ¬ 32<label 3 1 := by
  unfold SquareTest label
  decide

#print axioms exponent_classification
#print axioms value_classification
#print axioms signed_classification
#print axioms boundary_control

end SplitLabels3563
