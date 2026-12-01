import D13

open OriginalD13

-- Small exact 3-power control, outside the published ordinary-height band.
theorem original_control :
    2*norm (-223) (-13709) = 390321727 - 3^15 ∧
    2*norm 167 (-13969) = 390321727 - 3^3 ∧
    2*norm 12739 5734 = 390321727 + 3^3 ∧
    2*norm 13129 5474 = 390321727 + 3^15 ∧
    26*390321727 = 169*(130 : Int)^2+55188^2+169*6481^2+1107^2 := by
  exact original_identity 130 55188 6481 1107 (3^15) (3^3) (-223) (-13709) 390321727
    (by decide) (by decide) (by decide) (by decide) (by decide)

-- A second original point has the same B,C,d,e. Its normalized factor s
-- moves by 13*20, but the trace difference is 8 modulo 13.
theorem sharp_digit_control :
    2*(3510 : Int)*2044 = (3^15 : Int) - 3^3 ∧
    (26 : Int)*(-11425) = xNumerator 3510 2044 6481 1107 ∧
    (26 : Int)*(-6241) = yNumerator 3510 2044 6481 1107 ∧
    (353310319 : Int) = 3^15+2*norm (-11425) (-6241) ∧
    (13 : Int) ∣ (270-10) ∧
    ¬ (13 : Int) ∣ (353310319-390321727) := by decide

theorem flipped_orientation_fails :
    ¬ ((26 : Int) ∣ 2*55188+3*1107-13*(-2*130+3*6481)) := by decide

#print axioms original_control
#print axioms sharp_digit_control
#print axioms flipped_orientation_fails
