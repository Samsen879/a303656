import MixedControls

open MixedLabel MixedLabel.Controls
open SignedSupport (moment support)

def main : IO Unit := do
  if ¬ (whole balanced = whole tilted ∧ balancedCell.mH = 2 ∧ tiltedCell.mH = 2 ∧
      balancedCell.mL = 2 ∧ tiltedCell.mL = 2 ∧
      H balanced = 0 ∧ balancedCell.cauchyGap = 0 ∧ balancedCell.thirdGap = 0 ∧
      H tilted = 1 / 2 ∧ tiltedCell.cauchyGap = 8 / 495 ∧ tiltedCell.thirdGap = 1 / 4 ∧
      support (high tilted) = 5 / 6 ∧ support (low tilted) = 7 / 6 ∧
      moment (high tilted) 3 = 16 ∧ moment (low tilted) 3 = 12 ∧
      high [zeroRow] = [⟨0, 0⟩] ∧ low [zeroRow] = [⟨0, 0⟩] ∧
      whole [zeroRow] = [⟨0, 3⟩]) then
    throw (IO.userError "Mixed-label replay failed")
  IO.println s!"Same whole sample and first masses ({tiltedCell.mL}, {tiltedCell.mH})."
  IO.println s!"Balanced H={H balanced} gives gaps {balancedCell.cauchyGap}, {balancedCell.thirdGap}."
  IO.println s!"Tilted H={H tilted} gives gaps {tiltedCell.cauchyGap}, {tiltedCell.thirdGap}."
  IO.println s!"Tilted support shares sum to {support (whole tilted)} and third contributions sum to {moment (whole tilted) 3}."
  IO.println "The weight-3 zero atom contributes zero to both support shares."
