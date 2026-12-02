import StrictControls

open MultiLabel MultiLabel.StrictControls
open SignedSupport (support)

def main : IO Unit := do
  let scanD := edgeScan ids (momentMatrix disconnected) (fractionalScores disconnected)
  let scanB := edgeScan ids (momentMatrix bridged) (fractionalScores bridged)
  let e := pairedEnergy ids (momentMatrix bridged) (fractionalScores bridged)
  if ¬ (whole disconnected = whole bridged ∧
      ids.map (fractionalScores disconnected) = [1, 1 / 2, 0] ∧
      scanD = false ∧ scoreRatio ids disconnected (fractionalScores disconnected) = 2 ∧
      scanB = true ∧ momentMatrix bridged 0 1 = 1 ∧ e = 1 / 36 ∧
      fractionalSupport ids bridged = 11 / 6 ∧
      linearSupport ids bridged (fractionalScores bridged) = 67 / 36 ∧
      scoreRatio ids bridged (fractionalScores bridged) = 121 / 65 ∧
      ids.map (momentMatrix bridged 2) = [0, 0, 0] ∧
      edgeScan active (momentMatrix bridged) (fractionalScores bridged) = scanB ∧
      scoreRatio active bridged (fractionalScores bridged) =
        scoreRatio ids bridged (fractionalScores bridged)) then
    throw (IO.userError "Strict-edge replay failed")
  IO.println "Disconnected: scores (1,1/2), no separating edge, ratio = fractional = 2."
  IO.println s!"Bridge (0,1): weight {momentMatrix bridged 0 1}, energy {e}."
  IO.println "Bridge: fractional 11/6, polynomial 67/36, ratio 121/65, actual support 2."
  IO.println "Whole sample and component first masses are identical. The zero component is inactive."
