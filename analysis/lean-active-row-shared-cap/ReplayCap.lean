import CapControls

open SharedCap SharedCap.Controls

def main : IO Unit := do
  if ¬ (totalMass fixture = 13 / 50 ∧ totalLoss fixture = 99 / 100 ∧
      thirdCap fixture totalCap = some (99 / 100) ∧
      thirdCap fixture oldTotalCap = some (87 / 100) ∧
      oldTotalCap < totalMass fixture ∧ thresholdBound fixture oldTotalCap 2 < totalLoss fixture ∧
      (sorted tied).map Row.loss = [5, 3, 3, 1] ∧
      thirdCap tied (2 / 5) = some (8 / 5) ∧ totalLoss tied = 8 / 5) then
    throw (IO.userError "Shared-cap replay failed")
  IO.println s!"Sharp shared-cap value {totalLoss fixture} at total mass {totalMass fixture}."
  IO.println s!"Stale total cap {oldTotalCap} yields {thresholdBound fixture oldTotalCap 2}, below the feasible value."
  IO.println "Unsorted tied losses have third threshold 3 and attain the bound 8/5."
