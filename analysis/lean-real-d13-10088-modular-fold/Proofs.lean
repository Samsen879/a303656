import NativeData

namespace D13NativeFold

open ClipLedger ReceiptFold

theorem block31_bits : 2 ^ 3634 ≤ modulus ∧ modulus < 2 ^ 3635 := by
  decide +kernel

/-- Reuse the verified arithmetic and ledger composition at the sixth-wave seam. -/
theorem seam_compose :
    checkChain 0 prefixEnd (clips coveredGroups) = true ∧
      modProduct modulus (factors coveredGroups) =
        (modProduct modulus (factors (coveredGroups.take 6)) *
          modProduct modulus (factors (coveredGroups.drop 6))) % modulus := by
  have h := adjacent_compose (lo := 0) (mid := omittedId) (hi := prefixEnd)
    (left := coveredGroups.take 6) (right := coveredGroups.drop 6)
    (m := modulus) (by decide +kernel) (by decide +kernel) rfl rfl
  simpa only [List.take_append_drop] using h

theorem covered_fold : modProduct modulus (factors coveredGroups) = coveredProduct := by
  decide +kernel

theorem covered_gcd : Nat.gcd coveredProduct modulus = coveredGcd ∧ coveredGcd = 1 := by
  decide +kernel

theorem covered_ledger : wholeCertificate prefixEnd original (clips coveredGroups) = true := by
  have hManifest : clips coveredGroups = original := rfl
  have hSorted : ordered original = original := by
    simp [ordered, original, byStart, List.mergeSort]
  apply (whole_check_iff _ _ _).mpr
  rw [hManifest, hSorted]
  exact ⟨by decide +kernel, rfl, (check_chain_iff _ _ _).mp seam_compose.1⟩

theorem prefix_report :
    reportUnit modulus prefixEnd coveredProduct original coveredGroups = some coveredProduct := by
  have hPos : 0 < modulus := by decide +kernel
  have hCheck : checkWholeProduct modulus prefixEnd coveredProduct original coveredGroups = true :=
    (checkWholeProduct_iff _ _ _ _ _).mpr
      ⟨covered_ledger, hPos, covered_fold.symm.trans (modProduct_exact _ _)⟩
  exact (reportUnit_iff _ _ _ _ _ _).mpr
    ⟨⟨hCheck, covered_gcd.1.trans covered_gcd.2⟩, rfl⟩

/-- No change to the proposed manifest or residue can extend the covered prefix. -/
theorem whole_rejected (manifest : List Clip) (claim : Nat) :
    reportUnit modulus wholeEnd claim manifest coveredGroups = none := by
  have hCoverage : checkCoverage prefixEnd (clips coveredGroups) = true :=
    (check_chain_iff _ _ _).mpr (whole_sound _ _ _ covered_ledger).endpoints
  cases h : reportUnit modulus wholeEnd claim manifest coveredGroups with
  | none => rfl
  | some out =>
    have hFull := (check_chain_iff _ _ _).mpr (reportUnit_sound h).2.1.endpoints
    have hEnd := coverage_end_unique (clips coveredGroups) hCoverage hFull
    exact False.elim ((by decide +kernel : prefixEnd ≠ wholeEnd) hEnd)

theorem omission_fold : modProduct modulus (factors omittedGroups) = omittedProduct := by
  decide +kernel

theorem omission_gcd : Nat.gcd omittedProduct modulus = omittedGcd ∧ omittedGcd = 1 := by
  decide +kernel

theorem omission_changes_product : omittedProduct ≠ coveredProduct := by
  decide +kernel

theorem omitted_clip_missing : ¬ ∃ c ∈ clips omittedGroups, c.Covers omittedId := by
  simp [clips, omittedGroups, group0, group1, group2, group3, group4, group5,
    omissionGroup6, group7, omittedId, Clip.Covers]

/-- Even the exact omission product with gcd 1 cannot certify a window containing ID 8472. -/
theorem omission_rejected (n : Nat) (manifest : List Clip) (claim : Nat) (hInside : omittedId < n) :
    reportUnit modulus n claim manifest omittedGroups = none := by
  cases h : reportUnit modulus n claim manifest omittedGroups with
  | none => rfl
  | some out =>
    exact False.elim (omitted_clip_missing (((reportUnit_sound h).2.1.coverage omittedId).mp hInside))

end D13NativeFold
