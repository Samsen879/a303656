import H91TwoSquares

open MovingOffset

namespace GlobalControls

private abbrev a : Int := 7969
private abbrev b : Int := 504
private abbrev w : Int := 1995589395946
private abbrev y : Int := 6360495053733130
private abbrev r : Int := 1765775
private abbrev s : Int := 1828454

example : h91D a b = 31^2 ∧ Int.gcd a b = 1 ∧ a % 31 = (8*b) % 31 := by decide
example : h91V (h91D a b) b = 6461205380741 := by decide
example : check (h91 a b) (.integral w y) = true := by decide +kernel
example : check (h91 a b) (.integral w (y+1)) = false := by decide +kernel
example : h91TwoSquareCheck a b r s = true := by decide
example : h91TwoSquareCheck a b r (s+1) = false := by decide

theorem realPositiveFromSquares :
    Ordinate (h91 a b) (-21626500051414/5174582341) (8785721470/5384581) := by
  have h := h91TwoSquareCheck_sound a b r s (by decide)
  have hpoint : h91OffsetFromSquares a b r s =
      ((-21626500051414/5174582341 : Rat), (8785721470/5384581 : Rat)) := by
    decide +kernel
  rw [hpoint] at h
  exact h

theorem realPositiveToSquares : TwoSquares (h91V (h91D a b) b) :=
  h91Squares_of_offset a b (by decide)
    ((check_integral (h91 a b) w y).mp (by decide +kernel))

example : h91D 1 1 = -249 ∧ h91TwoSquareCheck 1 1 55 546 = true := by decide
example : h91TwoSquareCheck 0 0 0 0 = false := by decide

-- The original real-coordinate sum is zero, but the sign-adjusted witness works.
example : composeWithSign 5 1 2 (-1) 2 = (3,2) := by decide +kernel
example : squareOrientation 0 3 = (3,0) := by decide +kernel

-- A non-H91 cleared witness follows two strict denominator decreases.
example : (11 : Int)^2+82^2=5*37^2 ∧
    descentDigit 11 82 37 = 5 ∧ descentPoint 5 11 82 37 = (-11,2) ∧
    ((-11 : Int)^2+2^2=5*5^2) ∧
    descentDigit (-11) 2 5 = 1 ∧ descentPoint 5 (-11) 2 5 = (-1,-2) ∧
    descentDigit (-1) (-2) 1 = 0 := by decide

example : (descendTwoSquares 5 11 82 37 (by decide) (by decide)).val = (-1,-2) := by
  decide +kernel

theorem nonH91Descent : TwoSquares 5 :=
  rationalSquares_to_integer (x := 11/37) (y := 82/37) (by decide +kernel)

#print axioms MovingOffset.composeNorm
#print axioms MovingOffset.realWithSign_nonzero
#print axioms MovingOffset.descendTwoSquares
#print axioms MovingOffset.rationalSquares_iff_integer
#print axioms MovingOffset.h91_iff_twoSquares
#print axioms MovingOffset.h91TwoSquareCheck_sound
#print axioms GlobalControls.realPositiveFromSquares
#print axioms GlobalControls.realPositiveToSquares
#print axioms GlobalControls.nonH91Descent

end GlobalControls
