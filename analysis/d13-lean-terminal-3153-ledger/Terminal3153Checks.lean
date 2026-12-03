import Original74Checks
import NativeTerminal3153

namespace StockLedger.Terminal3153

open NativeTerminal3153

theorem native_terminal_key_digests :
    parentSHA = "72f3c5ba25bc20e647b631e748e1f34f3cde97571e1f99e4fecb3facb522acfc" ∧
    (first.receiptSHA,first.retired) =
      ("6046b60fb66b3cbc93af6e6adf0c631c5f817261ec7bd50ff00b2c774448d7c6",[(17,.seventeen)]) ∧
    (last.receiptSHA,last.retired) =
      ("5964a90486db72219609b7e45a492df9f06b043388700b7df736f3495baf75a9",[(1,.one)]) :=
  by decide +kernel

theorem native_seam : scope = NativeData.scope ∧ input = NativeFourToTwo.output := by decide +kernel

theorem native_terminal_tail :
    checkTail NativeData.scope NativeFourToTwo.output stages [] = true := by decide +kernel

theorem native_terminal_ledger :
    checkLedger NativeData.scope NativeFourToTwo.output stages [] = true := by decide +kernel

theorem native_38_ledger_zero :
    checkLedger NativeData.scope NativeData.initial (FrontierChecks.through3144 ++ stages) [] = true :=
  checked_ledger_append FrontierChecks.native_prefix_join native_terminal_tail

theorem original_partition :
    NativeEarly.original74.Perm (retiredAll (Original74Checks.allStages ++ stages)) := by
  have hp := ledger_partition native_terminal_ledger
  have ht := (by simpa only [List.append_nil] using hp :
    NativeFourToTwo.output.Perm (retiredAll stages)).append_left (retiredAll Original74Checks.allStages)
  simpa only [retiredAll,List.flatMap_append] using Original74Checks.original_partition.trans ht

theorem native_terminal_controls :
    checkTail NativeData.scope input [first] [] = false ∧
    checkTail NativeData.scope input [last,first] [] = false ∧
    checkSealedStage first { first with retired := [(17,.one)] } = false ∧
    checkSealedStage first { first with receiptSHA := last.receiptSHA } = false ∧
    checkSealedStage last { last with receiptSHA := parentSHA } = false :=
  by decide +kernel

/-- Archive identity and finite accounting do not provide the source or witness-exclusion premises. -/
theorem conditional_exclusion
    {cert : Scope → String → Key → Prop} {W : Type}
    {eligible : W → Prop} {candidate : Scope → Key → W → Prop}
    (coverage : Original74Checks.SourceCoverage eligible candidate)
    (hEarly : Certified cert NativeEarly.stages)
    (hLater : Certified cert FrontierChecks.through3144)
    (hLast : Certified cert stages)
    (sound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w) :
    ∀ w, ¬ eligible w := by
  intro w he
  obtain ⟨k,hk,hc⟩ := Original74Checks.eligible_witness_reaches_two coverage hEarly hLater sound he
  exact closed_excludes native_terminal_ledger hLast sound k hk w hc

end StockLedger.Terminal3153


#print axioms StockLedger.Terminal3153.native_terminal_key_digests
#print axioms StockLedger.Terminal3153.native_seam
#print axioms StockLedger.Terminal3153.native_terminal_tail
#print axioms StockLedger.Terminal3153.native_terminal_ledger
#print axioms StockLedger.Terminal3153.native_38_ledger_zero
#print axioms StockLedger.Terminal3153.original_partition
#print axioms StockLedger.Terminal3153.native_terminal_controls
#print axioms StockLedger.Terminal3153.conditional_exclusion
