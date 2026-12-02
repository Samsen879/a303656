import CandidateSector
import StockAllocation

namespace D13CandidateSector

open D13Gaussian.Native

/-- With the previously checked stock equivalence, the source sector
recovers the row and the remaining allocation is on the actual t/C. -/
theorem native_stock_after_source_sector {d t : Nat}
    (product : d*t=S) (sector : t.Coprime H)
    (scale : F ∣ d/H) (low : eLower ≤ d/H) (high : d/H ≤ upper)
    (phase : (d/H)%rowStep=signedResidue) :
    ∃ i, d=H*(F*rowU i) ∧ t=C*(t/C) ∧ (t/C)*(F*rowU i)=originalN ∧
      (rowU i ∣ stockR1 ↔ topBlock*knownP ∣ t/C) := by
  obtain ⟨i, hSplit, hTime, hProd, _, hHigh⟩ :=
    native_split_from_source_sector product sector scale low high phase
  exact ⟨i,hSplit,hTime,hProd,
    D13StockSource.native_stock_iff_complement_allocation hHigh hProd⟩

end D13CandidateSector
