import SignedWindow
import FiberLane19
import FiberLane57
import FiberLane76
import FiberLane133
import FiberLane171
import FiberLane228
import FiberLane247
import FiberLane285

namespace NativeD13Sign17

open RouteKernel StockCover

-- The closed checks inspect a full 323-lane table using kernel evaluation.
set_option maxRecDepth 5000
set_option maxHeartbeats 8000000

def actualRoutes : List Route := routes primeFloor orders

def lateGates : List (Nat × List Nat) := allGates.drop 3

def actualRows : List (List Nat) := incidence 323 firstU stepU lateGates actualRoutes

def actualEdges : List (List Nat) := projectEdges actualRoutes actualRows

theorem gate_table :
    gates.all Gate.checkInverses = true ∧ gates.map Gate.prime = [7,11,13,17,19] ∧
      gates.map Gate.residues = expectedGates := by
  decide +kernel

theorem rule_table : actualRoutes = expectedRoutes ∧ actualRoutes.length = 27 := by
  decide +kernel

theorem window_and_period :
    lowU ≤ firstU ∧ firstU < lowU + stepU ∧
    firstU + stepU*(nativeSize-1) ≤ highU ∧ highU < firstU + stepU*nativeSize ∧
    actualRoutes.all (fun r => decide (r.floor < lowU ∧ r.modulus ∣ stepU*323)) = true ∧
    lateGates.all (fun g => decide (g.1 ∣ stepU*323)) = true := by
  decide +kernel

theorem actual_incidence :
    checkIncidence 323 firstU stepU lateGates actualRoutes expectedIncidence = true := by
  decide +kernel

theorem lanes_of_matching_index (x : Nat) (r : Route) (hr : r ∈ actualRoutes)
    (hLocal : gatesAt lateGates firstU stepU x = true)
    (hOrder : routeAt r firstU stepU x = true) :
    x % 323 ∈ compatibleLanes 323 firstU stepU lateGates r := by
  have hPeriod := window_and_period.2.2.2.2
  refine index_projects 323 firstU stepU x lateGates r (by decide) ?_ ?_ hLocal hOrder
  · intro gate hGate
    exact of_decide_eq_true (List.all_eq_true.mp hPeriod.2 gate hGate)
  · exact (of_decide_eq_true (List.all_eq_true.mp hPeriod.1 r hr)).2

def validWitness (lane actual : Nat) : Bool :=
  (actual % 323 == lane) && decide (actual < nativeSize) &&
    gatesAt allGates firstU stepU actual &&
    decide ((actualRoutes.filter (fun r => routeAt r firstU stepU actual)) =
      (actualRoutes.filter (fun r => routeAt r firstU stepU lane)))

theorem early_lifts :
    earlyWitnesses.map Prod.fst = laneUnion 323 expectedIncidence ∧
    earlyWitnesses.all (fun (lane, actual) => validWitness lane actual) = true := by
  decide +kernel

theorem live_lane_has_native_index (lane : Nat) (r : Route) (hr : r ∈ actualRoutes)
    (hl : lane ∈ compatibleLanes 323 firstU stepU lateGates r) :
    ∃ x, x < nativeSize ∧ x % 323 = lane ∧
      gatesAt allGates firstU stepU x = true ∧ routeAt r firstU stepU x = true := by
  have hRows : actualRows = expectedIncidence := (checkIncidence_iff _ _ _ _ _ _).mp actual_incidence
  have hRow : compatibleLanes 323 firstU stepU lateGates r ∈ actualRows :=
    List.mem_map_of_mem hr
  rw [hRows] at hRow
  have hLane := List.mem_filter.mp hl
  have hUnion : lane ∈ laneUnion 323 expectedIncidence :=
    List.mem_filter.mpr ⟨hLane.1, List.any_eq_true.mpr ⟨_, hRow, List.contains_iff_mem.mpr hl⟩⟩
  rw [← early_lifts.1] at hUnion
  obtain ⟨⟨k, x⟩, hMem, hk⟩ := List.mem_map.mp hUnion
  change k = lane at hk
  subst k
  have hW : validWitness lane x = true := List.all_eq_true.mp early_lifts.2 (lane, x) hMem
  simp only [validWitness, Bool.and_eq_true_iff, beq_iff_eq, decide_eq_true_eq, and_assoc] at hW
  obtain ⟨hResidue, hBound, hGates, hExact⟩ := hW
  have hPass := (Bool.and_eq_true_iff.mp hLane.2).2
  have hRule : r ∈ actualRoutes.filter (fun route => routeAt route firstU stepU lane) :=
    List.mem_filter.mpr ⟨hr, hPass⟩
  rw [← hExact] at hRule
  exact ⟨x, hBound, hResidue, hGates, (List.mem_filter.mp hRule).2⟩

def actualFibers : List (Nat × List Nat) :=
  (laneUnion 323 expectedIncidence).map fun lane => (lane, earlyFiber lane)

private theorem exactLanes :
    laneUnion 323 expectedIncidence = [19, 57, 76, 133, 171, 228, 247, 285] := by
  decide +kernel

theorem fiber_table :
    actualFibers = expectedFibers ∧
    expectedFibers.map (fun row => row.2.length) = List.replicate 8 288 ∧
    (expectedFibers.map (fun row => row.2.length)).sum = 2304 := by
  refine ⟨?_, by decide +kernel⟩
  rw [actualFibers, exactLanes]
  change [(19, earlyFiber 19), (57, earlyFiber 57), (76, earlyFiber 76), (133, earlyFiber 133), (171, earlyFiber 171), (228, earlyFiber 228), (247, earlyFiber 247), (285, earlyFiber 285)] = expectedFibers
  rw [fiber19, fiber57, fiber76, fiber133, fiber171, fiber228, fiber247, fiber285] <;> rfl

/-- Exact fiber of the early prefix reads within one period, with parameters in [0,1001). -/
theorem early_fiber_iff (lane x : Nat) (hLane : lane < 323) :
    (x < 323323 ∧ x % 323 = lane ∧ gatesAt earlyGates firstU stepU x = true) ↔
      ∃ t ∈ earlyFiber lane, x = lane + 323*t := by
  constructor
  · rintro ⟨hBound, hResidue, hPass⟩
    have hDecomp := Nat.mod_add_div x 323
    rw [hResidue] at hDecomp
    refine ⟨x/323, List.mem_filter.mpr ⟨List.mem_range.mpr (by omega), ?_⟩, hDecomp.symm⟩
    rwa [hDecomp]
  · rintro ⟨t, hMem, rfl⟩
    have h := List.mem_filter.mp hMem
    have ht := List.mem_range.mp h.1
    refine ⟨by omega, ?_, h.2⟩
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hLane]

theorem full_prefix_fiber_iff (lane x : Nat) (r : Route) (hr : r ∈ actualRoutes)
    (hl : lane ∈ compatibleLanes 323 firstU stepU lateGates r) :
    (x < 323323 ∧ x % 323 = lane ∧ gatesAt allGates firstU stepU x = true ∧
        routeAt r firstU stepU x = true) ↔
      ∃ t ∈ earlyFiber lane, x = lane + 323*t := by
  have hLane := List.mem_range.mp (List.mem_filter.mp hl).1
  have hAllowed := Bool.and_eq_true_iff.mp (List.mem_filter.mp hl).2
  have hPeriod := window_and_period.2.2.2.2
  have hJoin : gatesAt allGates firstU stepU x =
      (gatesAt earlyGates firstU stepU x && gatesAt lateGates firstU stepU x) := by
    calc
      gatesAt allGates firstU stepU x = gatesAt (earlyGates ++ lateGates) firstU stepU x := by
        rw [show earlyGates ++ lateGates = allGates from List.take_append_drop _ _]
      _ = _ := by simp only [gatesAt, List.all_append]
  constructor
  · rintro ⟨hBound, hResidue, hAll, _⟩
    exact (early_fiber_iff lane x hLane).mp
      ⟨hBound, hResidue, (Bool.and_eq_true_iff.mp (hJoin ▸ hAll)).1⟩
  · intro h
    obtain ⟨hBound, hResidue, hEarly⟩ := (early_fiber_iff lane x hLane).mpr h
    refine ⟨hBound, hResidue, ?_, ?_⟩
    · rw [hJoin]
      apply Bool.and_eq_true_iff.mpr
      refine ⟨hEarly, List.all_eq_true.mpr ?_⟩
      intro gate hm
      change gate.2.contains ((firstU + stepU*x) % gate.1) = true
      rw [affine_mod_period _ _ 323 x _ (of_decide_eq_true (List.all_eq_true.mp hPeriod.2 gate hm)), hResidue]
      exact List.all_eq_true.mp hAllowed.1 gate hm
    · unfold routeAt at hAllowed ⊢
      rw [affine_mod_period _ _ 323 x _ (of_decide_eq_true (List.all_eq_true.mp hPeriod.1 r hr)).2, hResidue]
      exact hAllowed.2

theorem edges_exact : actualEdges = expectedEdges ∧ expectedEdges = [[30,31],[31,33]] := by
  have hRows := (checkIncidence_iff _ _ _ _ _ _).mp actual_incidence
  change actualRows = _ at hRows
  rw [actualEdges, hRows]
  decide +kernel

theorem native_cover : checkCover stock actualEdges selected = true ∧ selected = [31] := by
  rw [edges_exact.1]
  decide +kernel

theorem block31_bits : stockBits = 3635 ∧
    2^(stockBits-1) ≤ combinedModulus stock selected ∧
    combinedModulus stock selected < 2^stockBits := by
  decide +kernel

/-- Omit the compatible route with edge [31,33], keeping the preceding row indices intact. -/
def missedRoute : List (List Nat) := expectedIncidence.set 19 []

theorem omitted_route_rejected :
    checkIncidence 323 firstU stepU lateGates actualRoutes missedRoute = false := by
  have hRows := (checkIncidence_iff _ _ _ _ _ _).mp actual_incidence
  simp only [checkIncidence, hRows]
  decide +kernel

theorem missed_route_false_cover :
    laneUnion 323 missedRoute = laneUnion 323 expectedIncidence ∧
    checkCover stock (projectEdges actualRoutes missedRoute) [30] = true ∧
    checkCover stock actualEdges [30] = false := by
  rw [edges_exact.1]
  decide +kernel

end NativeD13Sign17
