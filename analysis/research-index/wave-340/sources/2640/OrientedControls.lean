import H91Oriented31

open MovingOffset MovingOffset.ClockLift MovingOffset.Unit31

namespace OrientedControls

theorem realOrientation : Oriented31 7969 504 1 :=
  ⟨by decide,by decide,by decide⟩

theorem realIntegral : h91IntegerValue 7969 504 1995589395946 = 6360495053733130^2 := by decide
example : h91IntegerValue 7969 504 1995589395946 ≠ 6360495053733131^2 := by decide

example : h91V (h91D 7969 504) 504 = 1765775^2+1828454^2 := by decide
example : integralOffsetFromNorm 7969 504 2109537557414420 = 1995589395946 := by decide
example : h91IntegerValue 7969 504 (integralOffsetFromNorm 7969 504 2109537557414420) =
    (10*636049505373313)^2 :=
  realOrientation.offsetFromMatched _ _ (by decide) (by decide) (by decide)

example : ∃ w y : Int, h91IntegerValue 7969 504 w=y^2 :=
  realOrientation.upgradeFromIntegralNorm (2109537557414420,636049505373313) (by decide)

example : Congruent 31 (28^2) (h91IntegerValue 7969 504 0) := by decide
example : Congruent 31 (2*28*5) 1 := by decide
example : squareLiftStep31 (h91IntegerValue 7969 504 0) 28 5 1 = 369 := by decide
example : Congruent 961 (369^2) (h91IntegerValue 7969 504 0) := by decide
example : ¬ Congruent 961 (28^2) (h91IntegerValue 7969 504 0) := by decide

example : Int.gcd 7969 (-504) = 1 ∧ h91D 7969 (-504) = 31^2 ∧
    h91V (h91D 7969 (-504)) (-504) = 1765775^2+1828454^2 ∧
    ¬ Congruent 31 7969 (8*(-504)) := by decide

theorem mirrorRational : ∃ w y : Rat, Ordinate (h91 7969 (-504)) w y :=
  (h91_iff_twoSquares 7969 (-504) (by decide)).mpr ⟨1765775,1828454,by decide⟩

/-- Reversing the orientation retains the two squares, but excludes every integer offset. -/
theorem mirrorNoIntegral : ¬ ∃ w y : Int, h91IntegerValue 7969 (-504) w=y^2 := by
  rintro ⟨w,y,hw⟩
  have h := h91IntegerValue_fixed_mod 7969 (-504) w 31 (by decide)
  rw [hw] at h
  have hv : Congruent 31 (h91IntegerValue 7969 (-504) 0) 12 := by decide
  have hy := h.trans hv
  obtain ⟨r,hr⟩ := finResidue y (by decide : 0 < 31)
  have hr' : Congruent 31 y (r.val : Int) := by rw [hr]; exact Int.dvd_self_sub_emod
  have hsmall : ∀ r : Fin 31, ¬ Congruent 31 ((r.val : Int)^2) 12 := by decide +kernel
  exact hsmall r ((hr'.pow 2).symm.trans hy)

theorem realViaFullUpgrade : ∃ w y : Int, h91IntegerValue 7969 504 w=y^2 :=
  realOrientation.integerOffset_iff_twoSquares.mpr ⟨1765775,1828454,by decide⟩

theorem nonH91NormDescent : ∃ x y : Int, x^2-11*y^2=1 :=
  Norm11.integralOfRational (x := 6/5) (y := 1/5) (by unfold Norm; decide +kernel)

#print axioms MovingOffset.Norm11.euclideanRemainders
#print axioms MovingOffset.Norm11.integralOfRational
#print axioms MovingOffset.Oriented31.integerOffset_iff_twoSquares
#print axioms MovingOffset.Oriented31.rationalOffset_iff_integerOffset
#print axioms MovingOffset.Oriented31.integerOrdinate_iff_twoSquares
#print axioms OrientedControls.realViaFullUpgrade
#print axioms MovingOffset.ClockLift.squareLift31
#print axioms MovingOffset.Unit31.stride_exact
#print axioms MovingOffset.Unit31.normOnePower
#print axioms MovingOffset.Unit31.signUnit_real11
#print axioms MovingOffset.Oriented31.targetAtD
#print axioms MovingOffset.Oriented31.upgradeFromIntegralNorm
#print axioms OrientedControls.mirrorNoIntegral

end OrientedControls
