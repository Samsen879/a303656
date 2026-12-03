import LedgerChecks
import LedgerResume
import Native3134

namespace StockLedger.ResumeChecks

open NativeData

def through3134 : List Stage := stages ++ [Native3134.stage]

theorem native_3134_seam :
    Native3134.input = live3129 ∧ Native3134.scope = scope ∧
    checkTail scope live3129 [Native3134.stage] Native3134.output = true := by
  decide +kernel

theorem native_prefix_join : checkLedger scope initial through3134 Native3134.output = true :=
  checked_ledger_append Checks.native_chain_check native_3134_seam.2.2

theorem native_3134_total :
    through3134.length = 17 ∧ (retiredAll through3134).length = 34 ∧
    Native3134.output = [(193,.one),(17,.one),(17,.seventeen),(1,.one)] ∧
    (retiredAll through3134 ++ Native3134.output).Nodup := by
  exact ⟨by decide +kernel,by decide +kernel,by decide +kernel,ledger_unique native_prefix_join⟩

theorem native_no_forged_terminal : checkLedger scope initial through3134 [] = false := by
  cases hb : checkLedger scope initial through3134 []
  · rfl
  · have he := checked_tail_unique
      (Bool.and_eq_true_iff.mp native_prefix_join).2 (Bool.and_eq_true_iff.mp hb).2
    exact False.elim ((by decide +kernel : Native3134.output ≠ []) he)

theorem native_missing_signed_key :
    checkStage scope live3129 {Native3134.stage with retired := [(97,.one)]} = false ∧
    checkStage scope live3129 {Native3134.stage with retired := [(97,.one),(97,.one)]} = false ∧
    checkTail scope live3129 [] Native3134.output = false := by decide +kernel

private def unprovedRetirement : Stage :=
  ⟨scope,"",Native3134.output,Native3134.output,[]⟩

theorem native_open_controls :
    closeDraft (fun _ _ _ => true) scope Native3134.output [] = false ∧
    closeDraft (fun _ _ _ => true) scope live3129 [some Native3134.stage,none] = false ∧
    checkTail scope Native3134.output [unprovedRetirement] [] = true ∧
    closeDraft (fun _ _ _ => false) scope Native3134.output [some unprovedRetirement] = false :=
  by decide +kernel

/-- The later receipt list is a parameter. The four real signed keys anchor its input. -/
theorem close_after3134 {draft : List (Option Stage)} {test : Scope → String → Key → Bool}
    {cert : Scope → String → Key → Prop} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (hCert : Certified cert through3134)
    (prefixSound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w)
    (hSuffix : closeDraft test scope Native3134.output draft = true)
    (suffixSound : ∀ q doc k, test q doc k = true → ∀ w, ¬ candidate q k w) :
    ∀ k ∈ initial, ∀ w, ¬ candidate scope k w :=
  close_from_prefix native_prefix_join hCert prefixSound hSuffix suffixSound

end StockLedger.ResumeChecks

#print axioms StockLedger.checked_tail_append
#print axioms StockLedger.checked_ledger_append
#print axioms StockLedger.checked_tail_unique
#print axioms StockLedger.resolve_exact
#print axioms StockLedger.closed_draft_complete
#print axioms StockLedger.close_draft_rejects_blank
#print axioms StockLedger.close_from_prefix
#print axioms StockLedger.ResumeChecks.native_3134_seam
#print axioms StockLedger.ResumeChecks.native_prefix_join
#print axioms StockLedger.ResumeChecks.native_3134_total
#print axioms StockLedger.ResumeChecks.native_no_forged_terminal
#print axioms StockLedger.ResumeChecks.native_missing_signed_key
#print axioms StockLedger.ResumeChecks.native_open_controls
#print axioms StockLedger.ResumeChecks.close_after3134
