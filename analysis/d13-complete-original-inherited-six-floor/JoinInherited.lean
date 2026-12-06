import BaselineNative
import RemainingNative

namespace D13PrimeFloor

open D13FactorRoute

/-- The six inherited interval proofs, restricted to prime divisors of
an original quotient dividing the exact native reduced stock. -/
theorem original_candidate_inherited_floor {u : Nat}
    (stock : u ∣ D13Gaussian.Native.stockR1) : LargePrimeFactors u inheritedFloor :=
  inherited_for_original_candidate stock (inherited_formerly_open_candidate_blocks u)

end D13PrimeFloor
