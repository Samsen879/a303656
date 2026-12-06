import Directed

namespace TwoCell.Source2813

def fL : Rat := 11 / 2400
def fH : Rat := 1 / 100
def profile : Rat := fL + fH

def U : Rat := 2500443 / 1000000000
def Z0 : Rat := 2270396 / 1000000000

/-- Exact values of the 45 source prefix terms through modulus 128. -/
def light : Rat :=
  5375490539618072771585094327667937962528429369229835211543084040707689664136573 /
    13897914987698985437841758270094223277582196036630824853100579744954168590336000000
def heavy : Rat :=
  14353901378569548699747857822624960730517645987496226109730414375621871683808431 /
    7670927103600089365042528915311746614249913396841689042295774534552625520640000000

/-- Exact rational values of the adjacent 24- and 25-term source enclosures. -/
def muLo : Rat :=
  20079524148813006439796037251658239597059657598062555 /
    51132088371466756644252583959412904548205799489404928
def muHi : Rat :=
  15180120256502633569165389259103222627933825303263337375 /
    38655858808828868023054953473316155838443584413990125568

def arctanPartial (x : Rat) (terms : Nat) : Rat :=
  ((List.range terms).map (fun j => (-1 : Rat) ^ j * x ^ (2 * j + 1) /
    ((2 * j + 1 : Nat) : Rat))).sum

def scalePartial (terms : Nat) : Rat :=
  (arctanPartial (1 / 2) terms + arctanPartial (1 / 3) terms) / 2

theorem scale_endpoint_values : muLo = scalePartial 24 ∧ muHi = scalePartial 25 := by
  decide +kernel

def delta : Rat := heavy - (fH / profile) * U

def supportAt (mu : Rat) : Rat := supportCertificate (mu * profile) heavy U delta
def thirdAt (mu : Rat) : Rat := thirdCertificate (mu * fL) (mu * fH) delta
def capacityHi : Rat := 120 * (muHi * fH) ^ 2

def defectLo : Rat := 156618672662 / 1000000000000000
def defectHi : Rat := 156618672663 / 1000000000000000
def thirdLo : Rat := 19874790136 / 1000000000000000
def thirdHi : Rat := 19874790137 / 1000000000000000
def supportLo : Rat := 273255323 / 1000000000000
def supportHi : Rat := 273255324 / 1000000000000

theorem profiles_exact : profile = 7 / 480 ∧ fH / profile = 24 / 35 := by
  decide +kernel

theorem prefix_brackets :
    386783956037 / 1000000000000000 ≤ light ∧ light ≤ 386783956038 / 1000000000000000 ∧
    1871208158376 / 1000000000000000 ≤ heavy ∧ heavy ≤ 1871208158377 / 1000000000000000 := by
  decide +kernel

theorem positive_inputs : 0 < muLo ∧ muLo ≤ muHi ∧ U / 2 < heavy ∧ 0 < denCap heavy U := by
  decide +kernel

theorem defect_bracket : 0 < defectLo ∧ defectLo < delta ∧ delta ≤ defectHi := by
  decide +kernel

theorem capacity_bracket :
    1850550825204 / 1000000000000000 ≤ capacityHi ∧
    capacityHi ≤ 1850550825205 / 1000000000000000 ∧ (fH / profile) * U < capacityHi ∧
    capacityHi < heavy ∧ light ≤ Z0 - heavy := by
  decide +kernel

theorem endpoint_brackets :
    supportLo ≤ supportAt muLo ∧ supportAt muHi ≤ supportHi ∧
    thirdLo ≤ thirdAt muHi ∧ thirdAt muLo ≤ thirdHi := by
  decide +kernel

theorem certificate_brackets (mu : Rat) (hlo : muLo ≤ mu) (hhi : mu ≤ muHi) :
    supportLo ≤ supportAt mu ∧ supportAt mu ≤ supportHi ∧
    thirdLo ≤ thirdAt mu ∧ thirdAt mu ≤ thirdHi := by
  have hmuLo : 0 < muLo := positive_inputs.1
  have hmu : 0 < mu := by grind
  have hprof : 0 < profile := by decide +kernel
  have hL : 0 < fL := by decide +kernel
  have hH : 0 < fH := by decide +kernel
  have hden : 0 < denCap heavy U := positive_inputs.2.2.2
  have hloSupport : supportAt muLo ≤ supportAt mu :=
    support_certificate_mono (Rat.le_of_lt (Rat.mul_pos hmuLo hprof))
      (Rat.mul_le_mul_of_nonneg_right hlo (Rat.le_of_lt hprof)) hden
  have hhiSupport : supportAt mu ≤ supportAt muHi :=
    support_certificate_mono (Rat.le_of_lt (Rat.mul_pos hmu hprof))
      (Rat.mul_le_mul_of_nonneg_right hhi (Rat.le_of_lt hprof)) hden
  have hloThird : thirdAt muHi ≤ thirdAt mu :=
    third_certificate_antitone (Rat.mul_pos hmu hL) (Rat.mul_pos hmu hH)
      (Rat.mul_le_mul_of_nonneg_right hhi (Rat.le_of_lt hL))
      (Rat.mul_le_mul_of_nonneg_right hhi (Rat.le_of_lt hH))
  have hhiThird : thirdAt mu ≤ thirdAt muLo :=
    third_certificate_antitone (Rat.mul_pos hmuLo hL) (Rat.mul_pos hmuLo hH)
      (Rat.mul_le_mul_of_nonneg_right hlo (Rat.le_of_lt hL))
      (Rat.mul_le_mul_of_nonneg_right hlo (Rat.le_of_lt hH))
  obtain ⟨hsLo, hsHi, htLo, htHi⟩ := endpoint_brackets
  exact ⟨Rat.le_trans hsLo hloSupport, Rat.le_trans hhiSupport hsHi,
    Rat.le_trans htLo hloThird, Rat.le_trans hhiThird htHi⟩

/-- Conditional finite arithmetic at the published profile and cap. -/
theorem instance_gains (s : Split) (mu : Rat) (hlo : muLo ≤ mu) (hhi : mu ≤ muHi)
    (hL : s.mL = mu * fL) (hH : s.mH = mu * fH) (hzH : heavy ≤ s.zH) (hz : s.Z ≤ U) :
    supportLo ≤ s.cauchyGap ∧ thirdLo ≤ s.thirdGap := by
  have hprof : 0 < profile := by decide +kernel
  have hm : s.m = mu * profile := by unfold Split.m profile; rw [hL, hH, Rat.mul_add]
  have hrho : s.rho = fH / profile := by
    unfold Split.rho
    apply (ratio_eq_iff_cross _ _ _ _ s.m_pos hprof).mpr
    rw [hH, hm]
    grind
  have hhalf : U / 2 < heavy := positive_inputs.2.2.1
  have hd : 0 ≤ delta := by
    obtain ⟨h1, h2, _⟩ := defect_bracket
    grind
  have hle : delta ≤ heavy - s.rho * U := by rw [hrho]; exact Rat.le_refl
  obtain ⟨hs, ht⟩ := s.directed_gains hzH hz hhalf hd hle
  rw [hm] at hs
  rw [hL, hH] at ht
  obtain ⟨hsLo, _, htLo, _⟩ := certificate_brackets mu hlo hhi
  exact ⟨Rat.le_trans hsLo hs, Rat.le_trans htLo ht⟩

end TwoCell.Source2813
