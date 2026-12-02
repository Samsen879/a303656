import ArchivedAttachment
import CertChecks

namespace D13TopCert

open D13StockSplit

/-- Instantiate with the prior kernel-checked trial division and the exact archived
inverse trace already loaded from the prior proof cache. -/
theorem archived_prime_with_verified_inputs
    (realize : RealizesReducedCurves) (hasse : HasseUpper) : PrimeBlock top := by
  have hLeaf : PrimeBlock leaf := by
    apply prime_of_no_small_prime (B := 449) (by decide +kernel) (by decide +kernel)
    intro p hp hlt
    exact leaf_trial_division ⟨p,hlt⟩ hp.1
  exact archived_top_from_separate_contracts realize hasse checked_archived_chain hLeaf

end D13TopCert
