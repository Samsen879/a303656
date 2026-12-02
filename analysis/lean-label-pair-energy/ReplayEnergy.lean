import EnergyControls

open MultiLabel MultiLabel.EnergyControls
open SignedSupport (support)

def main : IO Unit := do
  let M := momentMatrix rows
  let f := fractionalSupport three rows
  let l := linearSupport three rows (fractionalScores rows)
  let ratio := scoreRatio three rows (fractionalScores rows)
  if ¬ (pairedEnergy three M signedScore = 55 ∧
      matrixForm three (laplacian three M) signedScore = 55 ∧
      pairedEnergy three M (fun _ => 2) = 0 ∧
      pairedEnergy four M inactiveContrast = 0 ∧
      four.map (M 3) = [0, 0, 0, 0] ∧ fractionalScores rows 3 = 0 ∧
      pairedEnergy four M signedScore = 55 ∧
      f = 569 / 315 ∧ l = 35969 / 19845 ∧ l - f = 122 / 19845 ∧ ratio = 323761 / 178625 ∧
      linearSupport four rows (fractionalScores rows) = l ∧
      support (whole rows) = 2) then
    throw (IO.userError "Paired energy replay failed")
  IO.println s!"Signed nonconstant energy = {pairedEnergy three M signedScore}."
  IO.println s!"Constant and inactive-only contrast energies = {pairedEnergy three M (fun _ => 2)}, {pairedEnergy four M inactiveContrast}."
  IO.println s!"Fractional {f}, linear {l}, gain {l-f}, ratio {ratio}, support {support (whole rows)}."
  IO.println "Appending a zero component preserves both certificates and the signed energy."
