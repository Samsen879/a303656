import SparseWheel

namespace WheelFixtures

open SparseWheel

def rightTable : List Nat := [0, 1, 2, 4, 6]

private theorem sortedToy : sortedScaling 7 5 rightTable = [0, 2, 3, 5, 6] :=
  scaling_eq_of_sorted_perm (by decide +kernel) (by decide +kernel)

private theorem sortedTranslated :
    sortedScaling 7 5 (translate 7 8 rightTable) = [0, 1, 2, 4, 5] :=
  scaling_eq_of_sorted_perm (by decide +kernel) (by decide +kernel)

theorem one_wrap :
    scale 7 5 1 + rowWidth 3 14 1 > 7 ∧
    join 3 7 5 14 [1] rightTable = [1, 4, 7, 13] := by
  simp only [join, sortedToy]
  decide +kernel

theorem nonwrap :
    scale 7 5 2 + rowWidth 3 11 2 ≤ 7 ∧
    join 3 7 5 11 [2] rightTable = [2, 8] := by
  simp only [join, sortedToy]
  decide +kernel

theorem inclusive_control :
    inclusiveJoin 3 7 5 8 13 [1, 2] rightTable = [13, 8, 11] ∧
    inclusiveJoin 3 7 5 8 12 [1, 2] rightTable = [8, 11] := by
  simp only [inclusiveJoin, join, sortedTranslated]
  decide +kernel

theorem duplicate_input_control :
    ¬ (join 3 7 5 14 [1, 1] rightTable).Nodup := by
  simp only [join, sortedToy]
  decide +kernel

end WheelFixtures
