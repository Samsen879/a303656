import Source2813

namespace TwoCell.Controls

def sharp : Split :=
  ⟨2, 1, 1, 3, by decide, by decide, by decide, by decide⟩

theorem directed_sharp :
    sharp.cauchyGap = 25 / 12 ∧ sharp.thirdGap = 25 / 6 ∧
    sharp.cauchyGap = supportCertificate sharp.m 3 4 (3 - sharp.rho * 4) ∧
    sharp.thirdGap = thirdCertificate sharp.mL sharp.mH (3 - sharp.rho * 4) := by
  decide +kernel

def matched : Split :=
  ⟨1, 3, 1, 3, by decide, by decide, by decide, by decide⟩

theorem negative_defect_countercontrol :
    (5 : Rat) / 2 < 3 ∧ 3 ≤ matched.zH ∧ matched.Z ≤ 5 ∧
    3 - matched.rho * 5 = -3 / 4 ∧ matched.cauchyGap = 0 ∧ matched.thirdGap = 0 ∧
    matched.cauchyGap < supportCertificate matched.m 3 5 (3 - matched.rho * 5) ∧
    matched.thirdGap < thirdCertificate matched.mL matched.mH (3 - matched.rho * 5) := by
  decide +kernel

def belowHalf : Split :=
  ⟨2, 1, 3, 2, by decide, by decide, by decide, by decide⟩

theorem half_interval_countercontrol :
    1 ≤ belowHalf.zH ∧ belowHalf.Z ≤ 5 ∧
      denCap 1 5 < belowHalf.Z * belowHalf.zH * belowHalf.zL := by
  decide +kernel

end TwoCell.Controls
