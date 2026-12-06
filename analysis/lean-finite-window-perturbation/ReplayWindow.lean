import WindowControls

open WindowPerturb WindowPerturb.Controls
open SignedSupport (support)

def main : IO Unit := do
  if ¬ (good.check = some (507 / 1120) ∧ (2 / 5 : Rat) < good.floor ∧
      (20 / 51 : Rat) < good.floor ∧ good.floor ≤ support (sourceAtoms rows) ∧
      overBudget.check = some (1521 / 4240) ∧
      overBudget.floor ≤ (1 : Rat)^2 / overBudget.oldCap ∧
      thinMargin.cap < thinMargin.oldCap ∧ thinMargin.floor ≤ (1 : Rat)^2 / thinMargin.oldCap ∧
      zeroCap.check = none ∧ negativeCap.check = none ∧
      support (sourceAtoms [falsePositive]) = 0 ∧ support (scoreAtoms [falsePositive]) = 1 / 2) then
    throw (IO.userError "Finite-window perturbation replay failed")
  IO.println s!"Certified support floor {good.floor}, versus nominal coarse 2/5 and error-inclusive 20/51."
  IO.println s!"Over-budget floor {overBudget.floor} is valid but gives no improvement."
  IO.println "A positive second-moment reduction can still be too small to pay for first-moment loss."
  IO.println "Rejected zero and negative caps. The false-positive score fails support preservation."
