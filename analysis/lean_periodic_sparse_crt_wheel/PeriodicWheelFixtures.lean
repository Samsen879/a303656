import PeriodicWheel

namespace PeriodicWheelFixtures

open SparseWheel

def leftTable : List Nat := [1, 2]
def rightTable : List Nat := [1, 4, 6]

private theorem leftCanonical : Canonical 3 leftTable := by
  simp [Canonical, leftTable]

private theorem rightCanonical : Canonical 7 rightTable := by
  simp [Canonical, rightTable]

def normalized : List Nat :=
  join 3 7 5 21 (translate 3 (residue 3 (-1)) leftTable)
    (translate 7 (residue 7 (-1)) rightTable)

private theorem one_period_values : normalized = [2, 5, 14, 0, 9, 12] := by
  have hSorted : sortedScaling 7 5 (translate 7 (residue 7 (-1)) rightTable) = [0, 3, 4] :=
    scaling_eq_of_sorted_perm (by decide +kernel) (by decide +kernel)
  simp only [normalized, join, hSorted]
  decide +kernel

def sample : List Int := periodicJoin 3 7 5 (-1) 45 leftTable rightTable

theorem twice_with_wrapped_row :
    (45+1-(-1) : Int).toNat = 47 ∧
    47 / 21 = 2 ∧ 47 % 21 = 5 ∧
    7 < scale 7 5 2 + rowWidth 3 21 2 ∧
    sample = [1, 4, 13, -1, 8, 11, 22, 25, 34, 20, 29, 32, 43, 41] := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  change ((periodicPrefix 3 7 5 47 (translate 3 (residue 3 (-1)) leftTable)
      (translate 7 (residue 7 (-1)) rightTable)).map
    (fun (i : Nat) => (-1 : Int) + (i : Int))) = _
  rw [periodicPrefix, if_neg (by decide : ¬ 47 ≤ 3*7)]
  change (periodLifts 21 47 normalized).map (fun (i : Nat) => (-1 : Int) + (i : Int)) = _
  rw [one_period_values]
  decide +kernel

theorem seam_control : 20 ∈ sample ∧ 41 ∈ sample ∧ sample.Nodup := by
  refine ⟨by rw [twice_with_wrapped_row.2.2.2.2]; decide,
    by rw [twice_with_wrapped_row.2.2.2.2]; decide, ?_⟩
  exact periodicJoin_nodup (by decide) (by decide) (by decide) leftCanonical rightCanonical
    (by decide) (by decide)

theorem upper_successor :
    residue 3 46 ∈ leftTable ∧ residue 7 46 ∈ rightTable ∧ 46 ∉ sample := by
  refine ⟨by decide, by decide, ?_⟩
  intro h
  have hb := (mem_periodicJoin_iff (lo := -1) (hi := 45) (x := 46)
    (by decide) (by decide) (by decide : 3*5%7 = 1) leftCanonical rightCanonical).mp h
  exact (by decide : ¬ (46 : Int) ≤ 45) hb.2.1

theorem ignoring_period_lifts :
    22 ∈ sample ∧ 22 ∉ normalized.map (fun (i : Nat) => (-1 : Int) + (i : Int)) := by
  rw [twice_with_wrapped_row.2.2.2.2, one_period_values]
  decide +kernel

theorem empty_tail : periodLifts 3 6 [0, 2] = [0, 2, 3, 5] := by
  decide +kernel

end PeriodicWheelFixtures

#print axioms SparseWheel.lifted_address
#print axioms SparseWheel.lifted_lt_width
#print axioms SparseWheel.mem_periodLifts_iff
#print axioms SparseWheel.periodLifts_nodup
#print axioms SparseWheel.mem_periodicPrefix_iff
#print axioms SparseWheel.periodicPrefix_nodup
#print axioms SparseWheel.residue_add_offset
#print axioms SparseWheel.mem_periodicJoin_iff
#print axioms SparseWheel.periodicJoin_nodup
#print axioms PeriodicWheelFixtures.twice_with_wrapped_row
#print axioms PeriodicWheelFixtures.seam_control
#print axioms PeriodicWheelFixtures.upper_successor
#print axioms PeriodicWheelFixtures.ignoring_period_lifts
#print axioms PeriodicWheelFixtures.empty_tail
