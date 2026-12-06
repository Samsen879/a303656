import BoundaryEvents
import NativeReversalData

namespace BoundaryEvents.Checks

def rowA : Row := ⟨2, fun x => if x = -2 then 3 else if x = 0 then 5 else 2⟩
def rowB : Row := ⟨3, fun x => if x = -2 then 4 else if x = 0 then 2 else 3⟩
def rowC : Row := ⟨5, fun x => if x = 0 then 4 else if x = 4 then 8 else 5⟩
def rows : List Row := [rowA,rowB,rowC]
def events : List Nat := [0,2,4]
def value := state (weight rows) .right (-2) 2
def change := delta (weight rows) .right (-2) 2

theorem events_complete : Complete change events 6 := by
  refine ⟨by decide, ?_, ?_⟩
  · intro t ht
    simp [events] at ht
    omega
  · intro t ht hNot
    simp [events] at hNot
    have h : t = 1 ∨ t = 3 ∨ t = 5 := by omega
    rcases h with rfl | rfl | rfl <;> decide +kernel

private def firstOnly : List Row := [rowA, ⟨3, fun _ => 3⟩, ⟨5, fun _ => 5⟩]

theorem tied_products :
    activeProduct rows 0 = 40 ∧ neutralProduct rows 0 = 1 ∧
    activeProduct rows (-2) = 12 ∧ neutralProduct rows (-2) = 5 ∧
    change 0 = -20 ∧ delta (weight firstOnly) .right (-2) 2 0 = 30 := by
  decide +kernel

theorem scan_fixture :
    scan (value 0) (events.map change) = [90,70,60,78] ∧
    (scan (value 0) (events.map change)).min? = some 60 ∧
    (scan (value 0) (events.map change)).max? = some 90 := by
  decide +kernel

theorem entire_fixture :
    (∀ t ≤ 6, 60 ≤ value t ∧ value t ≤ 90) ∧
    value 0 = 90 ∧ value 3 = 60 ∧ value 4 = 60 := by
  refine ⟨?_,by decide +kernel,by decide +kernel,?_⟩
  · intro t ht
    have hm := (mem_scan_iff (s := value) (v := value t)
      (sweep_step (weight rows) .right (-2) 2) events_complete).mpr ⟨t,ht,rfl⟩
    change value t ∈ scan (value 0) (events.map change) at hm
    rw [scan_fixture.1] at hm
    simp at hm
    omega
  · exact (constant_between (sweep_step (weight rows) .right (-2) 2) events_complete
      (a := 3) (b := 4) (by decide) (by decide) (by
        intro t ht ht'
        have h : t = 3 := by omega
        subst t
        decide)).trans (by decide +kernel)

theorem missing_tie_rejected : ¬ Complete change [2,4] 6 := by
  intro h
  exact (by decide : change 0 ≠ 0) (h.quiet 0 (by decide) (by decide))

theorem signed_and_zero_width :
    inclusive (fun x => -x*x) (-3) (-1) = -14 ∧
    inclusive (fun x => -x*x) (-2) 0 = -5 ∧ delta (fun x => -x*x) .left 5 0 4 = 0 := by
  decide +kernel

end BoundaryEvents.Checks

namespace NativeReversal

open BoundaryEvents

def localRow : Row :=
  ⟨ratioDen, fun x => if x % rowPeriod ∈ roots then 1 else ratioDen⟩

theorem archived_coordinates :
    beforeShift-1 = afterShift ∧ beforeL-1 = afterL ∧ beforeU-1 = afterU ∧
    beforeU+1-beforeL = 665920626 ∧ afterU+1-afterL = 665920626 ∧
    afterL%rowPeriod = 700 ∧ beforeU%rowPeriod = rowResidue ∧
    roots = [391,538] ∧ rowPeriod = 757 ∧ rowResidue = 538 ∧
    ratioNum = rowPrime ∧ ratioDen = rowPrime+1 ∧ rowPrime = 15139 ∧
    beforeL = -332904757+beforeShift ∧ beforeU = 333015868+beforeShift ∧
    afterL = -332904757+afterShift ∧ afterU = 333015868+afterShift := by
  decide +kernel

theorem exact_local_factors :
    localRow.atPoint afterL = ratioDen ∧ localRow.atPoint beforeU = 1 := by
  decide +kernel

/-- The common scale encodes the external neutrality of the remaining rows at these two points. -/
theorem reversal_scaled (f : Int → Int) (otherScale : Int)
    (hEnter : f afterL = localRow.atPoint afterL*otherScale)
    (hLeave : f beforeU = localRow.atPoint beforeU*otherScale) :
    inclusive f afterL afterU - inclusive f beforeL beforeU = ratioNum*otherScale := by
  have h := inclusive_step_left (f := f) (L := beforeL) (U := beforeU) (by decide)
  rw [archived_coordinates.2.1, archived_coordinates.2.2.1, hEnter, hLeave,
    exact_local_factors.1, exact_local_factors.2, Int.one_mul] at h
  unfold ratioNum
  unfold ratioDen at h
  omega

/-- The published before bracket and exact difference already force the two signs.
The old discrepancy numerator is over the positive denominator ratioDen * otherScale. -/
theorem signs_from_before_bracket {old otherScale : Int} (hScale : 0 < otherScale)
    (hLow : beforeFloor*(ratioDen*otherScale) ≤ old*grid)
    (hHigh : old*grid < (beforeFloor+1)*(ratioDen*otherScale)) :
    old < 0 ∧ 0 < old+ratioNum*otherScale := by
  unfold beforeFloor ratioDen grid at hLow hHigh
  unfold ratioNum
  omega

/-- Combine the pinned update and supplied lower-shift bracket for the fixed comparator. -/
theorem conditional_sign_reversal (f : Int → Int) (comparator otherScale : Int)
    (hScale : 0 < otherScale)
    (hEnter : f afterL = localRow.atPoint afterL*otherScale)
    (hLeave : f beforeU = localRow.atPoint beforeU*otherScale)
    (hLow : beforeFloor*(ratioDen*otherScale) ≤ (inclusive f beforeL beforeU-comparator)*grid)
    (hHigh : (inclusive f beforeL beforeU-comparator)*grid < (beforeFloor+1)*(ratioDen*otherScale)) :
    inclusive f beforeL beforeU-comparator < 0 ∧
      0 < inclusive f afterL afterU-comparator := by
  have hStep := reversal_scaled f otherScale hEnter hLeave
  have hSign := signs_from_before_bracket hScale hLow hHigh
  exact ⟨hSign.1, by have hp := hSign.2; omega⟩

end NativeReversal

#print axioms BoundaryEvents.step_right
#print axioms BoundaryEvents.step_left
#print axioms BoundaryEvents.inclusive_step_right
#print axioms BoundaryEvents.inclusive_step_left
#print axioms BoundaryEvents.sweep_step
#print axioms BoundaryEvents.subtract_constant
#print axioms BoundaryEvents.constant_between
#print axioms BoundaryEvents.scan_length
#print axioms BoundaryEvents.scan_prefix
#print axioms BoundaryEvents.scan_checkpoints
#print axioms BoundaryEvents.mem_scan_iff
#print axioms BoundaryEvents.extrema_from_scan
#print axioms BoundaryEvents.weight_split
#print axioms BoundaryEvents.factorized_delta
#print axioms BoundaryEvents.complete_from_rows
#print axioms BoundaryEvents.Checks.events_complete
#print axioms BoundaryEvents.Checks.tied_products
#print axioms BoundaryEvents.Checks.scan_fixture
#print axioms BoundaryEvents.Checks.entire_fixture
#print axioms BoundaryEvents.Checks.missing_tie_rejected
#print axioms BoundaryEvents.Checks.signed_and_zero_width
#print axioms NativeReversal.archived_coordinates
#print axioms NativeReversal.exact_local_factors
#print axioms NativeReversal.reversal_scaled
#print axioms NativeReversal.signs_from_before_bracket
#print axioms NativeReversal.conditional_sign_reversal
