import H91
import NormComposition
import TwoSquareDescent

namespace MovingOffset

def squareOrientation (x y : Rat) : Rat × Rat :=
  if x=0 then (y,x) else (x,y)

theorem squareOrientation_spec {F x y : Rat} (hF : 0 < F)
    (hxy : x^2+y^2=F) :
    (squareOrientation x y).1 ≠ 0 ∧
      Norm (-1 : Rat) F (squareOrientation x y).1 (squareOrientation x y).2 := by
  unfold squareOrientation Norm
  split
  · constructor
    · intro hy
      change y = 0 at hy
      grind only
    · grind only
  · exact ⟨by assumption, by grind only⟩

private theorem ratSqNonnegative (x : Rat) : 0 ≤ x^2 := by
  rcases Rat.nonneg_total x with hx | hx
  · exact Rat.pow_nonneg hx
  · have h := Rat.pow_nonneg (n := 2) hx
    grind only

theorem real_nonzero_of_positive_norm {A F x y : Rat}
    (hA : 0 ≤ A) (hF : 0 < F) (hn : Norm A F x y) : x ≠ 0 := by
  intro hx
  unfold Norm at hn
  have h := Rat.mul_nonneg hA (ratSqNonnegative y)
  rw [hx, show (0 : Rat)^2 = 0 by decide +kernel] at hn
  grind only

def h91DualPoint (a b : Int) : Rat × Rat :=
  let d := h91D a b
  ((h91H d b : Rat)/10, (2 : Rat)*(d : Rat)/5)

theorem h91DualPoint_spec (a b : Int) :
    Norm (-11 : Rat) (h91V (h91D a b) b : Rat) (h91DualPoint a b).1 (h91DualPoint a b).2 := by
  have h := h91_dual_norm (h91D a b) b
  simp only [Norm, h91DualPoint]
  grind only

def h91NormFromSquares (a b r s : Int) : Rat × Rat :=
  let P := h91DualPoint a b
  let Q := squareOrientation (r : Rat) (s : Rat)
  composeWithSign (h91V (h91D a b) b : Rat) P.1 P.2 Q.1 Q.2

def h91OffsetFromSquares (a b r s : Int) : Rat × Rat :=
  let P := h91NormFromSquares a b r s
  ((h91 a b).offset (10*P.1), 10*P.2)

private theorem h91d_cast_ne (a b : Int) (hd : h91D a b ≠ 0) :
    (h91 a b).d ≠ 0 := by
  change ((h91D a b : Int) : Rat) ≠ 0
  exact_mod_cast hd

/-- Construct both the rational offset and the ordinate from integer squares. -/
theorem h91OffsetFromSquares_spec (a b r s : Int) (hd : h91D a b ≠ 0)
    (hrs : r^2+s^2=h91V (h91D a b) b) :
    Ordinate (h91 a b) (h91OffsetFromSquares a b r s).1 (h91OffsetFromSquares a b r s).2 := by
  have hd' := h91d_cast_ne a b hd
  have hv : (r : Rat)^2+(s : Rat)^2=(h91V (h91D a b) b : Rat) := by exact_mod_cast hrs
  obtain ⟨hne, hn⟩ := squareOrientation_spec (h91_positive a b hd') hv
  have h := composeWithSign_spec (h91DualPoint_spec a b) hn (Or.inr hne)
  rw [show (-11 : Rat)*(-1) = 11 by decide +kernel] at h
  change Norm 11 (h91V (h91D a b) b : Rat)
    (h91NormFromSquares a b r s).1 (h91NormFromSquares a b r s).2 at h
  exact h91_backward a b hd' h

theorem h91Squares_of_offset (a b : Int) (hd : h91D a b ≠ 0) {w y : Rat}
    (hy : Ordinate (h91 a b) w y) : TwoSquares (h91V (h91D a b) b) := by
  have hd' := h91d_cast_ne a b hd
  have hn := h91_forward a b hy
  have hx := real_nonzero_of_positive_norm (by decide : (0 : Rat) ≤ 11)
    (h91_positive a b hd') hn
  have hc := composeWithSign_spec (h91DualPoint_spec a b) hn (Or.inr hx)
  rw [show (-11 : Rat)*11 = -121 by decide +kernel] at hc
  obtain ⟨c,d,h⟩ : ∃ c d : Rat, Norm (-121 : Rat) (h91V (h91D a b) b : Rat) c d :=
    ⟨_,_,hc⟩
  apply rationalSquares_to_integer (x := c) (y := 11*d)
  unfold Norm at h
  grind only

/-- The moving-offset characterization holds for any integer pair with d ≠ 0. -/
theorem h91_iff_twoSquares (a b : Int) (hd : h91D a b ≠ 0) :
    (∃ w y : Rat, Ordinate (h91 a b) w y) ↔ TwoSquares (h91V (h91D a b) b) := by
  constructor
  · rintro ⟨w,y,h⟩
    exact h91Squares_of_offset a b hd h
  · rintro ⟨r,s,h⟩
    exact ⟨_,_,h91OffsetFromSquares_spec a b r s hd h⟩

def h91TwoSquareCheck (a b r s : Int) : Bool :=
  decide (h91D a b ≠ 0 ∧ r^2+s^2=h91V (h91D a b) b)

theorem h91TwoSquareCheck_iff (a b r s : Int) :
    h91TwoSquareCheck a b r s = true ↔ h91D a b ≠ 0 ∧ r^2+s^2=h91V (h91D a b) b := by
  simp [h91TwoSquareCheck]

theorem h91TwoSquareCheck_sound (a b r s : Int) (h : h91TwoSquareCheck a b r s = true) :
    Ordinate (h91 a b) (h91OffsetFromSquares a b r s).1 (h91OffsetFromSquares a b r s).2 := by
  obtain ⟨hd,hrs⟩ := (h91TwoSquareCheck_iff a b r s).mp h
  exact h91OffsetFromSquares_spec a b r s hd hrs

end MovingOffset
