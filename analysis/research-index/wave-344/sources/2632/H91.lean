import MovingOffset

namespace MovingOffset

def h91D (a b : Int) : Int := a^2 - 250*b^2
def h91H (d b : Int) : Int := 100*b^2 + 18*d
def h91V (d b : Int) : Int := 100*b^4 + 36*d*b^2 + 5*d^2

def h91 (a b : Int) : Conic :=
  let d := h91D a b
  ⟨11, h91H d b, -16*(d : Rat)^2, (a : Rat)*(b : Rat), d⟩

theorem h91_target (a b : Int) : (h91 a b).target = 100*(h91V (h91D a b) b : Rat) := by
  simp only [h91, Conic.target, h91H, h91V]
  push_cast
  grind only

theorem h91_dual_norm (d b : Int) :
    (h91V d b : Rat) = ((h91H d b : Rat)/10)^2 + 11*((2 : Rat)*(d : Rat)/5)^2 := by
  simp only [h91H, h91V]
  push_cast
  grind only

theorem h91_positive (a b : Int) (hd : (h91 a b).d ≠ 0) :
    0 < (h91V (h91D a b) b : Rat) := by
  have hs : 0 ≤ (h91 a b).d ^ 2 := by
    rcases Rat.nonneg_total (h91 a b).d with h | h
    · exact Rat.pow_nonneg h
    · have hs := Rat.pow_nonneg (n := 2) h
      grind only
  have hd2 : (h91 a b).d ^ 2 ≠ 0 := by grind only
  have hc : (h91 a b).C < 0 := by
    change -16 * (h91 a b).d ^ 2 < 0
    grind only
  have hp := target_positive (h91 a b) (show (0 : Rat) < 11 by decide) hc
  rw [h91_target] at hp
  exact (Rat.mul_pos_iff_of_pos_left (by decide : (0 : Rat) < 100)).mp hp

theorem h91_forward (a b : Int) {w y : Rat} (h : Ordinate (h91 a b) w y) :
    Norm 11 (h91V (h91D a b) b : Rat) ((h91 a b).real w / 10) (y / 10) := by
  have hn := forward (h91 a b) h
  unfold Norm at hn ⊢
  rw [h91_target] at hn
  change ((h91 a b).real w)^2 - 11*y^2 = 100*(h91V (h91D a b) b : Rat) at hn
  grind only

theorem h91_backward (a b : Int) (hd : (h91 a b).d ≠ 0) {x y : Rat}
    (h : Norm 11 (h91V (h91D a b) b : Rat) x y) :
    Ordinate (h91 a b) ((h91 a b).offset (10*x)) (10*y) := by
  apply backward (h91 a b) (show (11 : Rat) ≠ 0 by decide) hd
  unfold Norm at h ⊢
  rw [h91_target]
  change (10*x)^2 - 11*(10*y)^2 = 100*(h91V (h91D a b) b : Rat)
  grind only

theorem h91_iff_norm (a b : Int) (hd : (h91 a b).d ≠ 0) :
    (∃ w y, Ordinate (h91 a b) w y) ↔ ∃ x y, Norm 11 (h91V (h91D a b) b : Rat) x y := by
  constructor
  · rintro ⟨w, y, h⟩
    exact ⟨_, _, h91_forward a b h⟩
  · rintro ⟨x, y, h⟩
    exact ⟨_, _, h91_backward a b hd h⟩

theorem h91V_mod (a b m : Int) :
    h91V (h91D a b) b % m = h91V (h91D (a % m) (b % m)) (b % m) % m := by
  simp [h91V, h91D, Int.pow_succ, Int.mul_emod, Int.add_emod, Int.sub_emod]

end MovingOffset
