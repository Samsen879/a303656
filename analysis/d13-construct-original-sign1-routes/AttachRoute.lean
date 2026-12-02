import NativeFactorRoute
import Bridge

namespace D13FactorRoute

theorem original_inputs_agree :
    scale = D13FullData.physicalScale ∧
    lower = D13SourceBridge.exponentLow ∧ upper = D13SourceBridge.exponentHigh := by
  decide +kernel

/-- Exact replacement for the prior aggregate route/prime-allocation premise. -/
theorem original_allocation_from_factor_data {eligible : Nat → Prop}
    (residues : NativePrimeResidues)
    (cut : ∀ x, eligible x → D13SourceBridge.InPhysicalWindow x)
    (support : ∀ x, eligible x → D13Conditional.nativeU x∣D13Gaussian.Native.stockR1)
    (large : ∀ x, eligible x → LargePrimeFactors (D13Conditional.nativeU x) NativeD13.primeFloor) :
    D13SourceBridge.NativeRouteAllocation eligible := by
  intro x hx
  have hw := cut x hx
  have hCut : lower ≤ physical x ∧ physical x ≤ upper := by
    simpa only [D13SourceBridge.InPhysicalWindow, D13SourceBridge.physicalExponent,
      D13Conditional.nativeU, physical, nativeU,
      original_inputs_agree.1, original_inputs_agree.2.1, original_inputs_agree.2.2] using hw
  obtain ⟨r,hr,hW,hR⟩ :=
    original_route_from_prime_factors residues hCut.1 hCut.2 (support x hx) (large x hx)
  exact ⟨r,hr,hR,hW.edgeWitness⟩

end D13FactorRoute
