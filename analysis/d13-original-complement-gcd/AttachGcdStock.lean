import NativeGcdAllocation
import CandidateSector
import StockAllocation

namespace D13GcdAllocation

open D13Gaussian.Native

/-- The reused source-sector proof supplies the actual native quotient.
The remaining stock test is one gcd on the raw d side. -/
theorem recovered_stock_iff_forbidden_coprime {d t : Nat}
    (product : d*t=S) (sector : t.Coprime H)
    (scale : F ∣ d/H) (low : eLower ≤ d/H) (high : d/H ≤ upper)
    (phase : (d/H)%rowStep=signedResidue) :
    ∃ i, d=H*(F*rowU i) ∧ (t/C)*(F*rowU i)=originalN ∧
      d.gcd forbidden=(rowU i).gcd forbidden ∧
      (t/C).gcd forbidden=forbidden/(d.gcd forbidden) ∧
      (rowU i ∣ stockR1 ↔ d.Coprime forbidden) := by
  obtain ⟨i,hSplit,hTime,hExact,_,hCut⟩ :=
    D13CandidateSector.native_split_from_source_sector product sector scale low high phase
  exact ⟨i,hSplit,hExact,native_forbidden_gcd_of_scaled_axis hSplit,
    right_gcd_of_split native_forbidden_constants.1 (native_complement_gcd_split product hTime),
    (D13StockSource.native_stock_iff_complement_allocation hCut hExact).trans
      (native_whole_allocation_test product hTime)⟩

end D13GcdAllocation
