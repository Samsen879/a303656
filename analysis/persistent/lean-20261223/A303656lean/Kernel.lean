module

public import Mathlib.Basic.Real.Basic

/-! The two rows in D-CRIT §3, including the boundary cases 0, δ and 1. -/

@[expose] public noncomputable section

namespace AC

open scoped Classical

def Schedule {ι : Type*} (δ : ι → ℝ) : Prop := ∀ i, 0 < δ i ∧ δ i ≤ 1 / 2

theorem gap_pos {d : ℝ} (hd : d ≤ 1 / 2) : 0 < 1 - d :=
  sub_pos.mpr (lt_of_le_of_lt hd (half_lt_self zero_lt_one))

def badFactor (a d : ℝ) : ℝ :=
  if a ≤ d then 0 else (a - d) / (a * (1 - d))

def goodFactor (a d : ℝ) : ℝ :=
  if a ≤ d then 1 / (1 - a) else 1 / (1 - d)

/-- The multiplier of uniform point mass. -/
def r (a d : ℝ) (bad : Prop) : ℝ :=
  if bad then badFactor a d else goodFactor a d

def charge (a d : ℝ) : ℝ := max (a - d) 0 / (1 - d)

def κ (d : ℝ) : ℝ := 1 / (4 * d * (1 - d))

theorem badFactor_mass {a d : ℝ} (hd : 0 < d) :
    a * badFactor a d = charge a d := by
  unfold badFactor charge
  split
  next h =>
    rw [max_eq_right (sub_nonpos.mpr h), mul_zero, zero_div]
  next h =>
    have ha := hd.trans (lt_of_not_ge h)
    rw [max_eq_left (sub_nonneg.mpr (le_of_not_ge h)), div_mul_eq_div_div,
      ← mul_div_assoc, mul_div_cancel₀ _ ha.ne']

theorem normalize {a d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) :
    a * badFactor a d + (1 - a) * goodFactor a d = 1 := by
  rw [badFactor_mass hd]
  have hg := gap_pos hu
  unfold goodFactor charge
  split
  next h =>
    rw [max_eq_right (sub_nonpos.mpr h), zero_div, zero_add, ← mul_div_assoc,
      mul_one, div_self (ne_of_gt (gap_pos (h.trans hu)))]
  next h =>
    rw [max_eq_left (sub_nonneg.mpr (le_of_not_ge h)), ← mul_div_assoc, mul_one,
      ← add_div, add_comm, sub_add_sub_cancel, div_self hg.ne']

theorem r_nonneg {a d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) (b : Prop) :
    0 ≤ r a d b := by
  have hg := gap_pos hu
  unfold r badFactor goodFactor
  split
  · split
    · exact le_rfl
    next h =>
      have ha := hd.trans (lt_of_not_ge h)
      exact div_nonneg (sub_nonneg.mpr (le_of_not_ge h)) (mul_pos ha hg).le
  · split
    next h => exact (one_div_pos.mpr (gap_pos (h.trans hu))).le
    · exact (one_div_pos.mpr hg).le

theorem r_le {a d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) (b : Prop) :
    r a d b ≤ 1 / (1 - d) := by
  have hg := gap_pos hu
  unfold r badFactor goodFactor
  split
  · split
    · exact (one_div_pos.mpr hg).le
    next h =>
      have ha := hd.trans (lt_of_not_ge h)
      rw [div_mul_eq_div_div]
      exact div_le_div_of_nonneg_right ((div_le_one ha).mpr (sub_le_self _ hd.le)) hg.le
  · split
    next h => exact one_div_le_one_div_of_le hg (sub_le_sub_left h _)
    · exact le_rfl

theorem cost_pos {d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) :
    0 < 4 * d * (1 - d) :=
  mul_pos (mul_pos zero_lt_four hd) (gap_pos hu)

theorem κ_pos {d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) : 0 < κ d :=
  one_div_pos.mpr (cost_pos hd hu)

/-- The positive-part envelope in (2), for all real a. -/
theorem charge_le (a : ℝ) {d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) :
    charge a d ≤ a ^ 2 / (4 * d * (1 - d)) := by
  unfold charge
  rw [div_mul_eq_div_div]
  apply div_le_div_of_nonneg_right _ (gap_pos hu).le
  have h4 := mul_pos (show (0 : ℝ) < 4 from zero_lt_four) hd
  apply max_le _ (div_nonneg (sq_nonneg _) h4.le)
  rw [le_div_iff₀ h4, mul_comm]
  simpa only [add_sub_cancel] using four_mul_le_sq_add d (a - d)

theorem charge_nonneg (a : ℝ) {d : ℝ} (hu : d ≤ 1 / 2) :
    0 ≤ charge a d :=
  div_nonneg (le_max_right ..) (gap_pos hu).le

def bit (b : Prop) : ℝ := if b then 1 else 0

@[simp] theorem bit_of {b : Prop} (h : b) : bit b = 1 := ite_eq_left h
@[simp] theorem bit_not_of {b : Prop} (h : ¬b) : bit b = 0 := ite_eq_right h

theorem bit_nonneg (b : Prop) : 0 ≤ bit b := by
  unfold bit
  split
  · exact zero_le_one
  · exact le_rfl

theorem bit_le (b : Prop) : bit b ≤ 1 := by
  unfold bit
  split
  · exact le_rfl
  · exact zero_le_one

theorem r_split (a d : ℝ) (b : Prop) :
    r a d b = bit b * badFactor a d + (1 - bit b) * goodFactor a d := by
  by_cases hb : b <;> simp [r, hb]

theorem r_hit (a d : ℝ) (b : Prop) :
    r a d b * bit b = bit b * badFactor a d := by
  by_cases hb : b <;> simp [r, hb]

theorem kernelEdges :
    r 0 (1 / 2) False = 1 ∧ r (1 / 2) (1 / 2) True = 0 ∧
    r 1 (1 / 2) True = 1 ∧ charge 1 (1 / 2) = 1 ∧
    charge (1 / 2) (1 / 2) = 0 ∧ (1 : ℝ) ≤ 1 ^ 2 / (4 * (1 / 2) * (1 - 1 / 2)) := by
  have hp : (0 : ℝ) < 1 / 2 := one_half_pos
  have hs : (1 : ℝ) / 2 < 1 := half_lt_self zero_lt_one
  have hg : (0 : ℝ) < 1 - 1 / 2 := sub_pos.mpr hs
  have hb : badFactor 1 (1 / 2) = 1 := by
    rw [badFactor, ite_eq_right hs.not_ge, one_mul, div_self hg.ne']
  have hc : charge 1 (1 / 2) = 1 := by
    rw [← badFactor_mass hp, hb, one_mul]
  refine ⟨?_, ?_, ?_, hc, ?_, hc.ge.trans (charge_le 1 hp le_rfl)⟩
  · simp [r, goodFactor]
  · simp [r, badFactor]
  · simp only [r, ite_true, hb]
  · simp [charge]

end AC
