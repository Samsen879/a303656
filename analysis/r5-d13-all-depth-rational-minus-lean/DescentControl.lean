import Descent

open D13Descent

private theorem nonintegral_from_den {x : Rat} (h : x.den ≠ 1) : ¬ Integral x := by
  rintro ⟨k,eq⟩
  have d := congrArg Rat.den eq
  rw [Rat.den_intCast] at d
  exact h d.symm

theorem control_inputs :
    (0 : Rat) < 2/13 ∧ ((2/13 : Rat)*26 = 4) ∧
    (4 : Int)%2=0 ∧ (1*3 : Int)%2=1 ∧ ¬(13 : Int) ∣ 1*3 ∧
    (13*101 : Int)%2=1 ∧ (13 : Int) ∣ 13*101 := by decide +kernel

-- A=4, S=3. Even the center and P- are integral at a=2/13.
theorem one_output_is_insufficient :
    (center (2/13) 26 1 3).integral ∧
    (pMinus (2/13) 26 1 3).integral ∧
    ¬ (pPlus (2/13) 26 1 3).integral ∧ ¬ Integral ((2 : Rat)/13) := by
  refine ⟨⟨⟨2,by decide +kernel⟩,⟨-3,by decide +kernel⟩⟩,
    ⟨⟨16,by decide +kernel⟩,⟨-28,by decide +kernel⟩⟩,?_ , nonintegral_from_den (by decide +kernel)⟩
  exact fun h => nonintegral_from_den (by decide +kernel) h.1

-- A=4, S=1313, d=13: allowing a 13-factor in S breaks descent.
theorem the_unit_guard_is_essential :
    (pMinus (2/13) 26 13 101).integral ∧
    (pPlus (2/13) 26 13 101).integral ∧ ¬ Integral ((2 : Rat)/13) := by
  exact ⟨⟨⟨444,by decide +kernel⟩,⟨-608,by decide +kernel⟩⟩,
    ⟨⟨492,by decide +kernel⟩,⟨-588,by decide +kernel⟩⟩,nonintegral_from_den (by decide +kernel)⟩

#print axioms one_output_is_insufficient
#print axioms the_unit_guard_is_essential
