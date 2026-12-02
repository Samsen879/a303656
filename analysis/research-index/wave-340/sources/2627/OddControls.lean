import OddValuation

open MovingOffset

namespace OddValuationControls

private theorem prime3 : PrimeByDivisors 3 :=
  primeOfTrial 3 2 (by decide) (by decide) (by decide)

private theorem minusOneNonsquare3 (r : Int) : r^2%3 ≠ (-1 : Int)%3 :=
  noRootOfBlock 3 (-1) (by decide) 2 (by decide) (by decide) r

example : ¬ ∃ x y : Int, x^2 - (-1)*y^2 = 27 :=
  rejectOddIntegerNorm 3 (by decide) (-1) 27 prime3 minusOneNonsquare3 3
    (by decide) (by decide)

private def signedUnreduced : OddCertificate := ⟨-3,-81,1,4⟩

-- An unreduced fraction with both signs negative still has valuation -3.
theorem acceptedFraction : signedUnreduced.check 3 (1/27 : Rat) = true := by decide +kernel

theorem rejectsNegativeValuation : ¬ ∃ x y, Norm (-1) (1/27) x y :=
  signedUnreduced.reject 3 (by decide) (-1) (1/27) prime3 minusOneNonsquare3 acceptedFraction

example : ¬ ∃ x y, Norm (-1/4) (1/27) x y :=
  rejectOddRationalCoefficient 3 (by decide) (-1) (-1/4) (1/27) (1/2)
    (by decide +kernel) prime3 minusOneNonsquare3 signedUnreduced acceptedFraction

-- A genuine rational norm of valuation -2 at p=3.
example : Norm (-1) (2/9) (1/3) (1/3) := by unfold Norm; decide +kernel
example : ExactPower 3 0 2 ∧ ExactPower 3 2 9 := by decide
example : (OddCertificate.mk 2 9 0 2).check 3 (2/9) = false := by decide +kernel
example : (OddCertificate.mk 2 9 0 3).check 3 (2/9) = false := by decide +kernel
example : (OddCertificate.mk (-3) (-81) 1 4).check 3 (1/9) = false := by decide +kernel
example : (OddCertificate.mk 0 0 0 0).check 3 0 = false := by decide +kernel

#print axioms MovingOffset.rejectOddIntegralTarget
#print axioms MovingOffset.clearDenominators
#print axioms MovingOffset.clearTargetDenominator
#print axioms MovingOffset.fractionExponent_invariant
#print axioms MovingOffset.OddCertificate.reject
#print axioms OddValuationControls.rejectsNegativeValuation

end OddValuationControls
