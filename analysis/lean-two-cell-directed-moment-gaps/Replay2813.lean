import GapControls

open TwoCell TwoCell.Source2813 TwoCell.Controls

def main : IO Unit := do
  if ¬ (profile = 7 / 480 ∧ fH / profile = 24 / 35 ∧
      muLo = scalePartial 24 ∧ muHi = scalePartial 25 ∧
      defectLo < delta ∧ delta ≤ defectHi ∧
      supportLo ≤ supportAt muLo ∧ supportAt muHi ≤ supportHi ∧
      thirdLo ≤ thirdAt muHi ∧ thirdAt muLo ≤ thirdHi) then
    throw (IO.userError "Published exact brackets failed")
  if ¬ (sharp.cauchyGap = 25 / 12 ∧ sharp.thirdGap = 25 / 6 ∧
      matched.cauchyGap = 0 ∧ matched.thirdGap = 0 ∧
      matched.cauchyGap < supportCertificate matched.m 3 5 (3 - matched.rho * 5) ∧
      matched.thirdGap < thirdCertificate matched.mL matched.mH (3 - matched.rho * 5) ∧
      denCap 1 5 < belowHalf.Z * belowHalf.zH * belowHalf.zL) then
    throw (IO.userError "Sharp or false-hypothesis control failed")
  IO.println "Defect enclosure [0.000156618672662, 0.000156618672663]"
  IO.println "Third certificate enclosure [0.000019874790136, 0.000019874790137]"
  IO.println "Added support certificate enclosure [0.000273255323, 0.000273255324]"
  IO.println s!"Sharp fixture attains both bounds ({sharp.cauchyGap}, {sharp.thirdGap})."
  IO.println s!"Matched ratios give zero gaps at directed defect {3 - matched.rho * 5}."
  IO.println "Removing the half-interval hypothesis admits a larger denominator."
