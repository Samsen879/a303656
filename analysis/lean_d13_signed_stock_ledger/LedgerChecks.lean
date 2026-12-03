import NativeLedgerData

namespace StockLedger.Checks

open NativeData

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

theorem native_chain_check : checkLedger scope initial stages live3129 = true := by decide +kernel

theorem native_disjoint_accounting :
    (retiredAll stages ++ live3129).Nodup ∧
    initial.length = (retiredAll stages).length + live3129.length := by
  exact ⟨ledger_unique native_chain_check,
    (ledger_partition native_chain_check).length_eq.trans List.length_append⟩

theorem native_sizes :
    initial.length = 38 ∧ stages.length = 16 ∧ (retiredAll stages).length = 32 ∧
    live3124.length = 8 ∧ live3129 = [(97,.one),(97,.seventeen),(193,.one),
      (17,.one),(17,.seventeen),(1,.one)] := by decide +kernel

theorem native_sign_control :
    checkStage scope live3117 stage3124 = true ∧
    ((289,.one) : Key) ∈ live3124 ∧ ((769,.one) : Key) ∈ live3124 ∧
    ((289,.seventeen) : Key) ∉ live3124 ∧ ((769,.seventeen) : Key) ∉ live3124 ∧
    checkStage scope live3124 stage3129 = true ∧
    checkStage scope live3124
      {stage3129 with retired := [(289,.seventeen),(769,.seventeen)]} = false :=
  by decide +kernel

theorem native_bad_controls :
    checkLedger scope initial stages [] = false ∧
    closeCheck (fun _ _ _ => true) scope initial stages = false ∧
    checkLedger scope live3117 [stage3124,{stage3124 with input := live3124}] live3124 = false ∧
    checkStage scope live3124
      {stage3129 with scope := {scope with lowerHeight := scope.lowerHeight+1}} = false ∧
    checkStage scope live3124 {stage3129 with input := live3124.reverse} = false ∧
    checkStage scope live3124 {stage3129 with retired := [(289,.one),(289,.one),(769,.one)]} = false :=
  by decide +kernel

private def demoScope : Scope := ⟨9,"demo original N",0,100,1⟩
private def oneKey : Key := (10,.one)
private def seventeenKey : Key := (10,.seventeen)
private def demoInitial : List Key := [oneKey,seventeenKey]

private def demoStages : List Stage :=
  [⟨demoScope,"proof-one",demoInitial,[oneKey],[seventeenKey]⟩,
   ⟨demoScope,"proof-seventeen",[seventeenKey],[seventeenKey],[]⟩]

private def independentCheck (q : Scope) (doc : String) (k : Key) : Bool :=
  decide (q = demoScope ∧
    ((doc = "proof-one" ∧ k = oneKey) ∨ (doc = "proof-seventeen" ∧ k = seventeenKey)))

private def candidate (q : Scope) (k : Key) (w : Nat) : Prop :=
  q = demoScope ∧ w % 3 = 0 ∧
    (if k = oneKey then w % 3 = 1 else if k = seventeenKey then w % 3 = 2 else True)

private theorem independent_sound (q : Scope) (doc : String) (k : Key)
    (h : independentCheck q doc k = true) (w : Nat) : ¬ candidate q k w := by
  have he : q = demoScope ∧
      ((doc = "proof-one" ∧ k = oneKey) ∨ (doc = "proof-seventeen" ∧ k = seventeenKey)) :=
    of_decide_eq_true h
  intro hw
  have h₀ := hw.2.1
  rcases he.2 with ⟨_,rfl⟩ | ⟨_,rfl⟩
  · have h₁ : w % 3 = 1 := by simpa only [if_pos rfl] using hw.2.2
    omega
  · have hd : seventeenKey ≠ oneKey := by decide +kernel
    have h₂ : w % 3 = 2 := by simpa only [if_neg hd,if_pos rfl] using hw.2.2
    omega

theorem complete_synthetic :
    ∀ k ∈ demoInitial, ∀ w, ¬ candidate demoScope k w :=
  close_check_sound (by decide +kernel : closeCheck independentCheck demoScope demoInitial demoStages = true)
    independent_sound

private def wrongCertificateStages : List Stage :=
  [⟨demoScope,"proof-seventeen",demoInitial,[oneKey],[seventeenKey]⟩,
   ⟨demoScope,"proof-seventeen",[seventeenKey],[seventeenKey],[]⟩]

theorem wrong_tag_receipt_control :
    checkLedger demoScope demoInitial wrongCertificateStages [] = true ∧
    closeCheck independentCheck demoScope demoInitial wrongCertificateStages = false :=
  by decide +kernel

theorem outside_initial_has_witness :
    ((99,.one) : Key) ∉ demoInitial ∧ candidate demoScope (99,.one) 0 := by
  simp [demoInitial,candidate,oneKey,seventeenKey]

end StockLedger.Checks

#print axioms StockLedger.remaining_mem
#print axioms StockLedger.other_tag_preserved
#print axioms StockLedger.check_stage_sound
#print axioms StockLedger.stage_partition
#print axioms StockLedger.ledger_partition
#print axioms StockLedger.ledger_unique
#print axioms StockLedger.ledger_membership
#print axioms StockLedger.ledger_same_scope
#print axioms StockLedger.retired_excludes
#print axioms StockLedger.witness_survives
#print axioms StockLedger.closed_excludes
#print axioms StockLedger.close_check_sound
#print axioms StockLedger.Checks.native_chain_check
#print axioms StockLedger.Checks.native_disjoint_accounting
#print axioms StockLedger.Checks.native_sizes
#print axioms StockLedger.Checks.native_sign_control
#print axioms StockLedger.Checks.native_bad_controls
#print axioms StockLedger.Checks.complete_synthetic
#print axioms StockLedger.Checks.wrong_tag_receipt_control
#print axioms StockLedger.Checks.outside_initial_has_witness
