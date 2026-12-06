import LedgerSeal
import NativeFourToTwo
import ResumeChecks

namespace StockLedger.FrontierChecks

open NativeData

def through3144 : List Stage := ResumeChecks.through3134 ++ [NativeFourToTwo.stage]

theorem native_3144_seam :
    NativeFourToTwo.scope = scope ∧ NativeFourToTwo.input = Native3134.output ∧
    checkSealedStage NativeFourToTwo.stage NativeFourToTwo.stage = true := by
  decide +kernel

theorem native_3144_tail :
    checkTail scope Native3134.output [NativeFourToTwo.stage] NativeFourToTwo.output = true :=
  sealed_stage_tail native_3144_seam.2.2

theorem native_prefix_join : checkLedger scope initial through3144 NativeFourToTwo.output = true :=
  checked_ledger_append ResumeChecks.native_prefix_join native_3144_tail

theorem native_3144_accounting :
    through3144.length = 18 ∧ (retiredAll through3144).length = 36 ∧
    NativeFourToTwo.output = [(17,.seventeen),(1,.one)] ∧
    (retiredAll through3144 ++ NativeFourToTwo.output).Nodup := by
  exact ⟨by decide +kernel,by decide +kernel,by decide +kernel,ledger_unique native_prefix_join⟩

private def wrongSignedRetirement : Stage :=
  { NativeFourToTwo.stage with
    retired := [(193,.one),(17,.seventeen)]
    output := [(17,.one),(1,.one)] }

theorem native_wrong_signed_retirement :
    checkStage scope Native3134.output wrongSignedRetirement = true ∧
    checkSealedStage NativeFourToTwo.stage wrongSignedRetirement = false := by
  decide +kernel

theorem native_seal_controls :
    checkSealedStage NativeFourToTwo.stage
      {NativeFourToTwo.stage with receiptSHA := Native3134.stage.receiptSHA} = false ∧
    checkSealedStage NativeFourToTwo.stage
      {NativeFourToTwo.stage with scope := {scope with lowerHeight := scope.lowerHeight+1}} = false ∧
    checkSealedStage NativeFourToTwo.stage
      {NativeFourToTwo.stage with input := Native3134.output.reverse} = false ∧
    checkSealedStage NativeFourToTwo.stage
      {NativeFourToTwo.stage with output := NativeFourToTwo.output.reverse} = false ∧
    checkSealedStage NativeFourToTwo.stage
      {NativeFourToTwo.stage with retired := [(193,.one)]} = false ∧
    checkTail scope Native3134.output [] NativeFourToTwo.output = false := by
  decide +kernel

def checkLastTwo (test : Scope → String → Key → Bool) (draft : List (Option Stage)) : Bool :=
  closeDraft test scope NativeFourToTwo.output draft

private def retireOnlyOne : Stage :=
  ⟨scope,"",NativeFourToTwo.output,[(17,.seventeen)],[(1,.one)]⟩

theorem native_terminal_rejections :
    checkLastTwo (fun _ _ _ => true) [] = false ∧
    checkLastTwo (fun _ _ _ => true) [none] = false ∧
    checkLastTwo (fun _ _ _ => true) [some NativeFourToTwo.stage] = false ∧
    checkLastTwo (fun _ _ _ => true) [some retireOnlyOne] = false := by
  decide +kernel

theorem native_not_empty : checkLedger scope initial through3144 [] = false := by
  cases h : checkLedger scope initial through3144 []
  · rfl
  · have he := checked_tail_unique
      (Bool.and_eq_true_iff.mp native_prefix_join).2 (Bool.and_eq_true_iff.mp h).2
    exact False.elim ((by decide +kernel : NativeFourToTwo.output ≠ []) he)

/-- A successful future draft retires exactly the two real signed keys. -/
theorem terminal_signed_coverage {test : Scope → String → Key → Bool} {draft : List (Option Stage)}
    (h : checkLastTwo test draft = true) :
    ∃ completed, draft = completed.map some ∧ (retiredAll completed).Nodup ∧
      ∀ k, k ∈ retiredAll completed ↔ k = (17,.seventeen) ∨ k = (1,.one) := by
  obtain ⟨completed,hDraft,hPerm,hUnique⟩ := closed_draft_partition h
  refine ⟨completed,hDraft,hUnique,?_⟩
  intro k
  rw [← hPerm.mem_iff]
  simp [NativeFourToTwo.output]

/-- Final witness exclusion is conditional on actual independent receipts. -/
theorem close_after3144 {draft : List (Option Stage)} {test : Scope → String → Key → Bool}
    {cert : Scope → String → Key → Prop} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (hCert : Certified cert through3144)
    (prefixSound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w)
    (hSuffix : checkLastTwo test draft = true)
    (suffixSound : ∀ q doc k, test q doc k = true → ∀ w, ¬ candidate q k w) :
    ∀ k ∈ initial, ∀ w, ¬ candidate scope k w :=
  close_from_prefix native_prefix_join hCert prefixSound hSuffix suffixSound

end StockLedger.FrontierChecks

#print axioms StockLedger.sealed_stage_sound
#print axioms StockLedger.sealed_stage_tail
#print axioms StockLedger.closed_draft_partition
#print axioms StockLedger.FrontierChecks.native_3144_seam
#print axioms StockLedger.FrontierChecks.native_3144_tail
#print axioms StockLedger.FrontierChecks.native_prefix_join
#print axioms StockLedger.FrontierChecks.native_3144_accounting
#print axioms StockLedger.FrontierChecks.native_wrong_signed_retirement
#print axioms StockLedger.FrontierChecks.native_seal_controls
#print axioms StockLedger.FrontierChecks.native_not_empty
#print axioms StockLedger.FrontierChecks.native_terminal_rejections
#print axioms StockLedger.FrontierChecks.terminal_signed_coverage
#print axioms StockLedger.FrontierChecks.close_after3144
