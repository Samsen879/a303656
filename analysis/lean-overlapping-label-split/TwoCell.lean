import Std

namespace TwoCell

private theorem cancel_right {a b d : Rat} (hd : d ≠ 0) (h : a * d = b * d) : a = b := by
  simpa only [Rat.mul_div_cancel hd] using congrArg (fun x : Rat => x / d) h

/-- The loss in aggregating two weighted square terms. -/
def squareGap (a b p q : Rat) : Rat :=
  a ^ 2 / p + b ^ 2 / q - (a + b) ^ 2 / (p + q)

theorem square_gap_identity (a b p q : Rat) (hp : 0 < p) (hq : 0 < q) :
    squareGap a b p q = (a * q - b * p) ^ 2 / ((p + q) * p * q) := by
  have hsum : 0 < p + q := by grind
  have hden := Rat.mul_pos (Rat.mul_pos hsum hp) hq
  have h1 := Rat.div_mul_cancel (a := a ^ 2) (Rat.ne_of_gt hp)
  have h2 := Rat.div_mul_cancel (a := b ^ 2) (Rat.ne_of_gt hq)
  have h3 := Rat.div_mul_cancel (a := (a + b) ^ 2) (Rat.ne_of_gt hsum)
  apply cancel_right (Rat.ne_of_gt hden)
  calc
    squareGap a b p q * ((p + q) * p * q) =
        (a ^ 2 / p * p) * ((p + q) * q) + (b ^ 2 / q * q) * ((p + q) * p) -
        ((a + b) ^ 2 / (p + q) * (p + q)) * (p * q) := by unfold squareGap; grind
    _ = (a * q - b * p) ^ 2 := by rw [h1, h2, h3]; grind
    _ = (a * q - b * p) ^ 2 / ((p + q) * p * q) * ((p + q) * p * q) :=
      (Rat.div_mul_cancel (Rat.ne_of_gt hden)).symm

theorem ratio_eq_iff_cross (a b p q : Rat) (hp : 0 < p) (hq : 0 < q) :
    a / p = b / q ↔ a * q = b * p := by
  have h1 : a / p * (p * q) = a * q := by
    rw [← Rat.mul_assoc, Rat.div_mul_cancel (Rat.ne_of_gt hp)]
  have h2 : b / q * (p * q) = b * p := by
    rw [Rat.mul_comm p q, ← Rat.mul_assoc, Rat.div_mul_cancel (Rat.ne_of_gt hq)]
  constructor
  · intro h
    rw [← h1, ← h2, h]
  · intro h
    apply cancel_right (Rat.ne_of_gt (Rat.mul_pos hp hq))
    rwa [h1, h2]

theorem square_gap_strict_iff (a b p q : Rat) (hp : 0 < p) (hq : 0 < q) :
    0 < squareGap a b p q ↔ a / p ≠ b / q := by
  rw [square_gap_identity a b p q hp hq]
  have hsum : 0 < p + q := by grind
  have hi := Rat.inv_pos.mpr (Rat.mul_pos (Rat.mul_pos hsum hp) hq)
  rw [Rat.div_def]
  constructor
  · intro h he
    have hcross := (ratio_eq_iff_cross a b p q hp hq).mp he
    have hz : (a * q - b * p) ^ 2 = 0 := by rw [hcross]; grind
    rw [hz, Rat.zero_mul] at h
    exact Rat.lt_irrefl h
  · intro h
    have hcross : a * q ≠ b * p := fun he => h ((ratio_eq_iff_cross a b p q hp hq).mpr he)
    exact Rat.mul_pos (Lean.Grind.OrderedRing.sq_pos (by grind : a * q - b * p ≠ 0)) hi

theorem square_gap_nonneg (a b p q : Rat) (hp : 0 < p) (hq : 0 < q) :
    0 ≤ squareGap a b p q := by
  have hsum : 0 < p + q := by grind
  rw [square_gap_identity a b p q hp hq, Rat.div_def]
  exact Rat.mul_nonneg Lean.Grind.OrderedRing.sq_nonneg
    (Rat.le_of_lt (Rat.inv_pos.mpr (Rat.mul_pos (Rat.mul_pos hsum hp) hq)))

structure Split where
  mL : Rat
  mH : Rat
  zL : Rat
  zH : Rat
  mL_pos : 0 < mL
  mH_pos : 0 < mH
  zL_pos : 0 < zL
  zH_pos : 0 < zH

namespace Split

def m (s : Split) : Rat := s.mL + s.mH

def Z (s : Split) : Rat := s.zL + s.zH

def rho (s : Split) : Rat := s.mH / s.m

def defect (s : Split) : Rat := s.zH - s.rho * s.Z

def cauchyGap (s : Split) : Rat := squareGap s.mL s.mH s.zL s.zH

def thirdGap (s : Split) : Rat := squareGap s.zL s.zH s.mL s.mH

theorem m_pos (s : Split) : 0 < s.m := by
  have := s.mL_pos
  have := s.mH_pos
  unfold m
  grind

theorem Z_pos (s : Split) : 0 < s.Z := by
  have := s.zL_pos
  have := s.zH_pos
  unfold Z
  grind

theorem rho_pos (s : Split) : 0 < s.rho :=
  Rat.mul_pos s.mH_pos (Rat.inv_pos.mpr s.m_pos)

theorem scaled_defect (s : Split) :
    s.m * s.defect = s.mL * s.zH - s.mH * s.zL := by
  have hr : s.rho * s.m = s.mH := Rat.div_mul_cancel (Rat.ne_of_gt s.m_pos)
  calc
    s.m * s.defect = s.m * s.zH - (s.rho * s.m) * s.Z := by unfold defect; grind
    _ = s.mL * s.zH - s.mH * s.zL := by rw [hr]; unfold m Z; grind

theorem cauchy_gap_identity (s : Split) :
    s.cauchyGap = s.m ^ 2 * s.defect ^ 2 / (s.Z * s.zH * s.zL) := by
  unfold cauchyGap
  rw [square_gap_identity _ _ _ _ s.zL_pos s.zH_pos, ← scaled_defect]
  change (s.m * s.defect) ^ 2 / (s.Z * s.zL * s.zH) = _
  rw [Rat.div_def, Rat.div_def]
  have hden : s.Z * s.zL * s.zH = s.Z * s.zH * s.zL := by grind
  rw [hden]
  grind

theorem third_gap_identity (s : Split) :
    s.thirdGap = s.defect ^ 2 * (1 / s.mL + 1 / s.mH) := by
  unfold thirdGap
  rw [square_gap_identity _ _ _ _ s.mL_pos s.mH_pos]
  change (s.zL * s.mH - s.zH * s.mL) ^ 2 / (s.m * s.mL * s.mH) = _
  have hden := Rat.ne_of_gt (Rat.mul_pos (Rat.mul_pos s.m_pos s.mL_pos) s.mH_pos)
  have h1 := Rat.div_mul_cancel (a := 1) (Rat.ne_of_gt s.mL_pos)
  have h2 := Rat.div_mul_cancel (a := 1) (Rat.ne_of_gt s.mH_pos)
  apply cancel_right hden
  rw [Rat.div_mul_cancel hden]
  calc
    (s.zL * s.mH - s.zH * s.mL) ^ 2 = (s.m * s.defect) ^ 2 := by rw [scaled_defect]; grind
    _ = s.defect ^ 2 * ((1 / s.mL * s.mL) * (s.m * s.mH) +
                       (1 / s.mH * s.mH) * (s.m * s.mL)) := by rw [h1, h2]; unfold m; grind
    _ = s.defect ^ 2 * (1 / s.mL + 1 / s.mH) * (s.m * s.mL * s.mH) := by grind

theorem cauchy_strict_iff (s : Split) :
    0 < s.cauchyGap ↔ s.mL / s.zL ≠ s.mH / s.zH :=
  square_gap_strict_iff _ _ _ _ s.zL_pos s.zH_pos

theorem third_strict_iff (s : Split) :
    0 < s.thirdGap ↔ s.zL / s.mL ≠ s.zH / s.mH :=
  square_gap_strict_iff _ _ _ _ s.mL_pos s.mH_pos

end Split
end TwoCell
