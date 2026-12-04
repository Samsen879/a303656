import PellReduction3558

namespace FiniteLehmer3560

open PellReduction3558 (Pair walk)

def mulBeta (d : Int) (xy : Pair) : Pair :=
  (2*xy.1-d*xy.2,xy.1+2*xy.2)

def recStep (c e : Int) (xy : Pair) : Pair := (xy.2,c*xy.2+e*xy.1)

def imag (d : Int) (k : Nat) : Int := (walk (mulBeta d) k (1,0)).2

def oddTerm (c e first3 : Int) (t : Nat) : Int :=
  (walk (recStep c e) t (1,first3)).1

abbrev Checked (d h c e first3 : Int) (indices : List Nat) : Prop :=
  ∀ t : Fin 15,
    imag d (2*t.val+1) = oddTerm c e first3 t.val * h^t.val ∧
    (oddTerm c e first3 t.val = 1 ∨ oddTerm c e first3 t.val = -1 ↔
      2*t.val+1 ∈ indices)

private theorem d14 : Checked 14 2 (-10) (-81) (-1) [1,3] := by decide
private theorem d46 : Checked 46 2 (-42) (-625) (-17) [1] := by decide
private theorem d1 : Checked 1 1 6 (-25) 11 [1] := by decide

/-- This theorem takes the odd-index cutoff and unit term as explicit inputs.
    The number-theoretic implications producing them are separate. -/
theorem classify_bounded_unit {d h c e first3 : Int} {indices : List Nat} {k : Nat}
    (data : Checked d h c e first3 indices)
    (hk : k ≤ 29) (ho : k%2=1)
    (hu : oddTerm c e first3 (k/2) = 1 ∨ oddTerm c e first3 (k/2) = -1) :
    k ∈ indices := by
  let t : Fin 15 := ⟨k/2,by omega⟩
  have h := (data t).2.mp hu
  change 2*(k/2)+1 ∈ indices at h
  have he : 2*(k/2)+1 = k := by omega
  simpa only [he] using h

theorem d14_bounded_unit (k : Nat) (hk : k ≤ 29) (ho : k%2=1)
    (hu : oddTerm (-10) (-81) (-1) (k/2) = 1 ∨ oddTerm (-10) (-81) (-1) (k/2) = -1) :
    k=1 ∨ k=3 := by
  simpa using classify_bounded_unit d14 hk ho hu

theorem d46_bounded_unit (k : Nat) (hk : k ≤ 29) (ho : k%2=1)
    (hu : oddTerm (-42) (-625) (-17) (k/2) = 1 ∨ oddTerm (-42) (-625) (-17) (k/2) = -1) :
    k=1 := by
  simpa using classify_bounded_unit d46 hk ho hu

theorem gaussian_bounded_unit (k : Nat) (hk : k ≤ 29) (ho : k%2=1)
    (hu : oddTerm 6 (-25) 11 (k/2) = 1 ∨ oddTerm 6 (-25) 11 (k/2) = -1) :
    k=1 := by
  simpa using classify_bounded_unit d1 hk ho hu

/-- Replacing the D=14 signed term at index 3 by +1 passes an absolute
    unit test, but fails multiplication by the scale against the exact power. -/
theorem wrong_odd_sign : oddTerm (-10) (-81) 1 1 = 1 ∧
    imag 14 3 = -2 ∧ ¬ Checked 14 2 (-10) (-81) 1 [1,3] := by decide

#print axioms d14
#print axioms d46
#print axioms d1
#print axioms classify_bounded_unit
#print axioms d14_bounded_unit
#print axioms d46_bounded_unit
#print axioms gaussian_bounded_unit
#print axioms wrong_odd_sign

end FiniteLehmer3560
