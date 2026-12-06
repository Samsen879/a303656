import Batch
import BatchJoin
import RoundData

namespace D13Block33Round24

open D13Block33 D13Block33Batch SmallerFactor ClipLedger PartialBatch

def full : List SealedTile := tiles ++ delta
def omitted : List SealedTile := tiles ++ delta.drop 1

def seam : Lane → Nat
  | .r2 => 134217728
  | .r3 | .r14 => 0
  | _ => 67108864

private theorem lane_receipts_append (xs ys : List SealedTile) (l : Lane) :
    laneReceipts (xs ++ ys) l = laneReceipts xs l ++ laneReceipts ys l := by
  simp only [laneReceipts, List.filter_append, List.map_append]

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000

theorem native_geometry :
    delta.length = 24 ∧ full.length = 31 ∧
    (full.map (fun t => t.receipt.clip.key)).Nodup ∧
    delta.all (fun t => decide (t.receipt.clip.hi-t.receipt.clip.lo = 8192^2 ∧
      (laneProgression t.lane).term t.receipt.clip.lo = t.first ∧
      (laneProgression t.lane).term (t.receipt.clip.hi-1) = t.last)) = true := by
  decide +kernel

theorem omission_identity :
    delta.head? = some new00 ∧ new00.lane = .r3 ∧
    new00.receipt.clip.key = (2, 0) ∧
    (new00.receipt.clip.lo, new00.receipt.clip.hi) = (0, 67108864) ∧
    omitted.length = 30 := by
  refine ⟨rfl, ?_⟩
  decide +kernel

theorem carry_valid (l : Lane) : Valid 0 (seam l) (laneClips tiles l) :=
  (check_iff _ _ _).mp (by cases l <;> decide +kernel)

theorem delta_valid (l : Lane) : Valid (seam l) (laneProgression l).count (laneClips delta l) :=
  (check_iff _ _ _).mp (by cases l <;> decide +kernel)

theorem full_valid (l : Lane) : Valid 0 (laneProgression l).count (laneClips full l) := by
  simp only [full, laneClips, lane_receipts_append, List.map_append]
  exact valid_append (carry_valid l) (delta_valid l)

theorem omitted_valid (l : Lane) : Valid 0 (laneProgression l).count (laneClips omitted l) :=
  (check_iff _ _ _).mp (by cases l <;> decide +kernel)

private def endpoints (cs : List Clip) : List (Nat × Nat) :=
  cs.map (fun c => (c.lo, c.hi))

theorem exact_intervals (l : Lane) :
    endpoints (laneGaps full l) = D13Block33Round24.expectedFullGaps l ∧
    endpoints (laneGaps omitted l) = expectedOmittedGaps l ∧
    endpoints (gaps 0 (laneProgression l).count (laneGaps full l)) = expectedFullCoverage l ∧
    endpoints (gaps 0 (laneProgression l).count (laneGaps omitted l)) = expectedOmittedCoverage l := by
  cases l <;> decide +kernel

theorem exact_totals :
    coveredTotal full = 2080374784 ∧ expectedFullCovered = 2080374784 ∧
    remainingTotal full = 8631454279 ∧ expectedFullRemaining = 8631454279 ∧
    coveredTotal omitted = 2013265920 ∧ expectedOmittedCovered = 2013265920 ∧
    remainingTotal omitted = 8698563143 ∧ expectedOmittedRemaining = 8698563143 ∧
    coveredTotal full + remainingTotal full = publishedTotal ∧
    coveredTotal omitted + remainingTotal omitted = publishedTotal := by
  decide +kernel

theorem numeric_units :
    full.all (fun t => decide (t.receipt.residue < modulus ∧
      Nat.gcd t.receipt.residue modulus = 1)) = true := by
  decide +kernel

theorem numeric_folds :
    folded modulus (tiles.map SealedTile.receipt) = D13Block33Batch.expectedFullFold ∧
    folded modulus (full.map SealedTile.receipt) = D13Block33Round24.expectedFullFold ∧
    Nat.gcd D13Block33Round24.expectedFullFold modulus = 1 ∧
    folded modulus (omitted.map SealedTile.receipt) = expectedOmittedFold ∧
    Nat.gcd expectedOmittedFold modulus = 1 := by
  decide +kernel

theorem delta_unit (l : Lane) :
    Nat.gcd (folded modulus (laneReceipts delta l)) modulus = 1 := by
  cases l <;> decide +kernel

theorem actual_omission (i : Nat) :
    Contains (laneGaps omitted .r3) i ↔
      Contains (laneGaps full .r3) i ∨ (0 ≤ i ∧ i < 67108864) := by
  have h := omission_gaps_iff (left := []) (right := laneClips omitted .r3)
    (c := new00.receipt.clip) (i := i) (full_valid .r3)
  exact h

theorem unchanged_other_lanes {l : Lane} (hl : l ≠ .r3) :
    laneGaps omitted l = laneGaps full l := by
  cases l <;> first | rfl | exact False.elim (hl rfl)

theorem no_complete_lane (l : Lane) :
    reportUnit modulus (laneProgression l) (laneReceipts full l) = false ∧
    reportUnit modulus (laneProgression l) (laneReceipts omitted l) = false := by
  cases l <;> decide +kernel

/-- Once the source supplies a valid lane address for a candidate divisor,
faithful carry and delta receipts force its address into the exact remaining gaps. -/
theorem divisor_requires_gap {l : Lane} {i : Nat}
    (hCarry : Authentic modulus (laneProgression l) (laneReceipts tiles l))
    (hDelta : Authentic modulus (laneProgression l) (laneReceipts delta l))
    (hi : i < (laneProgression l).count)
    (hDiv : (laneProgression l).term i ∣ modulus) :
    Contains (laneGaps full l) i := by
  obtain ⟨hv, hu, ha⟩ := join_receipts (carry_valid l) (delta_valid l)
    (D13Block33Batch.lane_unit l) (delta_unit l) hCarry hDelta
  have hx : 1 < (laneProgression l).first := by cases l <;> decide +kernel
  have hTerm := Nat.lt_of_lt_of_le hx (Nat.le_add_right _ ((laneProgression l).step * i))
  simpa only [laneGaps, laneClips, full, lane_receipts_append] using
    factor_requires_gap hv hu ha hi hTerm hDiv

end D13Block33Round24

#print axioms PartialBatch.valid_append
#print axioms PartialBatch.folded_append
#print axioms PartialBatch.authentic_append_iff
#print axioms PartialBatch.join_receipts
#print axioms D13Block33Round24.native_geometry
#print axioms D13Block33Round24.omission_identity
#print axioms D13Block33Round24.carry_valid
#print axioms D13Block33Round24.delta_valid
#print axioms D13Block33Round24.full_valid
#print axioms D13Block33Round24.omitted_valid
#print axioms D13Block33Round24.exact_intervals
#print axioms D13Block33Round24.exact_totals
#print axioms D13Block33Round24.numeric_units
#print axioms D13Block33Round24.numeric_folds
#print axioms D13Block33Round24.delta_unit
#print axioms D13Block33Round24.actual_omission
#print axioms D13Block33Round24.unchanged_other_lanes
#print axioms D13Block33Round24.no_complete_lane
#print axioms D13Block33Round24.divisor_requires_gap
