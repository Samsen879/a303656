import LinearSupport

namespace MultiLabel.EnergyControls

open SignedSupport (moment support)

def zeroAtom : Row Nat := ⟨0, 2, fun _ => 0⟩
def equalAtom : Row Nat := ⟨3, 1, fun i => if i < 3 then 1 else 0⟩
def unequalAtom : Row Nat := ⟨6, 1, fun
  | 0 => 3
  | 1 => 2
  | 2 => 1
  | _ => 0⟩
def rows : List (Row Nat) := [zeroAtom, equalAtom, unequalAtom]

def three : List Nat := [0, 1, 2]
def four : List Nat := [0, 1, 2, 3]

def signedScore : Nat → Rat
  | 0 => -1
  | 1 => 0
  | 2 => 2
  | _ => 11

def inactiveContrast (i : Nat) : Rat := if i = 3 then -7 else 2

theorem three_valid : Valid three rows := by
  intro r hr
  simp only [rows, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl
  all_goals
    refine ⟨by decide +kernel, ?_, by decide +kernel⟩
    intro i hi
    simp only [three, List.mem_cons, List.not_mem_nil, or_false] at hi
    rcases hi with rfl | rfl | rfl <;> decide +kernel

theorem four_valid : Valid four rows := by
  intro r hr
  simp only [rows, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl
  all_goals
    refine ⟨by decide +kernel, ?_, by decide +kernel⟩
    intro i hi
    simp only [four, List.mem_cons, List.not_mem_nil, or_false] at hi
    rcases hi with rfl | rfl | rfl | rfl <;> decide +kernel

theorem exact_matrix :
    three.map (fun i => three.map (momentMatrix rows i)) =
      [[10, 7, 4], [7, 5, 3], [4, 3, 2]] ∧
    three.map (rowSum three (momentMatrix rows)) = [21, 15, 9] := by
  decide +kernel

theorem nonconstant_energy :
    pairedEnergy three (momentMatrix rows) signedScore = 55 ∧
    matrixForm three (laplacian three (momentMatrix rows)) signedScore = 55 ∧
    0 < pairedEnergy three (momentMatrix rows) signedScore := by
  decide +kernel

theorem constant_and_null :
    pairedEnergy three (momentMatrix rows) (fun _ => 2) = 0 ∧
    inactiveContrast 0 ≠ inactiveContrast 3 ∧
    pairedEnergy four (momentMatrix rows) inactiveContrast = 0 := by
  decide +kernel

theorem zero_component :
    four.map (momentMatrix rows 3) = [0, 0, 0, 0] ∧
    moment (cell rows 3) 1 = 0 ∧ moment (cell rows 3) 2 = 0 ∧
    fractionalScores rows 3 = 0 ∧
    pairedEnergy four (momentMatrix rows) signedScore = pairedEnergy three (momentMatrix rows) signedScore ∧
    linearSupport four rows (fractionalScores rows) = linearSupport three rows (fractionalScores rows) ∧
    fractionalSupport four rows = fractionalSupport three rows := by
  decide +kernel

theorem zero_atom : score four signedScore zeroAtom = 0 ∧ support (whole [zeroAtom]) = 0 := by
  decide +kernel

theorem exact_certificates :
    three.map (fractionalScores rows) = [4 / 21, 1 / 5, 2 / 9] ∧
    fractionalSupport three rows = 569 / 315 ∧
    linearSupport three rows (fractionalScores rows) = 35969 / 19845 ∧
    pairedEnergy three (momentMatrix rows) (fractionalScores rows) = 122 / 19845 ∧
    support (whole rows) = 2 := by
  decide +kernel

theorem strict_comparison :
    (569 / 315 : Rat) < 35969 / 19845 ∧ (35969 / 19845 : Rat) ≤ support (whole rows) := by
  have h := (fractional_le_linear_le_support three rows three_valid).2
  exact ⟨by decide +kernel, by simpa only [exact_certificates.2.2.1] using h⟩

theorem exact_ratio :
    scoreRatio three rows (fractionalScores rows) = 323761 / 178625 ∧
      linearSupport three rows (fractionalScores rows) < scoreRatio three rows (fractionalScores rows) := by
  decide +kernel

theorem ratio_comparison :
    fractionalSupport three rows ≤ scoreRatio three rows (fractionalScores rows) ∧
      scoreRatio three rows (fractionalScores rows) ≤ support (whole rows) :=
  fractional_le_ratio_le_support three rows three_valid (by decide +kernel)

end MultiLabel.EnergyControls
