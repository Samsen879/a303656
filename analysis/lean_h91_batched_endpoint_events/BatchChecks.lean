import BatchEvents
import NativePair

namespace BatchEvents.Checks

open BoundaryEvents NativePair

private def nativeL : Int := -1000000000000000
private def nativeR : Int := 1000000000000000
private def pair := endpointEvents nativeL nativeR [departed] [arrived]

theorem native_pair_coordinates :
    departed = nativeL+atShift-1 ∧ arrived = nativeR+atShift ∧
    pair = [⟨atShift,1⟩,⟨atShift,-1⟩] := by decide +kernel

theorem native_pair_scan :
    net pair atShift = 0 ∧ keys pair (atShift-1) 1 = [] ∧
    prefixValue pair (atShift-1) previousValue atShift = reportedValue ∧
    batchScan pair (atShift-1) previousValue 1 = [72] ∧
    batchScan pair.reverse (atShift-1) previousValue 1 = [72] := by decide +kernel

theorem false_sequential_extrema :
    (scan previousValue [1,-1]).max? = some 73 ∧
    (scan previousValue [-1,1]).min? = some 71 ∧
    (batchScan pair (atShift-1) previousValue 1).min? = some 72 ∧
    (batchScan pair (atShift-1) previousValue 1).max? = some 72 := by decide +kernel

/-- Apply the arithmetic to the original predicate given the reported endpoint bits. -/
theorem native_pair_conditional (blocked : Int → Bool) (offset : Int)
    (hDepart : blocked departed = true) (hArrive : blocked arrived = true)
    (hPrev : state blocked nativeL nativeR offset (atShift-1) = previousValue) :
    state blocked nativeL nativeR offset atShift = reportedValue := by
  have h := state_step blocked (by decide : nativeL ≤ nativeR) offset atShift
  rw [← native_pair_coordinates.1,← native_pair_coordinates.2.1,hDepart,hArrive,hPrev] at h
  exact h

private def smallBlocked (x : Int) : Bool := decide (x = -3 ∨ x = -1 ∨ x = 0 ∨ x = 3)
private def smallDepart : List Int := [-3,-1,0]
private def smallArrive : List Int := [-1,0,3]
private def smallEvents := endpointEvents (-1) 0 smallDepart smallArrive

theorem small_masks : ExactMasks smallBlocked (-1) 0 (-2) 5 smallDepart smallArrive := by
  refine ⟨by decide +kernel,by decide +kernel,?_⟩
  intro t ht
  have h : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl <;> decide +kernel

theorem small_complete_scan :
    keys smallEvents (-2) 5 = [1,2,3,4] ∧
    batchScan smallEvents (-2) (state smallBlocked (-1) 0 0 (-2)) 5 = [1,0,1,2,1] ∧
    batchScan smallEvents.reverse (-2) (state smallBlocked (-1) 0 0 (-2)) 5 = [1,0,1,2,1] ∧
    batchScan smallEvents (-2) 1 0 = [1] ∧
    ¬ ExactMasks smallBlocked (-1) 0 (-2) 5 smallDepart [0,3] := by
  refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
  intro h
  have h₀ := (h.2.2 0 (by decide)).2
  exact (by decide +kernel : ¬ (decide ((-1 : Int) ∈ [0,3]) = smallBlocked (-1))) h₀

theorem small_interior_anchor :
    state smallBlocked (-1) 0 2 (-2) =
      0-prefixValue smallEvents (-2) 0 2 := by
  exact left_value_from_anchor (by decide) small_masks 2 4 (by decide)

theorem small_exact_extrema :
    (∀ s : Int, -2 ≤ s → s ≤ 3 →
      0 ≤ state smallBlocked (-1) 0 0 s ∧ state smallBlocked (-1) 0 0 s ≤ 2) ∧
    (∃ s : Int, -2 ≤ s ∧ s ≤ 3 ∧ state smallBlocked (-1) 0 0 s = 0) ∧
    (∃ s : Int, -2 ≤ s ∧ s ≤ 3 ∧ state smallBlocked (-1) 0 0 s = 2) := by
  obtain ⟨lo,hi,hlo,hhi,hb,hl,hh⟩ := window_scan_extrema (by decide) small_masks 0
  have hlo' : lo = 0 := Option.some.inj (hlo.symm.trans (by decide +kernel))
  have hhi' : hi = 2 := Option.some.inj (hhi.symm.trans (by decide +kernel))
  subst lo
  subst hi
  exact ⟨hb,hl,hh⟩

end BatchEvents.Checks

#print axioms BoundaryEvents.inclusive_step_right
#print axioms BoundaryEvents.scan_checkpoints
#print axioms BoundaryEvents.mem_scan_iff
#print axioms BoundaryEvents.extrema_from_scan
#print axioms BatchEvents.net_perm
#print axioms BatchEvents.prefix_perm
#print axioms BatchEvents.prefix_at_start
#print axioms BatchEvents.prefix_step
#print axioms BatchEvents.net_endpoints
#print axioms BatchEvents.state_step
#print axioms BatchEvents.keys_mem
#print axioms BatchEvents.keys_complete
#print axioms BatchEvents.batch_scan_congr
#print axioms BatchEvents.batch_scan_perm
#print axioms BatchEvents.cancel_pair
#print axioms BatchEvents.batch_scan_prefixes
#print axioms BatchEvents.offset_prefix_exact
#print axioms BatchEvents.left_value_from_anchor
#print axioms BatchEvents.window_scan_values
#print axioms BatchEvents.window_scan_extrema
#print axioms BatchEvents.Checks.native_pair_coordinates
#print axioms BatchEvents.Checks.native_pair_scan
#print axioms BatchEvents.Checks.false_sequential_extrema
#print axioms BatchEvents.Checks.native_pair_conditional
#print axioms BatchEvents.Checks.small_masks
#print axioms BatchEvents.Checks.small_complete_scan
#print axioms BatchEvents.Checks.small_interior_anchor
#print axioms BatchEvents.Checks.small_exact_extrema
