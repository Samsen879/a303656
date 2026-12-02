import ExactFill

namespace SharedCap.GreedyControls

def base : List Row := [⟨5, 0, 3 / 25⟩, ⟨3, 0, 11 / 100⟩, ⟨2, 0, 1 / 10⟩, ⟨0, 0, 1 / 10⟩]

def tied : List Row := [⟨5, 0, 1 / 5⟩, ⟨3, 0, 3 / 20⟩, ⟨3, 0, 1 / 4⟩, ⟨1, 0, 1 / 5⟩]

theorem base_valid : ProfileValid base := by
  intro a ha
  simp only [base, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with rfl | rfl | rfl | rfl <;> decide +kernel

theorem base_sorted : base.Pairwise (fun a b => b.loss ≤ a.loss) := by
  decide +kernel

theorem tied_valid : ProfileValid tied := by
  intro a ha
  simp only [tied, List.mem_cons, List.not_mem_nil, or_false] at ha
  rcases ha with rfl | rfl | rfl | rfl <;> decide +kernel

theorem tied_sorted : tied.Pairwise (fun a b => b.loss ≤ a.loss) := by
  decide +kernel

theorem interior_cutoff :
    (greedy base (13 / 50)).rows.map Row.mass = [3 / 25, 11 / 100, 3 / 100, 0] ∧
      (greedy base (13 / 50)).threshold = 2 ∧ totalLoss (greedy base (13 / 50)).rows = 99 / 100 ∧
      thresholdBound base (13 / 50) 2 = 99 / 100 := by
  decide +kernel

theorem interior_certified (other : List Row) (hp : profile other = profile base)
    (hv : Valid other) (hm : totalMass other ≤ 13 / 50) : totalLoss other ≤ 99 / 100 := by
  have he := greedy_optimal base (13 / 50) base_valid base_sorted (by decide +kernel) other hp hv hm
  rwa [interior_cutoff.2.2.1] at he

theorem above_sum :
    totalCapacity base = 43 / 100 ∧
      (greedy base (1 / 2)).rows.map Row.mass = [3 / 25, 11 / 100, 1 / 10, 1 / 10] ∧
      totalMass (greedy base (1 / 2)).rows = 43 / 100 ∧
      (greedy base (1 / 2)).threshold = 0 ∧ totalLoss (greedy base (1 / 2)).rows = 113 / 100 := by
  decide +kernel

theorem zero_cap :
    (greedy base 0).rows.map Row.mass = [0, 0, 0, 0] ∧
      (greedy base 0).threshold = 5 ∧ totalLoss (greedy base 0).rows = 0 ∧
      thresholdBound base 0 5 = 0 := by
  decide +kernel

theorem tied_cutoff :
    (greedy tied (2 / 5)).rows.map Row.mass = [1 / 5, 3 / 20, 1 / 20, 0] ∧
      (greedy tied (2 / 5)).threshold = 3 ∧ totalLoss (greedy tied (2 / 5)).rows = 8 / 5 := by
  decide +kernel

theorem tied_exact :
    thresholdBound tied (2 / 5) 3 = 8 / 5 := by
  have h := greedy_tight tied (2 / 5) tied_valid tied_sorted (by decide +kernel)
  rw [tied_cutoff.2.1, tied_cutoff.2.2] at h
  exact h.symm

end SharedCap.GreedyControls
