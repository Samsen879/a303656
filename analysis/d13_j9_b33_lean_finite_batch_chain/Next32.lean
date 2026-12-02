import Round24
import BatchChain
import Next32Data

namespace D13Block33Next32

open D13Block33 D13Block33Batch SmallerFactor ClipLedger PartialBatch

def full : List SealedTile := D13Block33Round24.full ++ delta
def omittedDelta : List SealedTile := delta.drop 1
def omitted : List SealedTile := D13Block33Round24.full ++ omittedDelta

def laneBatches (ds : List SealedTile) (l : Lane) : List BatchChain.Batch :=
  [⟨D13Block33Round24.seam l, laneReceipts tiles l⟩,
   ⟨priorStop l, laneReceipts D13Block33Round24.delta l⟩,
   ⟨(laneProgression l).count, laneReceipts ds l⟩]

private theorem lane_receipts_append (xs ys : List SealedTile) (l : Lane) :
    laneReceipts (xs ++ ys) l = laneReceipts xs l ++ laneReceipts ys l := by
  simp only [laneReceipts, List.filter_append, List.map_append]

theorem lane_receipts_eq (ds : List SealedTile) (l : Lane) :
    BatchChain.receipts (laneBatches ds l) = laneReceipts (D13Block33Round24.full ++ ds) l := by
  simp only [laneBatches, BatchChain.receipts, List.append_nil, D13Block33Round24.full,
    lane_receipts_append, List.append_assoc]

set_option maxRecDepth 12000
set_option maxHeartbeats 3500000

theorem native_geometry :
    delta.length = 32 ∧ full.length = 63 ∧
    (full.map (fun t => t.receipt.clip.key)).Nodup ∧
    lanes.all (fun l => (laneReceipts delta l).length == 4) = true ∧
    delta.all (fun t => decide (t.receipt.clip.hi-t.receipt.clip.lo = 8192^2 ∧
      (laneProgression t.lane).term t.receipt.clip.lo = t.first ∧
      (laneProgression t.lane).term (t.receipt.clip.hi-1) = t.last)) = true := by
  decide +kernel

theorem omission_identity :
    delta.head? = some D13Block33Next32.tile00 ∧ D13Block33Next32.tile00.lane = .r3 ∧
    D13Block33Next32.tile00.receipt.clip.key = (3, 0) ∧
    (D13Block33Next32.tile00.receipt.clip.lo, D13Block33Next32.tile00.receipt.clip.hi) =
      (201326592, 268435456) ∧ omitted.length = 62 := by
  refine ⟨rfl, ?_⟩
  decide +kernel

theorem full_check (l : Lane) :
    BatchChain.check modulus 0 (laneProgression l).count (laneBatches delta l) = true := by
  cases l <;> decide +kernel

theorem omitted_check (l : Lane) :
    BatchChain.check modulus 0 (laneProgression l).count (laneBatches omittedDelta l) = true := by
  cases l <;> decide +kernel

theorem full_valid (l : Lane) : Valid 0 (laneProgression l).count (laneClips full l) := by
  simpa only [lane_receipts_eq] using (BatchChain.check_sound (full_check l)).1

private def endpoints (cs : List Clip) : List (Nat × Nat) :=
  cs.map (fun c => (c.lo, c.hi))

theorem exact_intervals (l : Lane) :
    endpoints (laneGaps full l) = D13Block33Next32.expectedFullGaps l ∧
    endpoints (laneGaps omitted l) = expectedOmittedGaps l ∧
    endpoints (gaps 0 (laneProgression l).count (laneGaps full l)) = expectedFullCoverage l ∧
    endpoints (gaps 0 (laneProgression l).count (laneGaps omitted l)) = expectedOmittedCoverage l := by
  cases l <;> decide +kernel

theorem exact_totals :
    coveredTotal full = 4227858432 ∧ expectedFullCovered = 4227858432 ∧
    remainingTotal full = 6483970631 ∧ expectedFullRemaining = 6483970631 ∧
    coveredTotal omitted = 4160749568 ∧ expectedOmittedCovered = 4160749568 ∧
    remainingTotal omitted = 6551079495 ∧ expectedOmittedRemaining = 6551079495 ∧
    coveredTotal full + remainingTotal full = publishedTotal ∧
    coveredTotal omitted + remainingTotal omitted = publishedTotal := by
  decide +kernel

def carryBatches : List BatchChain.Batch :=
  [⟨0, tiles.map SealedTile.receipt⟩,
   ⟨0, D13Block33Round24.delta.map SealedTile.receipt⟩]

def foldBatches (ds : List SealedTile) : List BatchChain.Batch :=
  carryBatches ++ [⟨0, ds.map SealedTile.receipt⟩]

theorem fold_batches_eq (ds : List SealedTile) :
    BatchChain.combine modulus (foldBatches ds) =
      folded modulus ((D13Block33Round24.full ++ ds).map SealedTile.receipt) := by
  rw [BatchChain.combine_eq]
  simp only [foldBatches, carryBatches, List.cons_append, List.nil_append,
    BatchChain.receipts, List.append_nil, D13Block33Round24.full, List.map_append, List.append_assoc]

theorem cached_carry :
    BatchChain.combine modulus carryBatches = D13Block33Round24.expectedFullFold := by
  rw [BatchChain.combine_eq]
  exact D13Block33Round24.numeric_folds.2.1

theorem resumed_fold (ds : List SealedTile) :
    BatchChain.combine modulus (foldBatches ds) =
      (D13Block33Round24.expectedFullFold *
        BatchChain.combine modulus [⟨0, ds.map SealedTile.receipt⟩]) % modulus := by
  rw [foldBatches, BatchChain.combine_append, cached_carry]

theorem numeric_folds :
    BatchChain.combine modulus (foldBatches delta) = D13Block33Next32.expectedFullFold ∧
    Nat.gcd D13Block33Next32.expectedFullFold modulus = 1 ∧
    BatchChain.combine modulus (foldBatches omittedDelta) = expectedOmittedFold ∧
    Nat.gcd expectedOmittedFold modulus = 1 := by
  rw [resumed_fold, resumed_fold]
  decide +kernel

theorem new_units :
    delta.all (fun t => decide (t.receipt.residue < modulus ∧
      Nat.gcd t.receipt.residue modulus = 1)) = true := by
  decide +kernel

theorem actual_omission (i : Nat) :
    Contains (laneGaps omitted .r3) i ↔
      Contains (laneGaps full .r3) i ∨ (201326592 ≤ i ∧ i < 268435456) := by
  let left := laneClips D13Block33Round24.full .r3
  let right := laneClips omittedDelta .r3
  have hv : Valid 0 (laneProgression .r3).count
      (left ++ D13Block33Next32.tile00.receipt.clip :: right) := full_valid .r3
  exact omission_gaps_iff (i := i) hv

theorem unchanged_other_lanes {l : Lane} (hl : l ≠ .r3) :
    laneGaps omitted l = laneGaps full l := by
  cases l <;> first | rfl | exact False.elim (hl rfl)

/-- Keep the actual tile's identity and endpoints and change only its residue. -/
def changedTile00 : SealedTile :=
  { D13Block33Next32.tile00 with
    receipt := { D13Block33Next32.tile00.receipt with
      residue := D13Block33Next32.tile00.receipt.residue + 1 } }

theorem changed_residue_rejected :
    changedTile00.receipt.clip = D13Block33Next32.tile00.receipt.clip ∧
    BatchChain.combine modulus (foldBatches (changedTile00 :: omittedDelta)) ≠
      D13Block33Next32.expectedFullFold := by
  refine ⟨rfl, ?_⟩
  rw [resumed_fold]
  decide +kernel

theorem no_complete_lane (l : Lane) :
    reportUnit modulus (laneProgression l) (laneReceipts full l) = false ∧
    reportUnit modulus (laneProgression l) (laneReceipts omitted l) = false := by
  cases l <;> decide +kernel

theorem divisor_requires_gap {l : Lane} {i : Nat}
    (hAuth : ∀ b ∈ laneBatches delta l, Authentic modulus (laneProgression l) b.receipts)
    (hi : i < (laneProgression l).count)
    (hd : (laneProgression l).term i ∣ modulus) :
    Contains (laneGaps full l) i := by
  have hx : 1 < (laneProgression l).first := by cases l <;> decide +kernel
  have hTerm := Nat.lt_of_lt_of_le hx (Nat.le_add_right _ ((laneProgression l).step * i))
  simpa only [lane_receipts_eq] using BatchChain.divisor_requires_gap (full_check l) hAuth hi hTerm hd

end D13Block33Next32

#print axioms BatchChain.combine_eq
#print axioms BatchChain.combine_append
#print axioms BatchChain.check_sound
#print axioms BatchChain.faithful_iff
#print axioms BatchChain.divisor_requires_gap
#print axioms D13Block33Next32.lane_receipts_eq
#print axioms D13Block33Next32.native_geometry
#print axioms D13Block33Next32.omission_identity
#print axioms D13Block33Next32.full_check
#print axioms D13Block33Next32.omitted_check
#print axioms D13Block33Next32.full_valid
#print axioms D13Block33Next32.exact_intervals
#print axioms D13Block33Next32.exact_totals
#print axioms D13Block33Next32.fold_batches_eq
#print axioms D13Block33Next32.cached_carry
#print axioms D13Block33Next32.resumed_fold
#print axioms D13Block33Next32.numeric_folds
#print axioms D13Block33Next32.new_units
#print axioms D13Block33Next32.actual_omission
#print axioms D13Block33Next32.unchanged_other_lanes
#print axioms D13Block33Next32.changed_residue_rejected
#print axioms D13Block33Next32.no_complete_lane
#print axioms D13Block33Next32.divisor_requires_gap
