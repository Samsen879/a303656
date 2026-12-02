import Std

namespace ProjectionArithmetic

def ceilDiv (x d : Nat) : Nat := (x+d-1)/d
def roundUp (bound residue step : Nat) : Nat := residue + step * ceilDiv (bound-residue) step
def roundDown (bound residue step : Nat) : Nat := residue + step * ((bound-residue)/step)

theorem ceilDiv_le_iff {x d t : Nat} (hd : 0 < d) : ceilDiv x d ≤ t ↔ x ≤ t*d := by
  unfold ceilDiv
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hd, Nat.succ_mul]
  omega

theorem roundUp_le_iff {bound residue step x : Nat} (hs : 0 < step)
    (hx : x % step = residue) :
    roundUp bound residue step ≤ x ↔ bound ≤ x := by
  have he := Nat.mod_add_div x step
  rw [hx] at he
  have hCancel : roundUp bound residue step ≤ x ↔ ceilDiv (bound-residue) step ≤ x / step := by
    unfold roundUp
    conv => lhs; rhs; rw [← he]
    rw [Nat.add_le_add_iff_left, Nat.mul_le_mul_left_iff hs]
  rw [hCancel, ceilDiv_le_iff hs, Nat.mul_comm (x/step) step]
  omega

theorem le_roundDown_iff {bound residue step x : Nat} (hs : 0 < step)
    (hb : residue ≤ bound) (hx : x % step = residue) :
    x ≤ roundDown bound residue step ↔ x ≤ bound := by
  have he := Nat.mod_add_div x step
  rw [hx] at he
  have hCancel : x ≤ roundDown bound residue step ↔ x / step ≤ (bound-residue)/step := by
    unfold roundDown
    conv => lhs; lhs; rw [← he]
    rw [Nat.add_le_add_iff_left, Nat.mul_le_mul_left_iff hs]
  rw [hCancel, Nat.le_div_iff_mul_le hs, Nat.mul_comm (x/step) step]
  omega

/-- The three exact source divisions imply the original quotient using the literal x and y. -/
theorem quotient_from_stock {N F x y m31 m33 : Nat}
    (hx : x ∣ m33) (hy : y ∣ m31) (hStock : F*m31*m33 ∣ N) :
    (F*(x*y)) * ((N/(F*m31*m33))*(m31/y)*(m33/x)) = N := by
  calc
    (F*(x*y)) * ((N/(F*m31*m33))*(m31/y)*(m33/x)) =
        (N/(F*m31*m33)) * (F*((m31/y)*y)*((m33/x)*x)) := by ac_rfl
    _ = N := by rw [Nat.div_mul_cancel hy, Nat.div_mul_cancel hx, Nat.div_mul_cancel hStock]

end ProjectionArithmetic
