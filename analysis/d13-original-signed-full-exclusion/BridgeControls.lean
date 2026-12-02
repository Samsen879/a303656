import Bridge
import Controls17

namespace D13SourceBridge

open D13Conditional RouteKernel

theorem original_fold_omission_rejected :
    Nat.gcd D13FullData.omittedProduct D13FullData.modulus = 1 ∧
    reportNativeUnit D13FullData.omittedProduct D13FullData.original
      D13FullData.omittedGroups = none :=
  ⟨D13FullProofs.omission_fold.2.1.trans D13FullProofs.omission_fold.2.2.1,
   D13FullProofs.omitted_last_rejected _ _⟩

open D13Gate17 (unsupported)

/-- Dropping stock support allows an in-window signed fixture with the exact equations
and both sets of raw residues but a failing late-gate check. -/
theorem original_stock_omission_control :
    InPhysicalWindow unsupported.x ∧
    NativeResidues unsupported.R unsupported.G unsupported.N 1 unsupported.sigma unsupported.A ∧
    D13Gate19.Equations D13FullData.physicalScale unsupported.G unsupported.N 1 unsupported.sigma
      unsupported.A (nativeU unsupported.x) unsupported.k unsupported.T unsupported.L unsupported.M ∧
    physicalExponent unsupported.x % 96 = 1 ∧
    Nat.gcd (physicalExponent unsupported.x) unsupported.R ≠ physicalExponent unsupported.x ∧
    gatesAt NativeD13.lateGates NativeD13.firstU NativeD13.stepU unsupported.x = false := by
  obtain ⟨h17, h19, hEq, hR, hSign, _, hFail, _, _⟩ :=
    D13Gate17.synthetic_support_necessary
  obtain ⟨hF, hFirst, hStep, _⟩ := native_checker_identity
  refine ⟨(physical_window_iff_index_bound _).mpr (by decide +kernel),
    ⟨h17, h19, hR⟩, ?_, ?_, ?_, by decide +kernel⟩
  · simpa only [nativeU, hF, hFirst, hStep] using hEq
  · simpa only [physicalExponent, nativeU, hF, hFirst, hStep] using hSign
  · simpa only [physicalExponent, nativeU, hF, hFirst, hStep] using hFail

end D13SourceBridge
