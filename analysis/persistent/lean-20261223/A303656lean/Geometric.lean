module

public import A303656lean.LocalPositive
public import A303656lean.EnergyPair

/-! Geometric-mean and support bounds in ENERGY §3, with equality for
two equal-axis cells. -/

@[expose] public noncomputable section

namespace AC.Positive

open Grid Finset

def scale (A : Grid) : ℝ := √(√((A.H : ℝ)^2 * A.h * A.g))

theorem scale_pos (A : Grid) : 0 < scale A :=
  Real.sqrt_pos_of_pos (Real.sqrt_pos_of_pos
    (mul_pos (mul_pos (pow_pos A.real_H _) A.real_h) A.real_g))

theorem scale4 (A : Grid) : (scale A ^ 2)^2 = (A.H : ℝ)^2 * A.h * A.g := by
  rw [scale,Real.sq_sqrt (Real.sqrt_nonneg _),Real.sq_sqrt (by positivity)]

theorem bound_side (A d : Grid) {x : ℝ} (hx : 0 ≤ x) (he : x ≤ A.relative d) :
    x * scale A ^ 2 ≤ √(d.size : ℝ) * (A.H : ℝ)^2 := by
  obtain ⟨h₁,h₂⟩ := le_min_iff.mp he
  have h := mul_le_mul ((le_div_iff₀ A.real_h).mp h₁) ((le_div_iff₀ A.real_g).mp h₂)
    (by positivity) (by positivity)
  apply (sq_le_sq₀ (by positivity) (by positivity)).mp
  rw [mul_pow,scale4,mul_pow (√(d.size : ℝ)),Real.sq_sqrt (by positivity),size,Nat.cast_mul]
  calc
    _ = (x * A.h * (x * A.g)) * (A.H : ℝ)^2 := by ring
    _ ≤ (d.h * (A.H : ℝ) * (d.g * (A.H : ℝ))) * (A.H : ℝ)^2 :=
      mul_le_mul_of_nonneg_right h (sq_nonneg _)
    _ = _ := by ring

theorem star_geometric (A B : Grid) (k : ℕ) :
    A.star B k ≤ √((A.shared B k).size : ℝ) / (scale A * scale B) := by
  have hn : 0 ≤ A.numerator B k := (lt_min (A.relative_pos _) (B.relative_pos _)).le
  have ha := bound_side A _ hn (min_le_left ..)
  have hb := bound_side B _ hn (min_le_right ..)
  rw [Grid.star,div_le_div_iff₀ (mul_pos A.real_H B.real_H) (mul_pos (scale_pos A) (scale_pos B))]
  have h := mul_le_mul ha hb (by positivity) (by positivity)
  apply (sq_le_sq₀ (mul_nonneg hn (mul_pos (scale_pos A) (scale_pos B)).le) (by positivity)).mp
  calc
    _ = (A.numerator B k * scale A^2) * (A.numerator B k * scale B^2) := by ring
    _ ≤ _ := h
    _ = _ := by ring

def unitPrice (A : Grid) (k : ℕ) := I (A.remD k) / scale A

def cap (A B : Grid) (k : ℕ) :=
  unitPrice A k * unitPrice B k * base (A.shared B k).size

theorem cap_bound (A B : Grid) (k : ℕ) : A.core B k ≤ cap A B k := by
  rw [core,I_lcm (A.remD_pos k).ne' (B.remD_pos k).ne']
  have hi := div_le_div_of_nonneg_left
    (mul_pos (I_pos (A.remD k)) (I_pos (B.remD k))).le (I_pos _) (I_mono (A.shared_support B k))
  exact (mul_le_mul hi (star_geometric A B k) (A.star_pos B k).le
    (div_pos (mul_pos (I_pos _) (I_pos _)) (I_pos _)).le).trans_eq (by
      rw [cap,unitPrice,unitPrice,base]; ring)

theorem square_scale {A : Grid} (ha : A.h = A.g) : scale A = A.H := by
  have he : (A.H : ℝ)^2 * A.h * A.g = ((A.H : ℝ)^2)^2 := by
    simp only [H,ha,max_self]
    ring
  rw [scale,he,Real.sqrt_sq (sq_nonneg _),Real.sqrt_sq (by positivity)]

theorem rem_square {A : Grid} (ha : A.h = A.g) (k : ℕ) :
    A.remD k = (A.low k).g := by simp [remD,D,low,ha]

theorem relative_square {A d : Grid} (ha : A.h = A.g) (hd : d.h = d.g) :
    A.relative d = d.g := by
  rw [relative,H,ha,hd,max_self,min_self,mul_div_cancel_right₀ _ A.real_g.ne']

theorem cap_exact {A B : Grid} (ha : A.h = A.g) (hb : B.h = B.g) (k : ℕ) :
    A.core B k = cap A B k := by
  have he : (A.shared B k).h = (A.shared B k).g := by simp [shared,common,low,ha,hb]
  have hg : (A.remD k).gcd (B.remD k) = (A.shared B k).g := by
    rw [rem_square ha,rem_square hb]; rfl
  have hp := (A.shared B k).gpos
  have hs : base (A.shared B k).size = (A.shared B k).g / I ((A.shared B k).g) := by
    rw [base,size,he,Nat.cast_mul,Real.sqrt_mul_self (by positivity),I,I,
      Nat.primeFactors_mul hp.ne' hp.ne',union_self]
  rw [core,Grid.star,numerator,relative_square ha he,relative_square hb he,min_self,
    I_lcm (A.remD_pos k).ne' (B.remD_pos k).ne',hg,cap,unitPrice,unitPrice,
    square_scale ha,square_scale hb,hs]
  ring

end AC.Positive
