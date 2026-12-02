import ClippedFourth

namespace ClippedFourth.Controls

def mixed : List Rat := [3 / 2, 1 / 2]
def single : List Rat := [3 / 2]
def zeros : List Rat := [0, 0]
def cap : Rat := 3 / 2

/-- The tuple gives A, D3, R4, Y, and the two upper bounds in that order. -/
def row (xs : List Rat) (B : Rat) : Rat × Rat × Rat × Rat × Rat × Rat :=
  (A xs, D3 xs, R4 xs, Y xs B, R4 xs + B * D3 xs, D3 xs + R4 xs / B)

theorem mixed_nonnegative : Nonnegative mixed := by
  intro x hx
  simp only [mixed, List.mem_cons, List.not_mem_nil, or_false] at hx
  rcases hx with rfl | rfl <;> decide +kernel

theorem mixed_certificate : 0 < Y mixed cap ∧ 0 ≤ R4 mixed ∧
    Y mixed cap ^ 4 ≤ R4 mixed + cap * D3 mixed ∧
    A mixed ^ 3 ≤ D3 mixed + R4 mixed / cap := by
  have hB : 0 < cap := by decide +kernel
  have ht : cap < A mixed := by decide +kernel
  exact ⟨(positive_iff mixed hB).mpr (by decide +kernel), residual_nonneg mixed mixed_nonnegative,
    clipped_fourth_le mixed mixed_nonnegative hB, tail_cube_le mixed mixed_nonnegative hB ht⟩

theorem mixed_values : row mixed cap = (2, 7 / 2, 87 / 8, 3 / 2, 129 / 8, 43 / 4) ∧
    A mixed ^ 3 = 8 ∧ Y mixed cap ^ 4 = 81 / 16 := by
  decide +kernel

theorem mixed_unclipped : row mixed (5 / 2) =
    (2, 7 / 2, 87 / 8, 2, 157 / 8, 157 / 20) := by
  decide +kernel

theorem single_at_boundary : row single cap = (3 / 2, 27 / 8, 0, 3 / 2, 81 / 16, 27 / 8) := by
  decide +kernel

theorem single_in_tail : 1 < A single ∧ A single ^ 3 = D3 single + R4 single / 1 := by
  decide +kernel

theorem zero_values : row zeros cap = (0, 0, 0, 0, 0, 0) ∧ row [] cap = (0, 0, 0, 0, 0, 0) := by
  decide +kernel

theorem half_diagonal_countercontrol :
    R4 single + (1 / 2) * (cap * D3 single) = 81 / 32 ∧
      Y single cap ^ 4 = 81 / 16 ∧
      R4 single + (1 / 2) * (cap * D3 single) < Y single cap ^ 4 := by
  decide +kernel

end ClippedFourth.Controls
