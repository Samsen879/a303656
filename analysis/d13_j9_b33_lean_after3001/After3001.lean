import Next32
import After3001Data

namespace D13Block33After3001

open D13Block33 D13Block33Batch SmallerFactor ClipLedger PartialBatch

private abbrev priorTiles := D13Block33Next32.full

def omittedDelta : List SealedTile := delta.drop 1

private theorem clips_append (xs ys : List SealedTile) (l : Lane) :
    laneClips (xs ++ ys) l = laneClips xs l ++ laneClips ys l := by
  simp only [laneClips, laneReceipts, List.filter_append, List.map_append]

private theorem valid_of_chain {s t : Nat} {cs : List Clip} (h : Chain s t cs) :
    Valid s t cs := by
  induction cs generalizing s with
  | nil => exact Nat.le_of_eq h
  | cons c cs ih => exact ⟨Nat.le_of_eq h.1.symm, h.2.1, ih h.2.2⟩

/-- The complement of an extension of an exact prefix can be computed from the extension alone. -/
theorem gaps_resume {s seam stop : Nat} {cs : List Clip} (h : Chain s seam cs) (ds : List Clip) :
    gaps s stop (cs ++ ds) = gaps seam stop ds := by
  induction cs generalizing s with
  | nil =>
    have he : s = seam := h
    simp [he]
  | cons c cs ih =>
    have he : c.lo = s := h.1
    simp only [List.cons_append, gaps, gap, he, Nat.lt_irrefl, ↓reduceIte, List.nil_append]
    exact ih h.2.2

private theorem sum_add {α : Type} (xs : List α) (f g : α → Nat) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [ih, Nat.add_left_comm, Nat.add_assoc]

private theorem covered_append (xs ys : List SealedTile) :
    coveredTotal (xs ++ ys) = coveredTotal xs + coveredTotal ys := by
  simp only [coveredTotal, clips_append, spanCount, List.map_append, List.sum_append_nat, sum_add]

set_option maxRecDepth 16000
set_option maxHeartbeats 4000000

theorem geometry :
    delta.length = 32 ∧ (priorTiles ++ delta).length = 95 ∧
    ((priorTiles ++ delta).map (fun t => t.receipt.clip.key)).Nodup ∧
    lanes.all (fun l => (laneReceipts delta l).length == 4) = true ∧
    delta.all (fun t => decide (t.receipt.clip.hi - t.receipt.clip.lo = 8192^2 ∧
      (laneProgression t.lane).term t.receipt.clip.lo = t.first ∧
      (laneProgression t.lane).term (t.receipt.clip.hi - 1) = t.last ∧
      t.receipt.residue < modulus ∧ Nat.gcd t.receipt.residue modulus = 1)) = true := by
  decide +kernel

theorem carry_prefix (l : Lane) : Chain 0 (priorStop l) (laneClips priorTiles l) :=
  (check_chain_iff _ _ _).mp (by cases l <;> decide +kernel)

private def tailGaps (ds : List SealedTile) (l : Lane) : List Clip :=
  gaps (priorStop l) (laneProgression l).count (laneClips ds l)

private theorem gaps_from_delta (ds : List SealedTile) (l : Lane) :
    laneGaps (priorTiles ++ ds) l = tailGaps ds l := by
  simp only [laneGaps, clips_append, tailGaps, gaps_resume (carry_prefix l)]

private def endpoints (cs : List Clip) : List (Nat × Nat) := cs.map (fun c => (c.lo, c.hi))

theorem exact_gaps (l : Lane) :
    endpoints (laneGaps (priorTiles ++ delta) l) = D13Block33After3001.expectedFullGaps l ∧
    endpoints (laneGaps (priorTiles ++ omittedDelta) l) = expectedOmittedGaps l := by
  simp only [gaps_from_delta]
  cases l <;> decide +kernel

theorem exact_totals :
    coveredTotal (priorTiles ++ delta) = 6375342080 ∧ expectedFullCovered = 6375342080 ∧
    remainingTotal (priorTiles ++ delta) = 4336486983 ∧ expectedFullRemaining = 4336486983 ∧
    coveredTotal (priorTiles ++ omittedDelta) = 6308233216 ∧ expectedOmittedCovered = 6308233216 ∧
    remainingTotal (priorTiles ++ omittedDelta) = 4403595847 ∧ expectedOmittedRemaining = 4403595847 ∧
    6375342080 + 4336486983 = publishedTotal ∧ 6308233216 + 4403595847 = publishedTotal := by
  simp only [covered_append, D13Block33Next32.exact_totals.1, remainingTotal, gaps_from_delta]
  decide +kernel

/-- Start the computation with the already proved #3001 fold. -/
def resumedFold (ds : List SealedTile) : Nat :=
  (D13Block33Next32.expectedFullFold * folded modulus (ds.map SealedTile.receipt)) % modulus

theorem resumed_fold (ds : List SealedTile) :
    folded modulus ((priorTiles ++ ds).map SealedTile.receipt) = resumedFold ds := by
  have h : folded modulus (priorTiles.map SealedTile.receipt) = D13Block33Next32.expectedFullFold := by
    simpa only [D13Block33Next32.fold_batches_eq, List.append_nil] using
      D13Block33Next32.numeric_folds.1
  simp only [List.map_append, folded_append, h, resumedFold]

theorem numeric_folds :
    folded modulus ((priorTiles ++ delta).map SealedTile.receipt) = D13Block33After3001.expectedFullFold ∧
    Nat.gcd D13Block33After3001.expectedFullFold modulus = 1 ∧
    folded modulus ((priorTiles ++ omittedDelta).map SealedTile.receipt) = expectedOmittedFold ∧
    Nat.gcd expectedOmittedFold modulus = 1 := by
  simp only [resumed_fold]
  decide +kernel

private theorem delta_valid (l : Lane) :
    Valid (priorStop l) (laneProgression l).count (laneClips delta l) :=
  (check_iff _ _ _).mp (by cases l <;> decide +kernel)

theorem actual_omission (i : Nat) :
    Contains (laneGaps (priorTiles ++ omittedDelta) .r3) i ↔
      Contains (laneGaps (priorTiles ++ delta) .r3) i ∨ (469762048 ≤ i ∧ i < 536870912) := by
  simp only [gaps_from_delta, tailGaps]
  have h := omission_gaps_iff (left := []) (right := laneClips omittedDelta .r3)
    (c := D13Block33After3001.tile00.receipt.clip) (i := i) (delta_valid .r3)
  exact h

theorem other_lanes_unchanged {l : Lane} (h : l ≠ .r3) :
    laneGaps (priorTiles ++ omittedDelta) l = laneGaps (priorTiles ++ delta) l := by
  simp only [gaps_from_delta]
  cases l <;> first | rfl | exact False.elim (h rfl)

theorem bounded_only (l : Lane) :
    laneGaps (priorTiles ++ delta) l ≠ [] ∧
    reportUnit modulus (laneProgression l) (laneReceipts (priorTiles ++ delta) l) = false := by
  have h : covered (r := laneProgression l) (laneReceipts (priorTiles ++ delta) l) = false := by
    cases l <;> decide +kernel
  refine ⟨?_, by simp [reportUnit, h]⟩
  rw [gaps_from_delta]
  cases l <;> decide +kernel

theorem divisor_requires_gap {l : Lane} {i : Nat}
    (hCarry : Authentic modulus (laneProgression l) (laneReceipts priorTiles l))
    (hDelta : Authentic modulus (laneProgression l) (laneReceipts delta l))
    (hi : i < (laneProgression l).count) (hd : (laneProgression l).term i ∣ modulus) :
    Contains (laneGaps (priorTiles ++ delta) l) i := by
  have hu : Nat.gcd (folded modulus (laneReceipts priorTiles l)) modulus = 1 := by
    simpa only [D13Block33Next32.lane_receipts_eq] using
      (BatchChain.check_sound (D13Block33Next32.full_check l)).2
  have hn : Nat.gcd (folded modulus (laneReceipts delta l)) modulus = 1 := by
    cases l <;> decide +kernel
  obtain ⟨hv, hUnit, ha⟩ := join_receipts (valid_of_chain (carry_prefix l)) (delta_valid l)
    hu hn hCarry hDelta
  have hx : 1 < (laneProgression l).first := by cases l <;> decide +kernel
  have ht := Nat.lt_of_lt_of_le hx (Nat.le_add_right _ ((laneProgression l).step * i))
  simpa only [laneGaps, laneClips, laneReceipts, List.filter_append, List.map_append] using
    factor_requires_gap hv hUnit ha hi ht hd

end D13Block33After3001

#print axioms D13Block33After3001.gaps_resume
#print axioms D13Block33After3001.geometry
#print axioms D13Block33After3001.carry_prefix
#print axioms D13Block33After3001.exact_gaps
#print axioms D13Block33After3001.exact_totals
#print axioms D13Block33After3001.resumed_fold
#print axioms D13Block33After3001.numeric_folds
#print axioms D13Block33After3001.actual_omission
#print axioms D13Block33After3001.other_lanes_unchanged
#print axioms D13Block33After3001.bounded_only
#print axioms D13Block33After3001.divisor_requires_gap
