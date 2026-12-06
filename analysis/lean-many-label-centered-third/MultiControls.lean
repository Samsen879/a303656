import MultiThird

namespace MultiLabel.Controls

open SignedSupport (moment support)

def smallCounts : Nat → Rat
  | 0 => 1 / 12
  | 1 => 1 / 4
  | 2 => 2 / 3
  | _ => 0

def largeCounts : Nat → Rat
  | 0 => 5 / 4
  | 1 => 13 / 12
  | 2 => 2 / 3
  | _ => 0

def zeroAtom : Row Nat := ⟨0, 3, fun _ => 0⟩

def smallAtom : Row Nat := ⟨1, 1, smallCounts⟩

def largeAtom : Row Nat := ⟨3, 1, largeCounts⟩

def rows : List (Row Nat) := [zeroAtom, smallAtom, largeAtom]

def three : List Nat := [0, 1, 2]
def four : List Nat := [0, 1, 2, 3]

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

theorem three_moments :
    three.map (first rows) = [4 / 3, 4 / 3, 4 / 3] ∧
    three.map (second rows) = [23 / 6, 7 / 2, 8 / 3] ∧
    three.map (fun i => moment (cell rows i) 3) = [34 / 3, 10, 20 / 3] ∧
    three.map (fun i => support (cell rows i)) = [1 / 2, 11 / 18, 8 / 9] ∧
    moment (whole rows) 1 = 4 ∧ moment (whole rows) 2 = 10 ∧
    moment (whole rows) 3 = 28 := by
  decide +kernel

theorem three_overlap :
    three.map (share smallAtom) = [1 / 12, 1 / 4, 2 / 3] ∧
    three.map (share largeAtom) = [5 / 12, 13 / 36, 2 / 9] := by
  decide +kernel

theorem three_centered_terms :
    three.map (fun i => (second rows i - (5 / 2) * first rows i) ^ 2 / first rows i) =
      [3 / 16, 1 / 48, 1 / 3] ∧
      coarseThird rows = 25 ∧ fineThird three rows = 613 / 24 ∧
      centeredThird three rows = 13 / 24 := by
  decide +kernel

theorem three_certified_bound : (613 / 24 : Rat) ≤ moment (whole rows) 3 := by
  have h := centered_third_bound three rows three_valid (by decide +kernel)
  have he : coarseThird rows + centeredThird three rows = 613 / 24 := by decide +kernel
  rwa [he] at h

theorem zero_atom :
    four.map (share zeroAtom) = [0, 0, 0, 0] ∧
    whole [zeroAtom] = [⟨0, 3⟩] ∧ support (whole [zeroAtom]) = 0 ∧
    support (whole rows) = 2 := by
  decide +kernel

theorem zero_component :
    support (cell rows 3) = 0 ∧ first rows 3 = 0 ∧ second rows 3 = 0 ∧
      moment (cell rows 3) 3 = 0 ∧ fineThird four rows = fineThird three rows ∧
      centeredThird four rows = centeredThird three rows := by
  decide +kernel

theorem four_certified_gain : fineThird four rows - coarseThird rows = 13 / 24 := by
  rw [centered_third_identity four rows four_valid (by decide +kernel), zero_component.2.2.2.2.2]
  exact three_centered_terms.2.2.2

end MultiLabel.Controls
