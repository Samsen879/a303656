import Composition

namespace D13Conditional

open ClipLedger ReceiptFold

/-- The actual covered residue and range, represented by one aggregate for the negative test. -/
def publishedReport : List Receipt :=
  [⟨⟨0, 0, 0, PublishedD13.prefixEnd⟩, PublishedD13.coveredProduct⟩]

theorem published_data :
    PublishedD13.prefixEnd = 14656 ∧ PublishedD13.wholeEnd = 16001 ∧
    PublishedD13.wholeGcd = none ∧ PublishedD13.coveredGcd = 1 ∧
    Nat.gcd PublishedD13.coveredProduct NativeBlock31.modulus = 1 := by
  decide +kernel

theorem published_prefix_geometry :
    checkCoverage PublishedD13.prefixEnd (clips publishedReport) = true := by
  have hOrd : ordered (clips publishedReport) = clips publishedReport := by
    simp [ordered, clips, publishedReport]
  rw [checkCoverage, hOrd]
  decide +kernel

theorem published_open_refuses_whole (original : List Clip) (claim : Nat) :
    reportNativeUnit claim original publishedReport = none := by
  cases h : reportNativeUnit claim original publishedReport with
  | none => rfl
  | some out =>
    have hChecked := (reportUnit_sound h).2.1.endpoints
    have hCovers : checkCoverage PublishedD13.wholeEnd (clips publishedReport) = true :=
      (check_chain_iff _ _ _).mpr hChecked
    have he := coverage_end_unique (clips publishedReport) published_prefix_geometry hCovers
    exact False.elim ((by decide +kernel : PublishedD13.prefixEnd ≠ PublishedD13.wholeEnd) he)

end D13Conditional
