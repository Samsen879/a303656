import CurveContract
import CertData

namespace D13TopCert

open D13StockSplit

theorem archived_row_count : rows.length = 11 := by decide +kernel

/-- Exact original data; reuse already checked acceptance and leaf primality. -/
theorem archived_top_from_separate_contracts
    (realize : RealizesReducedCurves) (hasse : HasseUpper)
    {inverses : List (List Nat)}
    (accepted : checkChain top rows inverses leaf = true)
    (leafProved : PrimeBlock leaf) : PrimeBlock top :=
  checked_chain_prime (transfer_from_separate_contracts realize hasse) accepted leafProved

end D13TopCert
