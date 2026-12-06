import NativeStock

namespace D13Gaussian.Native

set_option maxRecDepth 5000
set_option maxHeartbeats 2500000

/-- The saved mixed divisor is in the physical window and has positive head,
but its whole quotient belongs to P. Its original sign is 17. -/
theorem archived_mixed_stock_near_miss :
    eLower ≤ controlE ∧ controlE ≤ upper ∧ controlE % 96 = 17 ∧
    controlE = F*controlU ∧ controlE ∣ originalN ∧
    13*H*controlE < C*(originalN/controlE) ∧
    controlE.gcd topBlock = 1 ∧ 1 < controlU ∧ controlE.gcd knownP = controlU ∧
    controlE.gcd stockR = F ∧ controlE.gcd stockR ≠ controlE := by
  decide +kernel

/-- A separate saved sign-1 divisor has positive head but lacks the q*p3 factor. -/
theorem archived_sign1_forced_factor_near_miss :
    eLower ≤ signOneE ∧ signOneE ≤ upper ∧ signOneE % 96 = 1 ∧
    signOneE ∣ originalN ∧ (originalN/signOneE) % 864 = 305 ∧
    13*H*signOneE < C*(originalN/signOneE) ∧ ¬ F ∣ signOneE := by
  decide +kernel

theorem archived_anchor_split_still_required : ¬ H ∣ d :=
  exact_anchor_identity.2.2.2.2

theorem structural_forced_factor_control :
    F % 96 = 1 ∧ F ∣ originalN ∧ F.gcd knownP = 1 ∧ F.gcd stockR = F ∧ F < eLower := by
  decide +kernel

/-- The upper cut alone cannot discard a composite top block. -/
theorem composite_top_near_miss :
    97 % 96 = 1 ∧ 97 < 194 ∧ 97 ∣ (194*5 : Nat) ∧
    Nat.Coprime 194 5 ∧ Nat.gcd 97 5 ≠ 97 := by
  decide +kernel

end D13Gaussian.Native
