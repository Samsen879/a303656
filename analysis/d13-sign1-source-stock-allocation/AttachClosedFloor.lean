import StockAllocation
import JoinInherited

namespace D13StockSource

open D13Gaussian.Native

theorem original_native_row_identity (i : Nat) : rowU i = D13FactorRoute.nativeU i := rfl

/-- Reuse the checked inherited floor after deriving the stock premise
from the exact split and the explicitly stated source allocation. -/
theorem original_split_gives_stock_and_floor {i d t : Nat}
    (split : d = H*(F*rowU i)) (product : d*t = S) (cut : F*rowU i ≤ upper)
    (allocation : topBlock*knownP ∣ originalN/(F*rowU i)) :
    D13FactorRoute.nativeU i ∣ stockR1 ∧
      D13FactorRoute.LargePrimeFactors (D13FactorRoute.nativeU i)
        D13PrimeFloor.inheritedFloor := by
  have h := native_stock_from_candidate_split split product cut allocation
  rw [original_native_row_identity] at h
  exact ⟨h,D13PrimeFloor.original_candidate_inherited_floor h⟩

end D13StockSource
