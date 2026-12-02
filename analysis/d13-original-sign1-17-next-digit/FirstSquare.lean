import Marked17

namespace D13DigitLift

open D13Eligibility

set_option maxRecDepth 6500
set_option maxHeartbeats 5000000

def Square289 (n : Nat) : Prop := ∃ x, (x*x)%289=n%289

/-- A checked first-digit lift table for each nonzero base square root.
The outer input is a root and the next output digit, not a native index. -/
private theorem checked_square_digits :
    (List.range 17).all (fun r =>
      (List.range 17).all (fun j =>
        decide (r ≠ 0 → (List.range 17).any (fun d =>
          ((r+17*d)*(r+17*d))%289 == (r*r)%17+17*j) = true))) = true := by
  decide +kernel

private theorem lift_positive_square {n : Nat}
    (nonzero : n%17 ≠ 0) (square : square17 (n%17)=true) : Square289 n := by
  obtain ⟨r,hr,hs⟩ := List.any_eq_true.mp square
  have hSquare : (r*r)%17=n%17 := beq_iff_eq.mp hs
  have hr0 : r≠0 := by
    intro hz
    subst r
    exact nonzero hSquare.symm
  let j := (n%289)/17
  have hJ : j<17 := Nat.div_lt_of_lt_mul (Nat.mod_lt n (by decide : 0<289))
  have hRow := List.all_eq_true.mp checked_square_digits r hr
  have hd := of_decide_eq_true
    (List.all_eq_true.mp hRow j (List.mem_range.mpr hJ)) hr0
  obtain ⟨d,_,hD⟩ := List.any_eq_true.mp hd
  refine ⟨r+17*d,(beq_iff_eq.mp hD).trans ?_⟩
  have h := Nat.mod_add_div (n%289) 17
  rw [Nat.mod_mod_of_dvd n (by decide : 17∣289)] at h
  exact hSquare ▸ h

/-- A nonzero square mod 17 accepts every next digit. A zero read
admits only zero mod 17². -/
theorem square289_iff (n : Nat) :
    Square289 n ↔
      (n%17=0 ∧ n%289=0) ∨ (n%17≠0 ∧ square17 (n%17)=true) := by
  constructor
  · rintro ⟨x,hx⟩
    have hm := congrArg (·%17) hx
    change (((x*x)%289)%17)=((n%289)%17) at hm
    simp only [Nat.mod_mod_of_dvd _ (by decide : 17∣289)] at hm
    by_cases hn : n%17=0
    · have hD := seventeen_dvd_of_square_zero (hm.trans hn)
      have hSq : 289∣x*x := Nat.mul_dvd_mul hD hD
      exact Or.inl ⟨hn,hx.symm.trans (Nat.mod_eq_zero_of_dvd hSq)⟩
    · refine Or.inr ⟨hn,List.any_eq_true.mpr ?_⟩
      refine ⟨x%17,List.mem_range.mpr (Nat.mod_lt _ (by decide)),?_⟩
      exact beq_iff_eq.mpr ((Nat.mul_mod x x 17).symm.trans hm)
  · rintro (⟨_,hz⟩ | ⟨hn,hs⟩)
    · exact ⟨0,hz.symm⟩
    · exact lift_positive_square hn hs

/-- The high digit is uniquely fixed for the zero reads at the native mark
two. The nonzero rows use the ordinary square lift theorem. -/
def lowerNumerator (a : Nat) : Nat := 60*a*a+157

def simpleUnits : List Nat := [1,5,8,9,12,16]

def TwiceDigits (a : Nat) : Prop :=
  a%17 ∈ simpleUnits ∨ a%289=133 ∨ a%289=156

private theorem lower_numerator_mod (a m : Nat) :
    (lowerNumerator a)%m=(lowerNumerator (a%m))%m := by
  have hMul : (60*a*a)%m=(60*(a%m)*(a%m))%m := by
    calc
      (60*a*a)%m=(60*a*(a%m))%m := (Nat.mul_mod_mod _ _ _).symm
      _ = ((a%m*60)*a)%m := by ac_rfl
      _ = ((a%m*60)*(a%m))%m := (Nat.mul_mod_mod _ _ _).symm
      _ = _ := by rw [Nat.mul_comm (a%m) 60]
  unfold lowerNumerator
  rw [Nat.add_mod (60*a*a) 157 m,Nat.add_mod (60*(a%m)*(a%m)) 157 m,hMul]

private theorem base_rows :
    (List.range 17).all (fun r => decide (r≠0 →
      (((lowerNumerator r)%17≠0 ∧ square17 ((lowerNumerator r)%17)=true)
      ↔ r ∈ simpleUnits))) = true := by
  decide +kernel

private theorem zero_rows :
    (List.range 289).all (fun r => decide (
      (lowerNumerator r)%289=0 ↔ r=133 ∨ r=156)) = true := by
  decide +kernel

/-- Exact first extra digit condition for the mark-two lower numerator. -/
theorem twice_lower_lift_criterion {a : Nat} (unit : a%17≠0) :
    Square289 (lowerNumerator a) ↔ TwiceDigits a := by
  have base :=
    of_decide_eq_true
      (List.all_eq_true.mp base_rows _ (List.mem_range.mpr (Nat.mod_lt a (by decide)))) unit
  have next :=
    of_decide_eq_true
      (List.all_eq_true.mp zero_rows _ (List.mem_range.mpr (Nat.mod_lt a (by decide))))
  rw [← lower_numerator_mod a 17] at base
  rw [← lower_numerator_mod a 289] at next
  rw [square289_iff]
  unfold TwiceDigits
  constructor
  · rintro (⟨_,hz⟩ | hs)
    · exact Or.inr (next.mp hz)
    · exact Or.inl (base.mp hs)
  · rintro (hs | hz)
    · exact Or.inr (base.mpr hs)
    · have h := next.mpr hz
      have hm := congrArg (·%17) h
      change (((lowerNumerator a)%289)%17)=0%17 at hm
      rw [Nat.mod_mod_of_dvd _ (by decide : 17∣289)] at hm
      exact Or.inl ⟨hm,h⟩

end D13DigitLift
