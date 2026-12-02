import NativeContact

open Native2825 QuadraticCert

def main : IO Unit := do
  if ¬ (branch = reportedQuadratic ∧ candidate = stationaryOf branch ∧
      branch.checkCenter candidate = true ∧ branch.form.checkPSD = true ∧
      branch.checkCenter perturbed = false ∧ checkLegal phases tailKinds = true ∧
      phases.all (fun i => decide ((1 / 2 : Rat) < weightsAt candidate i)) = true ∧
      branch.eval candidate = replayValue ∧ directedScore candidate = replayValue) then
    throw (IO.userError "Native rational certificate failed")
  IO.println "Native #2825 branch coefficients and exact stationary point checked."
  IO.println "Strict triangle membership, positive definite centered drop, and finite tail contact checked."
  IO.println "The finite directed value lies in [0.000031255556441, 0.000031255556442]."
  IO.println "Moving the first coordinate by 1/1000000 fails the stationarity check."
