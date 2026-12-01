import Height

open D13Height

/-- A degenerate discriminant and an exact lower-endpoint hit. -/
theorem singleton_control :
    (25+9^2 < 25+13^2 ∧ 25+13^2 ≤ 2*(25+9^2)) ↔ 0+1 ≤ 1 ∧ 1 ≤ 1 := by
  apply exact_height 1 13 13 9 0 13 13 338 0 0 1
  all_goals first | decide | (simp only [SquareFloor, delta] <;> decide)

theorem no_minus_one_drops_endpoint :
    SquareFloor ((338-0)/338) 1 ∧ ¬ 1+1 ≤ 1 := by
  unfold SquareFloor
  decide

theorem wrong_discriminant_root :
    ¬ SquareFloor (delta 13 338) 1 := by
  unfold SquareFloor delta
  decide

#print axioms singleton_control
#print axioms no_minus_one_drops_endpoint
#print axioms wrong_discriminant_root
