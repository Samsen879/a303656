import TwiceLift

namespace D13DigitLift

open D13Eligibility D13Gaussian.Native

set_option maxRecDepth 7000
set_option maxHeartbeats 5000000

def rowExponent (i : Nat) : Nat := F*(rowFirst+rowStep*i)

def InSignOneCut (i : Nat) : Prop :=
  eLower ≤ rowExponent i ∧ rowExponent i ≤ upper ∧
    rowExponent i%rowStep=signedResidue ∧ rowExponent i%96=1

theorem positive_native_address :
    InSignOneCut 1385 ∧ 289∣rowExponent 1385 ∧ (rowExponent 1385/289)%17=3 ∧
    (rowExponent 1385/289)%289=156 ∧ ¬ rowExponent 1385∣originalN := by
  unfold InSignOneCut
  decide +kernel

theorem negative_native_address :
    InSignOneCut 25950 ∧ 289∣rowExponent 25950 ∧ (rowExponent 25950/289)%17=3 ∧
    (rowExponent 25950/289)%289=173 ∧ ¬ rowExponent 25950∣originalN := by
  unfold InSignOneCut
  decide +kernel

/-- A local quotient-and-trace witness on the original sign-one row.
The last two congruences use L=0 and M=141. -/
theorem positive_native_local_control :
    let e := rowExponent 1385
    (e*193)%83521=originalN%83521 ∧
    (156+13*H*e)%289=(C*193)%289 ∧
    (0*0+156*156)%289=sigma%289 ∧ (141*141+156*156)%289=upperSigma%289 := by
  decide +kernel

theorem negative_local_quotient_control :
    let e := rowExponent 25950
    (e*159)%83521=originalN%83521 ∧
    (139+13*H*e)%289=(C*159)%289 ∧
    (sigma+289-139*139%289)%289=102 ∧
    (upperSigma+289-139*139%289)%289=42 ∧
    square17 ((sigma+289-139*139%289)%17)=true ∧
    square17 ((upperSigma+289-139*139%289)%17)=true := by
  decide +kernel

/-- The changed digit rules out every compatible quotient and trace
choice at this precision, even though its first mark-two gate passes. -/
theorem negative_native_local_control :
    let e := rowExponent 25950
    ¬ ∃ k T L M, (e*k)%83521=originalN%83521 ∧
      (T+13*H*e)%289=(C*k)%289 ∧
      (L*L+T*T)%289=sigma%289 ∧ (M*M+T*T)%289=upperSigma%289 := by
  let e := rowExponent 25950
  have he : 289*(e/289)=e := Nat.mul_div_cancel' negative_native_address.2.1
  have hUnit : (e/289)%17≠0 := by decide +kernel
  have hNo : ¬TwiceDigits (e/289) := by
    unfold TwiceDigits
    decide +kernel
  exact fun h => hNo ((twice_complete_local_iff hUnit).mp (he.symm ▸ h))

end D13DigitLift
