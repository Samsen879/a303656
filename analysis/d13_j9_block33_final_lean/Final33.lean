import CompleteLanes
import After3001
import Final33Data

namespace Block33Final

open D13Block33 D13Block33Batch D13J9 ClipLedger SmallerFactor PartialBatch ReceiptFold

private abbrev priorTiles := D13Block33Next32.full ++ D13Block33After3001.delta

def carry : List SealedTile := priorTiles ++ (batch1 ++ batch2)
def whole : List SealedTile := carry ++ [finalTile]

def toLane (ts : List SealedTile) (l : Lane) : CompleteLanes.Lane :=
  ⟨laneProgression l, laneReceipts ts l⟩

def certificate (ts : List SealedTile) : List CompleteLanes.Lane := lanes.map (toLane ts)

set_option maxRecDepth 18000
set_option maxHeartbeats 5000000

theorem last_tile :
    finalTile.lane = .r14 ∧
    (finalTile.receipt.clip.lo, finalTile.receipt.clip.hi) = (1275068416, 1338978632) ∧
    finalTile.receipt.clip.hi = (laneProgression .r14).count ∧
    finalTile.receipt.clip.hi - finalTile.receipt.clip.lo = 63910216 ∧
    (laneProgression .r14).term finalTile.receipt.clip.lo = finalTile.first ∧
    (laneProgression .r14).term (finalTile.receipt.clip.hi - 1) = finalTile.last := by
  decide +kernel

theorem whole_chain (l : Lane) : Chain 0 (laneProgression l).count (laneClips whole l) :=
  (check_chain_iff _ _ _).mp (by cases l <;> decide +kernel)

theorem empty_complements (l : Lane) : laneGaps whole l = [] :=
  (CompleteLanes.chain_iff_empty.mp (whole_chain l)).2

theorem carry_complements (l : Lane) :
    laneGaps carry l =
      if l = .r14 then [⟨0, 0, 1275068416, 1338978632⟩] else [] := by
  cases l <;> decide +kernel

theorem actual_omission (l : Lane) (i : Nat) :
    Contains (laneGaps carry l) i ↔
      l = .r14 ∧ 1275068416 ≤ i ∧ i < 1338978632 := by
  rw [carry_complements]
  by_cases h : l = .r14 <;> simp [h, Contains, Clip.Covers]

theorem exact_totals :
    whole.length = 160 ∧ carry.length = 159 ∧
    coveredTotal whole = expectedCompleteCovered ∧ expectedCompleteCovered = 10711829063 ∧
    remainingTotal whole = expectedCompleteRemaining ∧ expectedCompleteRemaining = 0 ∧
    coveredTotal carry = expectedCarryCovered ∧ expectedCarryCovered = 10647918847 ∧
    remainingTotal carry = expectedCarryRemaining ∧ expectedCarryRemaining = 63910216 := by
  decide +kernel

theorem batch1_fold :
    folded modulus (batch1.map SealedTile.receipt) = expectedBatch1Fold := by
  decide +kernel

theorem batch2_fold :
    folded modulus (batch2.map SealedTile.receipt) = expectedBatch2Fold := by
  decide +kernel

/-- Extend the imported #3007 numeric theorem by the literal #3010 and #3013 batches. -/
theorem clipped_carry_fold :
    folded modulus (carry.map SealedTile.receipt) = expectedCarryFold := by
  change folded modulus ((priorTiles ++ (batch1 ++ batch2)).map SealedTile.receipt) = _
  rw [List.map_append, folded_append, D13Block33After3001.numeric_folds.1,
    List.map_append, folded_append, batch1_fold, batch2_fold]
  decide +kernel

theorem finished_fold :
    folded modulus (whole.map SealedTile.receipt) = expectedCompleteFold := by
  simp only [whole, List.map_append, folded_append, clipped_carry_fold]
  decide +kernel

theorem literal_units :
    Nat.gcd expectedCarryFold modulus = 1 ∧ Nat.gcd expectedCompleteFold modulus = 1 := by
  decide +kernel

/-- Unit status descends to a list whose factors come from the checked product.
This lets the lane check use the proved aggregate without another numeric fold. -/
theorem unit_of_subset {m : Nat} {xs ys : List Nat} (hm : 0 < m)
    (hs : xs ⊆ ys) (hu : Nat.gcd (modProduct m ys) m = 1) :
    Nat.gcd (modProduct m xs) m = 1 := by
  rw [gcd_modProduct]
  induction xs with
  | nil => simp [exactProduct]
  | cons a as ih =>
    have ha : Nat.gcd a m = 1 := by
      by_cases h : Nat.gcd a m = 1
      · exact h
      · have hh := Nat.gcd_pos_of_pos_right a hm
        exact False.elim ((nonunit_of_shared_divisor (by omega) (Nat.gcd_dvd_right a m)
          (Nat.gcd_dvd_left a m) (hs List.mem_cons_self)) hu)
    rw [exactProduct]
    exact Nat.Coprime.mul_left ha (ih (fun _ hz => hs (List.mem_cons_of_mem a hz)))

private theorem modulus_gt_one : 1 < modulus := by decide +kernel

theorem lane_unit (l : Lane) : Nat.gcd (folded modulus (laneReceipts whole l)) modulus = 1 := by
  have hUnit : Nat.gcd (folded modulus (whole.map SealedTile.receipt)) modulus = 1 := by
    rw [finished_fold]
    exact literal_units.2
  apply unit_of_subset (Nat.lt_trans Nat.zero_lt_one modulus_gt_one) _ hUnit
  intro x hx
  obtain ⟨r, hr, rfl⟩ := List.mem_map.mp hx
  obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hr
  exact List.mem_map_of_mem (List.mem_map_of_mem (List.mem_filter.mp ht).1)

theorem checker_accepts : CompleteLanes.check modulus (certificate whole) = true := by
  refine Bool.and_eq_true_iff.mpr ⟨decide_eq_true modulus_gt_one, List.all_eq_true.mpr ?_⟩
  intro r hr
  obtain ⟨l, _, rfl⟩ := List.mem_map.mp hr
  exact Bool.and_eq_true_iff.mpr
    ⟨(check_chain_iff _ _ _).mpr (whole_chain l), decide_eq_true ⟨modulus_gt_one, lane_unit l⟩⟩

theorem omitted_rejected : CompleteLanes.check modulus (certificate carry) = false := by
  apply CompleteLanes.reject_gap (l := toLane carry .r14)
  · exact List.mem_map_of_mem (by decide : Lane.r14 ∈ lanes)
  · change laneGaps carry .r14 ≠ []
    rw [carry_complements]
    decide

/-- Authenticity requires that each supplied receipt equal its true progression product. -/
def Faithful : Prop :=
  ∀ r ∈ certificate whole, Authentic modulus r.progression r.receipts

theorem true_lane_units (ha : Faithful) (l : Lane) :
    Nat.gcd (modProduct modulus (List.range' ((laneProgression l).term 0)
      (laneProgression l).count (laneProgression l).step)) modulus = 1 :=
  (CompleteLanes.true_units checker_accepts ha
    (List.mem_map_of_mem (by cases l <;> decide : l ∈ lanes))).2

def trueAggregate : Nat :=
  modProduct modulus (whole.map (fun t =>
    modProduct modulus ((laneProgression t.lane).clipTerms t.receipt.clip)))

theorem true_aggregate (ha : Faithful) :
    trueAggregate = expectedCompleteFold ∧ Nat.gcd trueAggregate modulus = 1 := by
  have hf : trueAggregate = expectedCompleteFold := by
    rw [← finished_fold]
    simp only [trueAggregate, folded, List.map_map]
    apply congrArg (modProduct modulus)
    apply List.map_congr_left
    intro t ht
    have hl : toLane whole t.lane ∈ certificate whole :=
      List.mem_map_of_mem (by cases t.lane <;> decide : t.lane ∈ lanes)
    have hr : t.receipt ∈ (toLane whole t.lane).receipts :=
      List.mem_map_of_mem (List.mem_filter.mpr ⟨ht, by cases t.lane <;> decide⟩)
    exact (ha _ hl _ hr).symm
  exact ⟨hf, hf ▸ literal_units.2⟩

def Routed (x : Nat) : Prop := 1 < x ∧ x ∣ modulus ∧ ∃ l, OnLane l x

theorem routed_excluded (ha : Faithful) : ∀ x, ¬ Routed x := by
  apply CompleteLanes.excludes checker_accepts ha
  rintro x ⟨hx, hd, l, i, hi, he⟩
  refine ⟨toLane whole l, List.mem_map_of_mem (by cases l <;> decide : l ∈ lanes),
    i, hi, ?_, ?_⟩
  · change 1 < (laneProgression l).term i
    simpa only [← he] using hx
  · change (laneProgression l).term i ∣ modulus
    simpa only [← he] using hd

/-- This concerns the structured block-31/33 pair only. The original
allocation and the residual floor enter through CandidatePair. -/
theorem projected_pair_excluded (ha : Faithful) {stock : Block → Nat} {N e k x y : Nat}
    (hPair : CandidatePair stock e y x .b33)
    (hExact : e*k = N) (hStock : scale * stock .b31 * stock .b33 ∣ N)
    (hClosed : ClosedPivot (stock .b31)) (hOldUpper : x ≤ hullHi)
    (hGate : (x*y) % 17 ∈ gates17) (hModulus : stock .b33 = modulus) : False := by
  obtain ⟨_, _, _, _, _, _, l, hl, _⟩ :=
    remaining_candidate_projection hPair hExact hStock hClosed hOldUpper hGate
  have hx : 1 < x := Nat.lt_of_lt_of_le (by decide : 1 < floor) hPair.qFloor
  exact routed_excluded ha x ⟨hx, hModulus ▸ hPair.qStock, l, hl⟩

end Block33Final

#print axioms Block33Final.last_tile
#print axioms Block33Final.whole_chain
#print axioms Block33Final.empty_complements
#print axioms Block33Final.carry_complements
#print axioms Block33Final.actual_omission
#print axioms Block33Final.exact_totals
#print axioms Block33Final.batch1_fold
#print axioms Block33Final.batch2_fold
#print axioms Block33Final.clipped_carry_fold
#print axioms Block33Final.finished_fold
#print axioms Block33Final.literal_units
#print axioms Block33Final.unit_of_subset
#print axioms Block33Final.lane_unit
#print axioms Block33Final.checker_accepts
#print axioms Block33Final.omitted_rejected
#print axioms Block33Final.true_lane_units
#print axioms Block33Final.true_aggregate
#print axioms Block33Final.routed_excluded
#print axioms Block33Final.projected_pair_excluded
