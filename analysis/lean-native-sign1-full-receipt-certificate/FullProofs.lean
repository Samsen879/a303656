import Composition
import RunExpansion
import FinalData

namespace D13FullProofs

open ClipLedger ReceiptFold D13FullData

set_option maxRecDepth 5000
set_option maxHeartbeats 3000000

theorem rank_identity :
    wholeEnd = PublishedD13.wholeEnd ∧ wholeEnd = 16001 ∧
    firstU = NativeD13.firstU ∧ stepU = NativeD13.stepU ∧
    nativeSize = NativeD13.nativeSize ∧ clipWidth = PublishedD13.clipWidth := by
  decide +kernel

theorem modulus_eq : modulus = NativeBlock31.modulus := by
  decide +kernel

theorem native_cover :
    stockCover = [31] ∧ stockEdges = NativeD13.actualEdges ∧
      StockCover.checkCover NativeD13.stock stockEdges stockCover = true := by
  have hEdges : stockEdges = NativeD13.actualEdges := by
    rw [NativeD13.edges_exact.1]
    decide +kernel
  have hCover : stockCover = NativeD13.selected := by decide +kernel
  exact ⟨by decide +kernel, hEdges, by rw [hEdges, hCover]; exact NativeD13.native_cover.1⟩

theorem block31_order {p : Nat} (hp : PrimewiseOrder.IsPrime p) (hDiv : p ∣ modulus) :
    PrimewiseOrder.ExactOrder 3 p order := by
  rw [modulus_eq] at hDiv
  exact NativeBlock31.block31_primewise_order hp hDiv

theorem final_short_clip :
    finalIndexLo = omittedId*clipWidth ∧ finalIndexHi+1 = nativeSize ∧
    finalIndexHi+1-finalIndexLo = 213650946233 ∧ finalIndexHi+1-finalIndexLo < clipWidth ∧
    finalElo = physicalScale*(firstU + stepU*finalIndexLo) ∧
    finalEhi = physicalScale*(firstU + stepU*finalIndexHi) := by
  decide +kernel

private theorem sorted_original : ordered original = original := by
  simp [ordered, original, byStart, List.mergeSort]

theorem full_geometry : wholeCertificate wholeEnd original (clips fullGroups) = true := by
  have hClips : clips fullGroups = original := rfl
  apply (whole_check_iff _ _ _).mpr
  rw [hClips, sorted_original]
  exact ⟨by decide +kernel, rfl,
    (check_chain_iff _ _ _).mp (by decide +kernel : checkChain 0 wholeEnd original = true)⟩

theorem expanded_original_ids :
    expand (clips fullGroups) = expand original ∧
      (expand (clips fullGroups)).map Prod.fst = List.range wholeEnd := by
  have hClips : clips fullGroups = original := rfl
  simpa only [hClips, sorted_original] using whole_expanded full_geometry

theorem full_modular_fold : modProduct modulus (factors fullGroups) = fullProduct := by
  decide +kernel

theorem whole_gcd_one : Nat.gcd fullProduct modulus = fullGcd ∧ fullGcd = 1 := by
  decide +kernel

theorem actual_whole_report :
    D13Conditional.reportNativeUnit fullProduct original fullGroups = some fullProduct := by
  have hm : 0 < modulus := by decide +kernel
  have hProduct : checkWholeProduct modulus wholeEnd fullProduct original fullGroups = true :=
    (checkWholeProduct_iff _ _ _ _ _).mpr
      ⟨full_geometry, hm, full_modular_fold.symm.trans (modProduct_exact _ _)⟩
  have h : reportUnit modulus wholeEnd fullProduct original fullGroups = some fullProduct :=
    (reportUnit_iff _ _ _ _ _ _).mpr
      ⟨⟨hProduct, whole_gcd_one.1.trans whole_gcd_one.2⟩, rfl⟩
  simpa only [D13Conditional.reportNativeUnit, modulus_eq, rank_identity.1] using h

/-- The authentic candidate and terminal hypotheses remain assumptions in the actual instantiation. -/
theorem actual_conditional_exclusion {eligible : Nat → Prop} {terminals : Nat → List Nat}
    (allocation : D13Conditional.CandidateAllocationComplete eligible)
    (terminalCapture : D13Conditional.NativeTerminalComplete eligible terminals)
    (receiptProducts : D13Conditional.AuthenticReceiptProducts modulus terminals fullGroups) :
    ∀ x, ¬ eligible x := by
  rw [modulus_eq] at receiptProducts
  exact D13Conditional.whole_unit_excludes_native allocation terminalCapture receiptProducts
    actual_whole_report

theorem omission_fold :
    modProduct modulus (factors omittedGroups) = omittedProduct ∧
      Nat.gcd omittedProduct modulus = omittedGcd ∧ omittedGcd = 1 ∧ omittedProduct ≠ fullProduct := by
  decide +kernel

theorem omission_geometry : checkCoverage omittedId (clips omittedGroups) = true := by
  have hClips : clips omittedGroups = omittedManifest := rfl
  have hSorted : ordered omittedManifest = omittedManifest := by
    simp [ordered, omittedManifest, byStart, List.mergeSort]
  rw [checkCoverage, hClips, hSorted]
  decide +kernel

theorem missing_last_clip :
    omittedId = 16000 ∧ ¬ ∃ c ∈ clips omittedGroups, c.Covers omittedId := by
  refine ⟨by decide +kernel, ?_⟩
  intro h
  exact (Nat.lt_irrefl omittedId) ((coverage_sound _ _ omission_geometry omittedId).mpr h)

theorem omitted_last_rejected (manifest : List Clip) (claim : Nat) :
    D13Conditional.reportNativeUnit claim manifest omittedGroups = none := by
  cases h : D13Conditional.reportNativeUnit claim manifest omittedGroups with
  | none => rfl
  | some out =>
    have hi : omittedId < PublishedD13.wholeEnd := by decide +kernel
    exact False.elim (missing_last_clip.2 (((reportUnit_sound h).2.1.coverage omittedId).mp hi))

end D13FullProofs
