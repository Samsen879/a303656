import NativeClips
import RunExpansion

namespace D13Native

open ClipLedger

theorem ordered_report : ordered reported = reported := by
  simp [ordered, reported, byStart, List.mergeSort]

theorem prefix_accepted : wholeCertificate prefixEnd original reported = true := by
  apply (whole_check_iff prefixEnd original reported).mpr
  refine ⟨by decide +kernel, rfl, ?_⟩
  rw [ordered_report]
  simp [prefixEnd, reported, Chain]

theorem prefix_exact :
    expand reported = expand original ∧ (expand reported).map Prod.fst = List.range prefixEnd := by
  have h := whole_expanded prefix_accepted
  have hOriginal : ordered original = original := ordered_report
  simpa only [ordered_report, hOriginal] using h

theorem full_rejected (manifest : List Clip) :
    wholeCertificate wholeEnd manifest reported = false := by
  have hPrefix : checkCoverage prefixEnd reported = true :=
    (check_chain_iff _ _ _).mpr (whole_sound _ _ _ prefix_accepted).endpoints
  cases h : checkCoverage wholeEnd reported
  · simp [wholeCertificate, h]
  · have he := coverage_end_unique reported hPrefix h
    exact False.elim ((by decide +kernel : prefixEnd ≠ wholeEnd) he)

/-- The changed report has the same owner-pair membership except for the omitted ID. -/
theorem omission_exact (i p : Nat) :
    (i, p) ∈ expand omitted ↔ (i, p) ∈ expand reported ∧ i ≠ omittedId := by
  simp [omitted, reported, omittedId, Clip.Covers] <;> omega

theorem omission_rejected (manifest : List Clip) :
    wholeCertificate prefixEnd manifest omitted = false := by
  cases h : wholeCertificate prefixEnd manifest omitted
  · rfl
  · have hInside : omittedId < prefixEnd := by decide +kernel
    obtain ⟨c, hMem, hHit⟩ := (whole_sound _ _ _ h).coverage omittedId |>.mp hInside
    have hPair : (omittedId, c.plan) ∈ expand omitted :=
      List.mem_flatMap.mpr ⟨c, hMem, (mem_expandRun _ _ _).mpr ⟨hHit, rfl⟩⟩
    exact False.elim (((omission_exact _ _).mp hPair).2 rfl)

end D13Native
