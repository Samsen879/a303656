import FloorParts0
import NativeOrderData

namespace D13PrimeFloor

open RouteKernel PrimewiseOrder

set_option maxRecDepth 6000
set_option maxHeartbeats 2500000

theorem block35_interval_checked :
    UnitCover block35.modulus progressionFirst 46512 0 progressionCount :=
  coveredFrom0

theorem block35_order_checked :
    checkInverseOrder block35.modulus D13NativeBlockOrders.row35 = true := by
  decide +kernel

/-- Actual block 35 has no prime in the interval from the inherited floor
through the last integer below the least sufficient cube floor. -/
theorem block35_revised_bound {p : Nat} (hp : IsPrime p) (hd : p∣block35.modulus)
    (old : inheritedFloor ≤ p) : revisedFloor ≤ p := by
  by_cases h : revisedFloor ≤ p
  · exact h
  · have hRes : p%46512=1%46512 := prime_residue_of_order hp
      (inverse_order_sound block35_order_checked hp hd)
    have hEnd := block35_progression_identity.2.2.2.2.2.2.2
    have hFirst := block35_progression_identity.2.2.2.1
    have hCert : UnitCover block35.modulus (orderFloor inheritedFloor 46512)
        46512 0 progressionCount := by
      rw [hFirst]
      exact block35_interval_checked
    have hP := exclude_covered_residue (by decide : 1 < 46512) old
      (by omega : p ≤ revisedFloor-1) hRes (by rwa [hFirst]) hCert hd
    have hGt := hp.1
    omega

/-- The original physical cut still rules out three prime factors if the
weaker common floor is available. No change to EL or EU is involved. -/
theorem original_two_factors_with_revised_floor {x : Nat}
    (hLo : D13FactorRoute.lower ≤ D13FactorRoute.physical x)
    (hHi : D13FactorRoute.physical x ≤ D13FactorRoute.upper)
    (large : D13FactorRoute.LargePrimeFactors (D13FactorRoute.nativeU x) revisedFloor) :
    IsPrime (D13FactorRoute.nativeU x) ∨
      ∃ p q, IsPrime p ∧ IsPrime q ∧ D13FactorRoute.nativeU x=p*q := by
  obtain ⟨hPos,_⟩ := D13FactorRoute.native_factor_bounds hLo hHi
  have hTop : D13FactorRoute.upper <
      D13FactorRoute.scale*(revisedFloor*revisedFloor*revisedFloor) := by decide +kernel
  exact D13FactorRoute.at_most_two_primes hPos
    (Nat.lt_of_mul_lt_mul_left (Nat.lt_of_le_of_lt hHi hTop)) large

end D13PrimeFloor
