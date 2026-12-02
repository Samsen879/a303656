import CompleteLanes
import Prefix3010Data

namespace Block33Prefix3010

open D13Block33 ClipLedger SmallerFactor PartialBatch

def laneGaps (l : Lane) : List Clip :=
  gaps 0 (laneProgression l).count (clips l)

set_option maxRecDepth 8192

theorem exact_geometry (l : Lane) :
    (laneProgression l).count = expectedCount l ∧
    PartialBatch.check 0 (laneProgression l).count (clips l) = true ∧
    (laneGaps l).map (fun c => (c.lo, c.hi)) = expectedGaps l ∧
    laneGaps l ≠ [] := by
  cases l <;> decide +kernel

theorem exact_totals :
    (lanes.map (fun l => spanCount (clips l))).sum = expectedCovered ∧ expectedCovered = 8522825728 ∧
    (lanes.map (fun l => spanCount (laneGaps l))).sum = expectedRemaining ∧ expectedRemaining = 2189003335 := by
  decide +kernel

/-- Attach any residue assignment to the exact published interval rows. -/
def asLane (residues : Lane → Clip → Nat) (l : Lane) : CompleteLanes.Lane :=
  ⟨laneProgression l, (clips l).map (fun c => ⟨c, residues l c⟩)⟩

theorem prefix_rejected (m : Nat) (residues : Lane → Clip → Nat) :
    CompleteLanes.check m (lanes.map (asLane residues)) = false := by
  apply CompleteLanes.reject_gap (l := asLane residues .r3)
  · exact List.mem_map_of_mem (by decide : Lane.r3 ∈ lanes)
  · simpa [asLane, CompleteLanes.Lane.clips, List.map_map, Function.comp_def, laneGaps]
      using (exact_geometry .r3).2.2.2

end Block33Prefix3010

namespace ClosureFixture

open CompleteLanes SmallerFactor PartialBatch ReceiptFold

def evenLane : Lane := ⟨⟨2, 2, 5⟩, [⟨⟨0, 0, 0, 3⟩, 48⟩, ⟨⟨0, 1, 3, 5⟩, 80⟩]⟩
def oddLane : Lane := ⟨⟨3, 2, 4⟩, [⟨⟨1, 0, 0, 3⟩, 105⟩, ⟨⟨1, 1, 3, 4⟩, 9⟩]⟩
def shortEven : Lane := ⟨evenLane.progression, [⟨⟨0, 0, 0, 3⟩, 48⟩, ⟨⟨0, 1, 3, 4⟩, 8⟩]⟩
def complete : List Lane := [evenLane, oddLane]
def oneShort : List Lane := [shortEven, oddLane]

theorem genuine_receipts :
    Authentic 143 evenLane.progression evenLane.receipts ∧
    Authentic 143 oddLane.progression oddLane.receipts ∧
    Authentic 143 shortEven.progression shortEven.receipts := by
  refine ⟨?_, ?_, ?_⟩
  all_goals
    intro r hr
    simp only [evenLane, oddLane, shortEven, List.mem_cons, List.not_mem_nil, or_false] at hr
    rcases hr with rfl | rfl <;> decide +kernel

theorem full_control : CompleteLanes.check 143 complete = true := by decide +kernel

theorem shortened_tile_control :
    CompleteLanes.check 143 oneShort = false ∧
    (oneShort.all (fun l => decide (Nat.gcd (folded 143 l.receipts) 143 = 1))) = true ∧
    (gaps 0 shortEven.progression.count shortEven.clips).map (fun c => (c.lo, c.hi)) = [(4, 5)] := by
  decide +kernel

def candidate (x : Nat) : Prop := 2 ≤ x ∧ x < 11 ∧ x ∣ 143

/-- The two residue lanes exhaust the actual integer interval [2,11).
The short right tile in each lane is included in the true product. -/
theorem positive_exclusion (x : Nat) : ¬ candidate x := by
  apply excludes full_control (candidate := candidate) _ _ x
  · intro l hl
    simp only [complete, List.mem_cons, List.not_mem_nil, or_false] at hl
    rcases hl with rfl | rfl
    · exact genuine_receipts.1
    · exact genuine_receipts.2.1
  · rintro y ⟨hy, hz, hd⟩
    have he := Nat.mod_add_div y 2
    have hm : y % 2 < 2 := Nat.mod_lt _ (by decide)
    by_cases h : y % 2 = 0
    · have ht : evenLane.progression.term (y/2-1) = y := by
        simp only [evenLane, Progression.term]
        omega
      refine ⟨evenLane, by simp [complete], y/2-1, ?_, ?_, by simpa only [ht] using hd⟩
      · change y/2-1 < 5; omega
      · rw [ht]; omega
    · have ht : oddLane.progression.term (y/2-1) = y := by
        simp only [oddLane, Progression.term]
        omega
      refine ⟨oddLane, by simp [complete], y/2-1, ?_, ?_, by simpa only [ht] using hd⟩
      · change y/2-1 < 4; omega
      · rw [ht]; omega

end ClosureFixture

#print axioms CompleteLanes.chain_iff_empty
#print axioms CompleteLanes.faithful_fold
#print axioms CompleteLanes.checked_lane
#print axioms CompleteLanes.true_units
#print axioms CompleteLanes.reject_gap
#print axioms CompleteLanes.excludes
#print axioms Block33Prefix3010.exact_geometry
#print axioms Block33Prefix3010.exact_totals
#print axioms Block33Prefix3010.prefix_rejected
#print axioms ClosureFixture.genuine_receipts
#print axioms ClosureFixture.full_control
#print axioms ClosureFixture.shortened_tile_control
#print axioms ClosureFixture.positive_exclusion
