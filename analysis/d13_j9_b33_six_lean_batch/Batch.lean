import BatchData

namespace D13Block33Batch

open D13Block33 SmallerFactor ClipLedger PartialBatch D13J9

def omittedTiles : List SealedTile :=
  tiles.filter (fun t => t.receipt.clip.key != tile00.receipt.clip.key)

def laneReceipts (ts : List SealedTile) (l : Lane) : List Receipt :=
  (ts.filter (fun t => t.lane == l)).map SealedTile.receipt

def laneClips (ts : List SealedTile) (l : Lane) : List Clip :=
  (laneReceipts ts l).map Receipt.clip

def laneGaps (ts : List SealedTile) (l : Lane) : List Clip :=
  gaps 0 (laneProgression l).count (laneClips ts l)

def coveredTotal (ts : List SealedTile) : Nat :=
  (lanes.map (fun l => spanCount (laneClips ts l))).sum

def remainingTotal (ts : List SealedTile) : Nat :=
  (lanes.map (fun l => spanCount (laneGaps ts l))).sum

set_option maxRecDepth 8192
set_option maxHeartbeats 1000000

theorem stock_size : 2^4073 ≤ modulus ∧ modulus < 2^4074 := by decide +kernel

theorem tile_geometry :
    tiles.length = 7 ∧ (tiles.map (fun t => t.receipt.clip.key)).Nodup ∧
    tiles.all (fun t => decide (t.receipt.clip.hi-t.receipt.clip.lo = 8192^2 ∧
      (laneProgression t.lane).term t.receipt.clip.lo = t.first ∧
      (laneProgression t.lane).term (t.receipt.clip.hi-1) = t.last)) = true := by
  decide +kernel

theorem lane_valid (l : Lane) : Valid 0 (laneProgression l).count (laneClips tiles l) :=
  (check_iff _ _ _).mp (by cases l <;> decide +kernel)

theorem omitted_lane_valid (l : Lane) : Valid 0 (laneProgression l).count (laneClips omittedTiles l) :=
  (check_iff _ _ _).mp (by cases l <;> decide +kernel)

theorem exact_gaps (l : Lane) :
    (laneGaps tiles l).map (fun c => (c.lo, c.hi)) = expectedFullGaps l ∧
    (laneGaps omittedTiles l).map (fun c => (c.lo, c.hi)) = expectedOmittedGaps l := by
  cases l <;> decide +kernel

theorem exact_totals :
    coveredTotal tiles = expectedFullCovered ∧ expectedFullCovered = 469762048 ∧
    remainingTotal tiles = expectedFullRemaining ∧ expectedFullRemaining = 10242067015 ∧
    coveredTotal omittedTiles = expectedOmittedCovered ∧ expectedOmittedCovered = 402653184 ∧
    remainingTotal omittedTiles = expectedOmittedRemaining ∧ expectedOmittedRemaining = 10309175879 ∧
    expectedFullCovered + expectedFullRemaining = publishedTotal ∧
    expectedOmittedCovered + expectedOmittedRemaining = publishedTotal := by
  decide +kernel

theorem all_numeric_units :
    tiles.all (fun t => decide (t.receipt.residue < modulus ∧
      Nat.gcd t.receipt.residue modulus = 1)) = true := by decide +kernel

theorem numeric_folds :
    folded modulus (tiles.map SealedTile.receipt) = expectedFullFold ∧
    Nat.gcd expectedFullFold modulus = 1 ∧
    folded modulus (omittedTiles.map SealedTile.receipt) = expectedOmittedFold ∧
    Nat.gcd expectedOmittedFold modulus = 1 := by decide +kernel

theorem lane_unit (l : Lane) :
    Nat.gcd (folded modulus (laneReceipts tiles l)) modulus = 1 := by
  cases l <;> decide +kernel

theorem no_complete_lane (l : Lane) :
    reportUnit modulus (laneProgression l) (laneReceipts tiles l) = false := by
  cases l <;> decide +kernel

theorem actual_omission (i : Nat) :
    Contains (laneGaps omittedTiles .r2) i ↔
      Contains (laneGaps tiles .r2) i ∨ (67108864 ≤ i ∧ i < 134217728) := by
  have h := omission_gaps_iff
    (left := [carry.receipt.clip]) (right := []) (c := tile00.receipt.clip) (i := i) (lane_valid .r2)
  exact h

theorem unchanged_other_lanes {l : Lane} (hl : l ≠ .r2) :
    laneGaps omittedTiles l = laneGaps tiles l := by
  cases l <;> first | rfl | exact False.elim (hl rfl)

theorem duplicate_actual_rejected :
    check 0 (laneProgression .r2).count (laneClips tiles .r2 ++ [tile00.receipt.clip]) = false := by
  decide +kernel

/-- The supplied numeric residues equal the true modular products on their own lanes. -/
def Faithful : Prop :=
  ∀ l : Lane, Authentic modulus (laneProgression l) (laneReceipts tiles l)

private theorem term_gt_one (l : Lane) (i : Nat) : 1 < (laneProgression l).term i := by
  have hLarge : 1 < (laneProgression l).first := by cases l <;> decide +kernel
  exact Nat.lt_of_lt_of_le hLarge (Nat.le_add_right _ _)

theorem covered_index_excluded (hAuth : Faithful) {l : Lane} {i : Nat}
    (hi : Contains (laneClips tiles l) i) :
    ¬ ((laneProgression l).term i ∣ modulus) := by
  exact fun hDiv => no_factor_at_covered (lane_unit l) (hAuth l) hi (term_gt_one l i) hDiv

/-- Under faithful products, every surviving source candidate has a unique
address in the gaps of the bounded batch. -/
theorem candidate_requires_published_gap {stock : Block → Nat} {N e k x y : Nat}
    (hPair : CandidatePair stock e y x .b33)
    (hExact : e*k = N) (hStock : scale * stock .b31 * stock .b33 ∣ N)
    (hClosed : ClosedPivot (stock .b31)) (hOldUpper : x ≤ hullHi)
    (hGate : (x*y) % 17 ∈ gates17) (h33 : stock .b33 = modulus) (hAuth : Faithful) :
    ∃ l : Lane, ∃ i < (laneProgression l).count,
      x = (laneProgression l).term i ∧
      Contains (laneGaps tiles l) i ∧ y ≤ (row l).cofactorUpper ∧
      ∀ r j, j < (laneProgression r).count → x = (laneProgression r).term j → r = l ∧ j = i := by
  obtain ⟨_, _, _, _, _, _, l, ⟨i, hi, he⟩, hy, _⟩ :=
    remaining_candidate_projection hPair hExact hStock hClosed hOldUpper hGate
  have hDiv : (laneProgression l).term i ∣ modulus := by
    rw [← he, ← h33]
    exact hPair.qStock
  have hGap : Contains (laneGaps tiles l) i :=
    factor_requires_gap (lane_valid l) (lane_unit l) (hAuth l) hi (term_gt_one l i) hDiv
  exact ⟨l, i, hi, he, hGap, hy, fun r j hj hjEq => unique_address hj hi (hjEq.symm.trans he)⟩

end D13Block33Batch

#print axioms PartialBatch.check_iff
#print axioms PartialBatch.interval_bounds
#print axioms PartialBatch.contains_append
#print axioms PartialBatch.gaps_iff
#print axioms PartialBatch.count_partition
#print axioms PartialBatch.omit_valid
#print axioms PartialBatch.omission_gaps_iff
#print axioms PartialBatch.no_factor_at_covered
#print axioms PartialBatch.factor_requires_gap
#print axioms D13Block33Batch.stock_size
#print axioms D13Block33Batch.tile_geometry
#print axioms D13Block33Batch.lane_valid
#print axioms D13Block33Batch.omitted_lane_valid
#print axioms D13Block33Batch.exact_gaps
#print axioms D13Block33Batch.exact_totals
#print axioms D13Block33Batch.all_numeric_units
#print axioms D13Block33Batch.numeric_folds
#print axioms D13Block33Batch.lane_unit
#print axioms D13Block33Batch.no_complete_lane
#print axioms D13Block33Batch.actual_omission
#print axioms D13Block33Batch.unchanged_other_lanes
#print axioms D13Block33Batch.duplicate_actual_rejected
#print axioms D13Block33Batch.covered_index_excluded
#print axioms D13Block33Batch.candidate_requires_published_gap
