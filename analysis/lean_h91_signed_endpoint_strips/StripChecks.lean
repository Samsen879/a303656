import GateAtom
import NativeStripData

namespace StripDelta.Checks

open AffineCycle SignedGate NativeData

theorem signed_geometry_controls :
    (added ⟨-3,0⟩ ⟨0,2⟩).points = [1,2] ∧
    (removed ⟨-3,0⟩ ⟨0,2⟩).points = [-3,-2,-1] ∧
    (added ⟨-3,-2⟩ ⟨4,5⟩).points = [4,5] ∧
    (removed ⟨-3,-2⟩ ⟨4,5⟩).points = [-3,-2] ∧
    (added ⟨-1,4⟩ ⟨5,1⟩).points = [] ∧
    (removed ⟨-1,4⟩ ⟨5,1⟩).points = [-1,0,1,2,3,4] ∧
    (added ⟨5,1⟩ ⟨-1,4⟩).points = [-1,0,1,2,3,4] ∧
    (removed ⟨5,1⟩ ⟨8,3⟩).points = [] ∧
    (removed ⟨0,3⟩ ⟨1,3⟩).points = [0] ∧
    (added ⟨2,2⟩ ⟨2,2⟩).points = [] := by decide +kernel

private def exampleGate : Gate := ⟨-5,6,1,15⟩

theorem checked_gate_controls :
    gateDelta exampleGate 3 ⟨-29,1⟩ ⟨1,30⟩ = some (-1) ∧
    gateDelta exampleGate 3 ⟨1,30⟩ ⟨-29,1⟩ = some 1 ∧
    gateDelta exampleGate 1 ⟨-29,1⟩ ⟨1,30⟩ = none ∧
    gateDelta ⟨-5,6,0,15⟩ 1 ⟨-29,1⟩ ⟨1,30⟩ = some 0 ∧
    gateDelta ⟨-5,6,1,3⟩ 0 ⟨-29,1⟩ ⟨1,37⟩ = some 1 ∧
    gateDelta exampleGate 1 ⟨1,30⟩ ⟨1,30⟩ = some 0 := by decide +kernel

theorem checked_gate_count_transfer :
    (count (GatePred exampleGate) ⟨1,30⟩ : Int) = 1 := by
  have h := gate_delta_sound checked_gate_controls.1
  have anchor : count (GatePred exampleGate) ⟨-29,1⟩ = 2 := by decide +kernel
  rw [anchor] at h
  exact h

def nativeOld : Window := ⟨oldLo,oldHi⟩
def nativeNew : Window := ⟨newLo,newHi⟩

theorem native_strips :
    (added nativeOld nativeNew).points = [newHi] ∧
    (removed nativeOld nativeNew).points = [oldLo] := by decide +kernel

def ShellVeto (s : Shell) (x : Int) : Prop :=
  Congr s.parentPeriod x s.parentResidue ∧ ¬ Congr s.childPeriod x s.childResidue

instance (s : Shell) (x : Int) : Decidable (ShellVeto s x) :=
  inferInstanceAs (Decidable
    (Congr s.parentPeriod x s.parentResidue ∧ ¬ Congr s.childPeriod x s.childResidue))

/-- The actual two shell flags are distinct, but they veto only one added address. -/
theorem native_overlap_control :
    count (ShellVeto p823) ⟨newHi,newHi⟩ = 1 ∧
    count (ShellVeto p1439) ⟨newHi,newHi⟩ = 1 ∧
    count (fun x => ShellVeto p823 x ∨ ShellVeto p1439 x) ⟨newHi,newHi⟩ = 1 ∧
    count (fun x => ShellVeto p823 x ∨ ShellVeto p1439 x) ⟨oldLo,oldLo⟩ = 0 ∧
    delta (fun x => ¬ (ShellVeto p823 x ∨ ShellVeto p1439 x)) nativeOld nativeNew = -1 :=
  by decide +kernel

/-- Endpoint premises suffice for the original point predicate, without evaluating the anchor. -/
theorem native_endpoint_transfer (P : Int → Prop) [DecidablePred P]
    (passesDeparting : P oldLo) (failsArriving : ¬ P newHi) :
    (count P nativeNew : Int) = count P nativeOld - 1 := by
  have h := count_update P nativeOld nativeNew
  simpa [delta,strip_count_points,native_strips.1,native_strips.2,
    passesDeparting,failsArriving,Int.sub_eq_add_neg] using h

end StripDelta.Checks

#print axioms SignedGate.checked_count_sound
#print axioms StripDelta.difference_mem
#print axioms StripDelta.difference_sides_disjoint
#print axioms StripDelta.overlap_mem
#print axioms StripDelta.overlap_comm
#print axioms StripDelta.signed_strip_membership
#print axioms StripDelta.points_mem
#print axioms StripDelta.points_nodup
#print axioms StripDelta.strips_points_mem
#print axioms StripDelta.difference_points_nodup
#print axioms StripDelta.perm_of_nodup_membership
#print axioms StripDelta.strip_count_points
#print axioms StripDelta.count_decompose
#print axioms StripDelta.count_update
#print axioms StripDelta.delta_reverse
#print axioms StripDelta.count_empty
#print axioms StripDelta.update_from_counts
#print axioms StripDelta.gate_atom_sound
#print axioms StripDelta.gate_atom_for_predicate
#print axioms StripDelta.gate_strips_sound
#print axioms StripDelta.gate_delta_sound
#print axioms StripDelta.gate_delta_reverse
#print axioms StripDelta.veto_union_exact
#print axioms StripDelta.Checks.signed_geometry_controls
#print axioms StripDelta.Checks.checked_gate_controls
#print axioms StripDelta.Checks.checked_gate_count_transfer
#print axioms StripDelta.Checks.native_strips
#print axioms StripDelta.Checks.native_overlap_control
#print axioms StripDelta.Checks.native_endpoint_transfer
