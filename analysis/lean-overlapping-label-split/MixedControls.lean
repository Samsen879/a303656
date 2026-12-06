import LabelGaps

namespace MixedLabel.Controls

open SignedSupport (moment support)

def zeroRow : Sample := ⟨0, 0, 3⟩

def balanced : List Sample := [zeroRow, ⟨1, 1 / 2, 1⟩, ⟨3, 3 / 2, 1⟩]

def tilted : List Sample := [zeroRow, ⟨1, 1 / 4, 1⟩, ⟨3, 7 / 4, 1⟩]

theorem balanced_valid : Valid balanced := by
  intro r hr
  simp only [balanced, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl <;> decide +kernel

theorem tilted_valid : Valid tilted := by
  intro r hr
  simp only [tilted, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl <;> decide +kernel

theorem balanced_positive : PositiveCells balanced := by
  constructor <;> decide +kernel

theorem tilted_positive : PositiveCells tilted := by
  constructor <;> decide +kernel

def balancedCell : TwoCell.Split := twoCell balanced balanced_positive
def tiltedCell : TwoCell.Split := twoCell tilted tilted_positive

theorem same_first_inputs :
    whole balanced = whole tilted ∧ moment (whole tilted) 1 = 4 ∧
      balancedCell.mH = 2 ∧ balancedCell.mL = 2 ∧ tiltedCell.mH = 2 ∧ tiltedCell.mL = 2 ∧
      rho balanced = 1 / 2 ∧ rho tilted = 1 / 2 := by
  decide +kernel

theorem balanced_values :
    H balanced = 0 ∧ balancedCell.cauchyGap = 0 ∧ balancedCell.thirdGap = 0 ∧
      balancedCell.zH = 5 ∧ balancedCell.zL = 5 ∧
      moment (high balanced) 3 = 14 ∧ moment (low balanced) 3 = 14 ∧
      support (high balanced) = 1 ∧ support (low balanced) = 1 := by
  decide +kernel

theorem tilted_values :
    H tilted = 1 / 2 ∧ 0 < H tilted ∧ tiltedCell.cauchyGap = 8 / 495 ∧
      tiltedCell.thirdGap = 1 / 4 ∧ tiltedCell.zH = 11 / 2 ∧ tiltedCell.zL = 9 / 2 ∧
      moment (high tilted) 3 = 16 ∧ moment (low tilted) 3 = 12 ∧
      support (high tilted) = 5 / 6 ∧ support (low tilted) = 7 / 6 := by
  decide +kernel

theorem tilted_overlap : highShare ⟨1, 1 / 4, 1⟩ = 1 / 4 ∧ lowShare ⟨1, 1 / 4, 1⟩ = 3 / 4 ∧
    highShare ⟨3, 7 / 4, 1⟩ = 7 / 12 ∧ lowShare ⟨3, 7 / 4, 1⟩ = 5 / 12 := by
  decide +kernel

theorem zero_convention :
    high [zeroRow] = [⟨0, 0⟩] ∧ low [zeroRow] = [⟨0, 0⟩] ∧
      whole [zeroRow] = [⟨0, 3⟩] ∧ support (whole [zeroRow]) = 0 ∧
      support (whole tilted) = 2 ∧ moment (whole tilted) 2 = 10 ∧ moment (whole tilted) 3 = 28 := by
  decide +kernel

theorem tilted_proved_bounds : 160 / 99 ≤ support (whole tilted) ∧
    101 / 4 ≤ moment (whole tilted) 3 := by
  have hd : tiltedCell.m ^ 2 / tiltedCell.Z + tiltedCell.cauchyGap = 160 / 99 ∧
      tiltedCell.Z ^ 2 / tiltedCell.m + tiltedCell.thirdGap = 101 / 4 := by decide +kernel
  have h := original_floors tilted tilted_valid tilted_positive
  change tiltedCell.m ^ 2 / tiltedCell.Z + tiltedCell.cauchyGap ≤ _ ∧
    tiltedCell.Z ^ 2 / tiltedCell.m + tiltedCell.thirdGap ≤ _ at h
  simpa only [hd.1, hd.2] using h

end MixedLabel.Controls
