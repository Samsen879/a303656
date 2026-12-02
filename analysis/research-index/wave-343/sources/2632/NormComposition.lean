import MovingOffset

namespace MovingOffset

/-- The explicit composition witness. Use composeNorm to check the denominator. -/
def composePoint (F x y u v : Rat) : Rat × Rat :=
  ((x*u+F)/(x+u), (y*v)/(x+u))

theorem composeNorm {A B F x y u v : Rat}
    (ha : Norm A F x y) (hb : Norm B F u v) (hs : x+u ≠ 0) :
    Norm (A*B) F (composePoint F x y u v).1 (composePoint F x y u v).2 := by
  unfold Norm at ha hb
  have hx : x^2-F = A*y^2 := by grind only
  have hu : u^2-F = B*v^2 := by grind only
  have hpoly : (x*u+F)^2 - (A*B)*(y*v)^2 = F*(x+u)^2 := by
    have h :
        (x*u+F)^2 - F*(x+u)^2 = (x^2-F)*(u^2-F) := by grind only
    rw [hx, hu] at h
    grind only
  let P := (x*u+F)/(x+u)
  let Q := (y*v)/(x+u)
  let s := x+u
  have hP : P*s = x*u+F := Rat.div_mul_cancel hs
  have hQ : Q*s = y*v := Rat.div_mul_cancel hs
  have hmul : s^2*(P^2-(A*B)*Q^2) = s^2*F := by
    calc
      _ = (P*s)^2-(A*B)*(Q*s)^2 := by grind only
      _ = _ := by rw [hP, hQ, hpoly]; grind only
  have hs₂ : s^2 ≠ 0 := by
    change s ≠ 0 at hs
    rw [show s^2 = s*s by grind only]
    exact fun h => (Rat.mul_eq_zero.mp h).elim hs hs
  change P^2-(A*B)*Q^2 = F
  grind only

/-- Negate the second real coordinate when the original sum vanishes. -/
def realWithSign (x u : Rat) : Rat := if x+u = 0 then -u else u

theorem realWithSign_square (x u : Rat) : (realWithSign x u)^2 = u^2 := by
  unfold realWithSign
  split <;> grind only

theorem realWithSign_nonzero {x u : Rat} (h : x ≠ 0 ∨ u ≠ 0) :
    x+realWithSign x u ≠ 0 := by
  unfold realWithSign
  split
  · intro hzero
    have hx : x = 0 := by grind only
    have hu : u = 0 := by grind only
    exact h.elim (fun h => h hx) (fun h => h hu)
  · assumption

def composeWithSign (F x y u v : Rat) : Rat × Rat :=
  composePoint F x y (realWithSign x u) v

theorem composeWithSign_spec {A B F x y u v : Rat}
    (ha : Norm A F x y) (hb : Norm B F u v) (hne : x ≠ 0 ∨ u ≠ 0) :
    Norm (A*B) F (composeWithSign F x y u v).1 (composeWithSign F x y u v).2 := by
  apply composeNorm ha _ (realWithSign_nonzero hne)
  simpa only [Norm, realWithSign_square] using hb

end MovingOffset
