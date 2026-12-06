import NativeAnchor

namespace D13Gaussian

theorem positive_layout : Corners 89 1 129 44 45 2 22 1 45 2 4 := by
  constructor <;> decide +kernel

theorem positive_forward :
    ∃ k T L M : Nat, 45 = 3^1*k ∧ 0 < T ∧
      D13Gate19.Equations 1 (3^1) 15 1 1040 44 1 k T L M :=
  witnesses_from_signed_gaussian (n := 1) (upper := 1)
    (by decide) (by decide) (by decide) positive_layout (by decide) (by decide)
    (by decide) (by decide) (by decide)

theorem wrong_phase_layout : Corners 148 110 150 19 129 1 19 3 43 1 0 := by
  constructor <;> decide +kernel

/-- All four Gaussian corner equations and a positive head survive. The nonunit
physical factor prevents the quotient because 3 does not divide 43. -/
theorem wrong_phase_rejected :
    Corners 148 110 150 19 129 1 19 3 43 1 0 ∧
    3 = 1*(1*3) ∧ 129 = (1*3^1)*43 ∧ 13*1*(3*3) < 3^1*43 ∧
    ¬ ∃ k T L M, D13Gate19.Equations 1 3 43 1 52 19 3 k T L M := by
  refine ⟨wrong_phase_layout, by decide, by decide, by decide, ?_⟩
  rintro ⟨k,T,L,M,h⟩
  have hq : k*3 = 43 := h.quotient
  omega

theorem wrong_head_layout : Corners 16 2 18 7 9 1 7 1 9 (-1) 0 := by
  constructor <;> decide +kernel

/-- The signed layout and coprime phase survive, but the required natural
height on this orientation would be negative. -/
theorem wrong_head_rejected :
    Corners 16 2 18 7 9 1 7 1 9 (-1) 0 ∧
    1 % 96 = 1 ∧ 9 = (1*3^1)*3 ∧ signedHeight (-1) 0 = -4 ∧
    ¬ ∃ k T L M, D13Gate19.Equations 1 3 3 1 52 7 1 k T L M := by
  refine ⟨wrong_head_layout, by decide, by decide, by decide, ?_⟩
  rintro ⟨k,T,L,M,h⟩
  have hq : k = 3 := by simpa only [Nat.one_mul, Nat.mul_one] using h.quotient
  have ht : T + 13 = 3*k := h.height
  omega

end D13Gaussian
