import LedgerResume

namespace StockLedger

/-- Bind a submitted stage to the fields independently extracted from its sealed bytes. -/
def checkSealedStage (trusted submitted : Stage) : Bool :=
  checkStage trusted.scope trusted.input submitted &&
  decide (submitted.receiptSHA = trusted.receiptSHA) &&
  decide (submitted.retired = trusted.retired) &&
  decide (submitted.output = trusted.output)

theorem sealed_stage_sound {trusted submitted : Stage}
    (h : checkSealedStage trusted submitted = true) :
    submitted = trusted ∧ ValidStage trusted.scope trusted.input submitted := by
  simp only [checkSealedStage,Bool.and_eq_true,decide_eq_true_eq] at h
  obtain ⟨⟨⟨hShape,hReceipt⟩,hRetired⟩,hOutput⟩ := h
  have hs := check_stage_sound hShape
  refine ⟨?_,hs⟩
  cases trusted
  cases submitted
  exact Stage.mk.injEq .. ▸ ⟨hs.sameScope,hReceipt,hs.sameInput,hRetired,hOutput⟩

theorem sealed_stage_tail {trusted submitted : Stage}
    (h : checkSealedStage trusted submitted = true) :
    checkTail trusted.scope trusted.input [submitted] trusted.output = true := by
  obtain ⟨he,_⟩ := sealed_stage_sound h
  have hStage := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1).1).1
  rw [he] at hStage ⊢
  simp only [checkTail,hStage,Bool.true_and,decide_eq_true_eq]

/-- An accepted terminal draft accounts exactly for each signed key of the supplied open list. -/
theorem closed_draft_partition {test : Scope → String → Key → Bool} {scope : Scope}
    {live : List Key} {draft : List (Option Stage)} (h : closeDraft test scope live draft = true) :
    ∃ stages, draft = stages.map some ∧ live.Perm (retiredAll stages) ∧ (retiredAll stages).Nodup := by
  obtain ⟨stages,he,hCheck⟩ := closed_draft_complete h
  have hl := (Bool.and_eq_true_iff.mp hCheck).1
  exact ⟨stages,he,by simpa using ledger_partition hl,by simpa using ledger_unique hl⟩

end StockLedger
