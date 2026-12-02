import Controls

open QuadraticCert QuadraticCert.Controls

def main : IO Unit := do
  let score := directedScore candidate
  let left := directedScore leftPoint
  let right := directedScore rightPoint
  let middle := directedScore (midpoint leftPoint rightPoint)
  if ¬ (checkCandidate indefinite [good] good candidate = true ∧ score = 5 ∧
      left = -29 ∧ right = -29 ∧ middle = -30 ∧ middle < (left + right) / 2 ∧
      checkCandidate flat [] flat flatCenter = true ∧ envelope flat [] flatCenter = 4) then
    throw (IO.userError "Positive or nonconcavity fixture failed")
  if ¬ (checkCandidate good [affineCut] good candidate = false ∧
      envelope good [affineCut] candidate < envelope good [affineCut] ⟨3 / 2, -1⟩ ∧
      checkCandidate indefinite [] indefinite candidate = false ∧
      envelope indefinite [] candidate < envelope indefinite [] favorablePoint ∧
      checkCandidate good [] good favorablePoint = false ∧
      envelope good [] favorablePoint < envelope good [] candidate ∧
      checkCandidate unsupported [] good candidate = false ∧
      envelope unsupported [] candidate < envelope unsupported [] favorablePoint) then
    throw (IO.userError "Broken-premise fixture failed")
  IO.println s!"Accepted candidate (1,-1) has global maximum {score}."
  IO.println s!"Nonconcave envelope has endpoint scores {left}, {right} and midpoint score {middle}."
  IO.println "Rejected missing contact, indefinite error, off-center point, and absent upper branch."
  IO.println "Accepted zero-pivot branch has a flat line of maxima of value 4."
