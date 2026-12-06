import FractionalStrict

namespace MultiLabel.StrictControls

open SignedSupport (moment support integral)

def counts (b0 b1 : Rat) : Nat → Rat
  | 0 => b0
  | 1 => b1
  | _ => 0

def zeroAtom : Row Nat := ⟨0, 3, counts 0 0⟩
def firstIsolated : Row Nat := ⟨1, 1, counts 1 0⟩
def secondIsolated : Row Nat := ⟨2, 1, counts 0 2⟩
def firstBridged : Row Nat := ⟨1, 1, counts 0 1⟩
def bridgeAtom : Row Nat := ⟨2, 1, counts 1 1⟩

def disconnected : List (Row Nat) := [zeroAtom, firstIsolated, secondIsolated]
def bridged : List (Row Nat) := [zeroAtom, firstBridged, bridgeAtom]

def active : List Nat := [0, 1]
def ids : List Nat := [0, 1, 2]

theorem disconnected_valid : Valid ids disconnected := by
  intro r hr
  simp only [disconnected, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl
  all_goals
    refine ⟨by decide +kernel, ?_, by decide +kernel⟩
    intro i hi
    simp only [ids, List.mem_cons, List.not_mem_nil, or_false] at hi
    rcases hi with rfl | rfl | rfl <;> decide +kernel

theorem bridged_valid : Valid ids bridged := by
  intro r hr
  simp only [bridged, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl
  all_goals
    refine ⟨by decide +kernel, ?_, by decide +kernel⟩
    intro i hi
    simp only [ids, List.mem_cons, List.not_mem_nil, or_false] at hi
    rcases hi with rfl | rfl | rfl <;> decide +kernel

theorem same_totals :
    whole disconnected = whole bridged ∧ integral (whole bridged) (fun _ => 1) = 5 ∧
    support (whole bridged) = 2 ∧ moment (whole bridged) 1 = 3 ∧ moment (whole bridged) 2 = 5 ∧
    ids.map (fun i => moment (cell disconnected i) 1) = [1, 2, 0] ∧
    ids.map (fun i => moment (cell bridged i) 1) = [1, 2, 0] := by
  decide +kernel

theorem disconnected_values :
    ids.map (fractionalScores disconnected) = [1, 1 / 2, 0] ∧
    momentMatrix disconnected 0 1 = 0 ∧
    pairedEnergy ids (momentMatrix disconnected) (fractionalScores disconnected) = 0 ∧
    fractionalSupport ids disconnected = 2 ∧
    matrixForm ids (momentMatrix disconnected) (fractionalScores disconnected) = 2 ∧
    scoreRatio ids disconnected (fractionalScores disconnected) = 2 := by
  decide +kernel

theorem disconnected_scan_false :
    edgeScan ids (momentMatrix disconnected) (fractionalScores disconnected) = false := by
  decide +kernel

theorem disconnected_criterion :
    ¬ SeparatingEdge ids (momentMatrix disconnected) (fractionalScores disconnected) ∧
      scoreRatio ids disconnected (fractionalScores disconnected) = fractionalSupport ids disconnected := by
  refine ⟨?_, ?_⟩
  · intro he
    have h := (edge_scan_true ids _ _).mpr he
    rw [disconnected_scan_false] at h
    contradiction
  · apply (ratio_equal_iff ids disconnected disconnected_valid (by decide +kernel)).mpr
    exact (energy_zero_iff ids _ _ (moment_matrix_nonneg ids disconnected disconnected_valid)).mp
      disconnected_values.2.2.1

theorem bridge_witness :
    SeparatingEdge ids (momentMatrix bridged) (fractionalScores bridged) := by
  refine ⟨0, by decide +kernel, 1, by decide +kernel, ?_, by decide +kernel⟩
  exact overlap_positive_of_row ids bridged bridged_valid 0 1
    (by decide +kernel) (by decide +kernel) bridgeAtom
    (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self))
    (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem bridge_values :
    ids.map (fractionalScores bridged) = [1 / 2, 2 / 3, 0] ∧
    momentMatrix bridged 0 1 = 1 ∧
    pairedEnergy ids (momentMatrix bridged) (fractionalScores bridged) = 1 / 36 ∧
    fractionalSupport ids bridged = 11 / 6 ∧
    matrixForm ids (momentMatrix bridged) (fractionalScores bridged) = 65 / 36 ∧
    linearSupport ids bridged (fractionalScores bridged) = 67 / 36 ∧
    scoreRatio ids bridged (fractionalScores bridged) = 121 / 65 := by
  decide +kernel

theorem bridge_certified_strict :
    fractionalSupport ids bridged < scoreRatio ids bridged (fractionalScores bridged) ∧
      (1 / 36 : Rat) ≤ linearSupport ids bridged (fractionalScores bridged) -
        fractionalSupport ids bridged := by
  constructor
  · exact (ratio_strict_iff ids bridged bridged_valid (by decide +kernel)).mpr bridge_witness
  · have he := single_edge_gain ids bridged bridged_valid 0 1
      (by decide +kernel) (by decide +kernel) (by decide +kernel)
    have hv : edgeTerm (momentMatrix bridged) (fractionalScores bridged) 0 1 = 1 / 36 := by
      decide +kernel
    rwa [hv] at he

theorem zero_component :
    ids.map (momentMatrix bridged 2) = [0, 0, 0] ∧
    ids.map (fun i => momentMatrix bridged i 2) = [0, 0, 0] ∧
    fractionalScores bridged 2 = 0 ∧
    edgeScan active (momentMatrix bridged) (fractionalScores bridged) =
      edgeScan ids (momentMatrix bridged) (fractionalScores bridged) ∧
    scoreRatio active bridged (fractionalScores bridged) =
      scoreRatio ids bridged (fractionalScores bridged) := by
  decide +kernel

end MultiLabel.StrictControls
