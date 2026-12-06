import MixedSync
import NativeMixedData

namespace MixedSync.Checks

open NativeData

private def odd (v : Nat) : Bool := decide (v % 2 = 1)

private def marks (c : Control) (inward : Bool) : List (Nat × Nat × Nat) :=
  if inward then c.incoming else c.outgoing

private def atDepth (c : Control) (p : Nat) (inward : Bool) : Nat :=
  ((marks c inward).find? (fun m => m.1 == p)).map (fun m => m.2.1) |>.getD 0

private def row (c : Control) (clock : Nat × Nat × Int) : Row Bool :=
  ⟨clock.2.1, atDepth c clock.1, odd, fun b => decide (clock.2.1+1 ≤ atDepth c clock.1 b)⟩

private def syncRows (c : Control) : List (Row Bool) := clocks.map (row c)

private def unsynced (c : Control) (b : Bool) : Bool :=
  (marks c b).any fun m => !(clocks.any fun p => p.1 == m.1) && odd m.2.1

private def fixtureCheck (c : Control) : Bool :=
  decide (c.enter-c.out = width) &&
  (syncRows c).all (fun r => decide (min (r.depth false) r.cap = min (r.depth true) r.cap)) &&
  decide (mixedStep (syncRows c) (unsynced c) false true = c.expected) &&
  decide (literalStep (syncRows c) (unsynced c) false true = c.expected)

theorem native_width_control :
    ((103 : Int) ∣ width) ∧ ((103*823 : Int) ∣ width) ∧ ¬ ((103*823^2 : Int) ∣ width) ∧
    ((79 : Int) ∣ width) ∧ ¬ ((79*6163 : Int) ∣ width) := by decide +kernel

theorem native_controls :
    [highRestores,unsyncedVeto,commonLow,thirdLayer,jointHigh].all fixtureCheck = true := by
  decide +kernel

theorem native_common_low :
    highSeen (syncRows commonLow) false = false ∧ highSeen (syncRows commonLow) true = false ∧
    clippedOR (syncRows commonLow) false = true ∧ clippedOR (syncRows commonLow) true = true ∧
    bit (unsynced commonLow false) - bit (unsynced commonLow true) = 1 ∧
    literalStep (syncRows commonLow) (unsynced commonLow) false true = 0 := by decide +kernel

theorem native_unsynced_mask :
    highSeen (syncRows unsyncedVeto) true = true ∧ unsynced unsyncedVeto true = true ∧
    bit (literalOR (syncRows unsyncedVeto) true) - bit (clippedOR (syncRows unsyncedVeto) true) = -1 ∧
    repair (syncRows unsyncedVeto) (unsynced unsyncedVeto true) true = 0 := by decide +kernel

theorem native_joint_high :
    ((syncRows jointHigh).filter (fun r => r.hit false)).map Row.cap = [2] ∧
    ((syncRows jointHigh).filter (fun r => r.hit true)).map Row.cap = [1] ∧
    retainedOR (syncRows jointHigh) false = true ∧
    repair (syncRows jointHigh) (unsynced jointHigh false) false = 0 ∧
    repair (syncRows jointHigh) (unsynced jointHigh true) true = -1 := by decide +kernel

private def omittedRow : Row Bool :=
  { row highRestores (6163,1,79) with hit := fun _ => false }

private def omittedRows : List (Row Bool) := [row highRestores (823,2,103), omittedRow]

theorem native_missing_child :
    highSeen omittedRows true = false ∧
    mixedStep omittedRows (unsynced highRestores) false true = 0 ∧
    literalStep omittedRows (unsynced highRestores) false true = 1 ∧
    ¬ NextSound omittedRows true := by
  refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
  intro hs
  have hb := hs omittedRow (by simp [omittedRows]) rfl
  exact (by decide +kernel : ¬ omittedRow.depth true ≤ omittedRow.cap) hb

private def nonParity : Row Bool :=
  ⟨1, fun b => if b then 1 else 2, fun d => decide (d = 2), fun b => !b⟩

theorem arbitrary_row_veto :
    mixedStep [nonParity] (fun _ => false) false true = 1 ∧
    literalStep [nonParity] (fun _ => false) false true = 1 := by decide +kernel

end MixedSync.Checks

#print axioms MixedSync.next_sound_of_exact
#print axioms MixedSync.common_or
#print axioms MixedSync.miss_or
#print axioms MixedSync.select_exact
#print axioms MixedSync.repair_formula
#print axioms MixedSync.repair_miss
#print axioms MixedSync.repair_retained
#print axioms MixedSync.repair_unsynced
#print axioms MixedSync.mixed_exact
#print axioms MixedSync.all_miss_step
#print axioms MixedSync.outside_event_union
#print axioms MixedSync.clipped_eq_of_thresholds
#print axioms MixedSync.clips_of_periods
#print axioms MixedSync.mixed_exact_at_width
#print axioms MixedSync.Checks.native_width_control
#print axioms MixedSync.Checks.native_controls
#print axioms MixedSync.Checks.native_common_low
#print axioms MixedSync.Checks.native_unsynced_mask
#print axioms MixedSync.Checks.native_joint_high
#print axioms MixedSync.Checks.native_missing_child
#print axioms MixedSync.Checks.arbitrary_row_veto
