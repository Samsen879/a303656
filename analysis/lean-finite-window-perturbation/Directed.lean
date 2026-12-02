import TwoCell

namespace TwoCell

theorem square_mono_nonneg {x y : Rat} (hx : 0 ≤ x) (hxy : x ≤ y) :
    x ^ 2 ≤ y ^ 2 := by
  have hy := Rat.le_trans hx hxy
  simp only [Rat.pow_succ _ 1, Rat.pow_one]
  exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right hxy hx)
    (Rat.mul_le_mul_of_nonneg_left hxy hy)

theorem div_le_div_of_nonneg {a b l u : Rat} (ha : 0 ≤ a) (hab : a ≤ b)
    (hl : 0 < l) (hlu : l ≤ u) : a / u ≤ b / l := by
  have hu : 0 < u := by grind
  have hnonneg : 0 ≤ a / u := Rat.mul_nonneg ha (Rat.le_of_lt (Rat.inv_pos.mpr hu))
  have h := Rat.mul_le_mul_of_nonneg_left hlu hnonneg
  rw [Rat.div_mul_cancel (Rat.ne_of_gt hu)] at h
  rw [Rat.div_def b l]
  exact (Lean.Grind.Field.IsOrdered.le_mul_inv_iff_mul_le _ _ hl).mpr (Rat.le_trans h hab)

theorem half_product_antitone {U x y : Rat} (hx : U / 2 ≤ x) (hxy : x ≤ y) :
    y * (U - y) ≤ x * (U - x) := by
  have hhalf : U / 2 * 2 = U := Rat.div_mul_cancel (by decide)
  have h1 : 0 ≤ y - x := by grind
  have h2 : 0 ≤ y + x - U := by grind
  have hp := Rat.mul_nonneg h1 h2
  grind

def denCap (LH U : Rat) : Rat := U * LH * (U - LH)

def supportCertificate (m LH U delta : Rat) : Rat := m ^ 2 * delta ^ 2 / denCap LH U

def thirdCertificate (mL mH delta : Rat) : Rat := delta ^ 2 * (1 / mL + 1 / mH)

theorem support_certificate_mono {m n LH U d : Rat} (hm : 0 ≤ m) (hmn : m ≤ n)
    (hden : 0 < denCap LH U) :
    supportCertificate m LH U d ≤ supportCertificate n LH U d :=
  div_le_div_of_nonneg (Rat.mul_nonneg Lean.Grind.OrderedRing.sq_nonneg
    Lean.Grind.OrderedRing.sq_nonneg)
    (Rat.mul_le_mul_of_nonneg_right (square_mono_nonneg hm hmn)
      Lean.Grind.OrderedRing.sq_nonneg) hden Rat.le_refl

theorem third_certificate_antitone {mL mH nL nH d : Rat}
    (hmL : 0 < mL) (hmH : 0 < mH) (hL : mL ≤ nL) (hH : mH ≤ nH) :
    thirdCertificate nL nH d ≤ thirdCertificate mL mH d := by
  have h1 := div_le_div_of_nonneg (a := 1) (b := 1) (by decide) Rat.le_refl hmL hL
  have h2 := div_le_div_of_nonneg (a := 1) (b := 1) (by decide) Rat.le_refl hmH hH
  exact Rat.mul_le_mul_of_nonneg_left (by grind) Lean.Grind.OrderedRing.sq_nonneg

namespace Split

theorem denominator_upper (s : Split) {LH U : Rat} (hH : LH ≤ s.zH) (hZ : s.Z ≤ U)
    (hhalf : U / 2 < LH) :
    0 < s.Z * s.zH * s.zL ∧ s.Z * s.zH * s.zL ≤ denCap LH U := by
  have hU : 0 < U := by have := s.Z_pos; grind
  have hL : s.zL ≤ U - s.zH := by unfold Z at hZ; grind
  have hk := half_product_antitone (Rat.le_of_lt hhalf) hH
  refine ⟨Rat.mul_pos (Rat.mul_pos s.Z_pos s.zH_pos) s.zL_pos, ?_⟩
  calc
    s.Z * s.zH * s.zL = s.Z * (s.zH * s.zL) := Rat.mul_assoc ..
    _ ≤ U * (s.zH * s.zL) :=
      Rat.mul_le_mul_of_nonneg_right hZ (Rat.le_of_lt (Rat.mul_pos s.zH_pos s.zL_pos))
    _ ≤ U * (s.zH * (U - s.zH)) :=
      Rat.mul_le_mul_of_nonneg_left (Rat.mul_le_mul_of_nonneg_left hL (Rat.le_of_lt s.zH_pos))
        (Rat.le_of_lt hU)
    _ ≤ U * (LH * (U - LH)) := Rat.mul_le_mul_of_nonneg_left hk (Rat.le_of_lt hU)
    _ = denCap LH U := (Rat.mul_assoc ..).symm

theorem defect_lower (s : Split) {LH U : Rat} (hH : LH ≤ s.zH) (hZ : s.Z ≤ U) :
    LH - s.rho * U ≤ s.defect := by
  have := Rat.mul_le_mul_of_nonneg_left hZ (Rat.le_of_lt s.rho_pos)
  unfold defect
  grind

/-- Any certified nonnegative lower bound on the defect yields both directed gain bounds. -/
theorem directed_gains (s : Split) {LH U d : Rat} (hH : LH ≤ s.zH) (hZ : s.Z ≤ U)
    (hhalf : U / 2 < LH) (hd : 0 ≤ d) (hdle : d ≤ LH - s.rho * U) :
    supportCertificate s.m LH U d ≤ s.cauchyGap ∧
      thirdCertificate s.mL s.mH d ≤ s.thirdGap := by
  have hsq := square_mono_nonneg hd (Rat.le_trans hdle (s.defect_lower hH hZ))
  have hm := Lean.Grind.OrderedRing.sq_nonneg (a := s.m)
  obtain ⟨hpos, hcap⟩ := s.denominator_upper hH hZ hhalf
  have hsum : 0 ≤ 1 / s.mL + 1 / s.mH := Rat.add_nonneg
    (Rat.le_of_lt (by simpa only [Rat.div_def, Rat.one_mul] using Rat.inv_pos.mpr s.mL_pos))
    (Rat.le_of_lt (by simpa only [Rat.div_def, Rat.one_mul] using Rat.inv_pos.mpr s.mH_pos))
  rw [s.cauchy_gap_identity, s.third_gap_identity]
  exact ⟨div_le_div_of_nonneg (Rat.mul_nonneg hm (Lean.Grind.OrderedRing.sq_nonneg (a := d)))
      (Rat.mul_le_mul_of_nonneg_left hsq hm) hpos hcap,
    Rat.mul_le_mul_of_nonneg_right hsq hsum⟩

/-- The positive part gives an unconditional certificate under the directed second bounds. -/
theorem directed_gains_pos_part (s : Split) {LH U : Rat} (hH : LH ≤ s.zH) (hZ : s.Z ≤ U)
    (hhalf : U / 2 < LH) :
    supportCertificate s.m LH U (max 0 (LH - s.rho * U)) ≤ s.cauchyGap ∧
      thirdCertificate s.mL s.mH (max 0 (LH - s.rho * U)) ≤ s.thirdGap := by
  rw [Rat.max_def]
  split
  next hd => exact s.directed_gains hH hZ hhalf hd Rat.le_refl
  next =>
    have hs : supportCertificate s.m LH U 0 = 0 := by
      unfold supportCertificate
      rw [Rat.div_def]
      grind
    have ht : thirdCertificate s.mL s.mH 0 = 0 := by unfold thirdCertificate; grind
    rw [hs, ht]
    exact ⟨square_gap_nonneg _ _ _ _ s.zL_pos s.zH_pos, square_gap_nonneg _ _ _ _ s.mL_pos s.mH_pos⟩

end Split
end TwoCell
