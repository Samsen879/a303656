module

public import A303656lean.ScheduleC
public import Mathlib.Data.Nat.Cast.Field

/-! ENERGY (E4). Remove the uv candidate only for the prescribed period weights.
The formula also returns the diagonal, with no multiplicity correction. -/

@[expose] public noncomputable section

namespace AC

theorem min_div_same (a b : ℝ) {c : ℝ} (hc : 0 ≤ c) :
    min a b / c = min (a / c) (b / c) := by
  rcases le_total a b with h|h
  · rw [min_eq_left h, min_eq_left (div_le_div_of_nonneg_right h hc)]
  · rw [min_eq_right h,min_eq_right (div_le_div_of_nonneg_right h hc)]

theorem div_max_pos {x a b : ℝ} (hx : 0 ≤ x) (ha : 0 < a) (hb : 0 < b) :
    x / max a b = min (x/a) (x/b) := by
  rcases le_total a b with h|h
  · rw [max_eq_right h,min_eq_right (div_le_div_of_nonneg_left hx ha h)]
  · rw [max_eq_left h,min_eq_left (div_le_div_of_nonneg_left hx hb h)]

namespace Grid

variable (A B d : Grid) (k : ℕ)

def relative (A d : Grid) : ℝ :=
  min (d.h * (A.H : ℝ) / A.h) (d.g * (A.H : ℝ) / A.g)

def numerator (A B : Grid) (k : ℕ) : ℝ :=
  min (A.relative (A.shared B k)) (B.relative (A.shared B k))

def star (A B : Grid) (k : ℕ) : ℝ := A.numerator B k / ((A.H : ℝ) * B.H)

theorem real_h : 0 < (A.h : ℝ) := Nat.cast_pos.mpr A.hpos
theorem real_g : 0 < (A.g : ℝ) := Nat.cast_pos.mpr A.gpos
theorem real_H : 0 < (A.H : ℝ) := Nat.cast_pos.mpr A.H_pos

theorem relative_pos : 0 < A.relative d :=
  lt_min (div_pos (mul_pos d.real_h A.real_H) A.real_h)
    (div_pos (mul_pos d.real_g A.real_H) A.real_g)

theorem star_pos : 0 < A.star B k :=
  div_pos (lt_min (A.relative_pos _) (B.relative_pos _)) (mul_pos A.real_H B.real_H)

theorem relative_eq {A d : Grid} (hd : d.Fits A) :
    A.relative d = (A.H : ℝ) / A.quotientH d := by
  rw [relative, quotientH, Nat.cast_max, Nat.cast_div_charZero hd.1, Nat.cast_div_charZero hd.2,
    div_max_pos A.real_H.le (div_pos A.real_h d.real_h) (div_pos A.real_g d.real_g)]
  simp only [div_div_eq_mul_div, mul_comm (A.H : ℝ)]

theorem relative_le : A.relative d ≤ d.size := by
  rw [relative, size, Nat.cast_mul, H]
  rcases le_total A.g A.h with h|h
  · rw [max_eq_left h, mul_div_cancel_right₀ _ A.real_h.ne']
    exact (min_le_left ..).trans (le_mul_of_one_le_right d.real_h.le (by exact_mod_cast d.gpos))
  · rw [max_eq_right h, mul_div_cancel_right₀ _ A.real_g.ne']
    exact (min_le_right ..).trans (le_mul_of_one_le_left d.real_g.le (by exact_mod_cast d.hpos))

theorem pairCap_period {A B d : Grid} (ha : d.Fits A) (hb : d.Fits B) :
    pairCap d.size (A.quotientH d) (B.quotientH d) (1/A.H) (1/B.H) =
      min (A.relative d) (B.relative d) / ((A.H : ℝ) * B.H) := by
  have hA := A.real_H.ne'
  have hB := B.real_H.ne'
  rw [pairCap,min_div_same _ _ (mul_pos A.real_H B.real_H).le]
  have e₁ : (1 / (A.H : ℝ)) / B.quotientH d = B.relative d / ((A.H : ℝ) * B.H) := by
    rw [relative_eq hb,div_div,div_div]
    field_simp
  have e₂ : (1 / (B.H : ℝ)) / A.quotientH d = A.relative d / ((A.H : ℝ) * B.H) := by
    rw [relative_eq ha,div_div,div_div]
    field_simp
  have e₀ : (d.size : ℝ) * (1/A.H) * (1/B.H) = d.size / ((A.H : ℝ) * B.H) := by ring
  rw [e₀,e₁,e₂,min_comm (B.relative d / _)]
  exact min_eq_right ((min_le_left ..).trans
    (div_le_div_of_nonneg_right (A.relative_le d) (mul_pos A.real_H B.real_H).le))

theorem C_eq_star :
    A.C B k (1 / A.H) (1 / B.H) = A.star B k := by
  exact pairCap_period (A.shared_left B k) (A.shared_right B k)

theorem shared_self : A.shared A k = A.low k := by
  simp [shared,common]

theorem star_diag : A.star A k = 1 / ((A.H : ℝ) * (A.primary k).H) := by
  have hp := A.real_H.ne'
  rw [star, numerator, shared_self, min_self, relative_eq (A.low_fits k), quotientH_low]
  field_simp

theorem shared_comm : A.shared B k = B.shared A k := by
  simp [shared,common,Nat.gcd_comm]

theorem star_comm : A.star B k = B.star A k := by
  rw [star,star,numerator,numerator,shared_comm A B,min_comm,mul_comm]

end Grid

end AC
