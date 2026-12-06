import NativeEarly
import FrontierChecks

namespace StockLedger.Original74Checks

set_option maxRecDepth 4096
set_option maxHeartbeats 4000000

theorem exact_original_scope :
    NativeEarly.receiver = 1694572635 ∧ NativeEarly.scope = NativeData.scope ∧
    NativeEarly.cofactors.length = 37 ∧ NativeEarly.original74.length = 74 ∧
    NativeEarly.original74 =
      NativeEarly.cofactors.flatMap (fun s => [(s,.one),(s,.seventeen)]) := by
  decide +kernel

theorem early_checked :
    checkLedger NativeData.scope NativeEarly.original74 NativeEarly.stages NativeEarly.live3056 = true := by
  decide +kernel

theorem native_sizes :
    NativeEarly.live3021.length = 54 ∧ NativeEarly.live3027.length = 53 ∧
    NativeEarly.live3031.length = 52 ∧ NativeEarly.live3033.length = 50 ∧
    NativeEarly.live3056.length = 38 ∧ (retiredAll NativeEarly.stages).length = 36 := by
  decide +kernel

def sameSignedKeys (a b : List Key) : Bool :=
  decide a.Nodup && decide b.Nodup &&
    a.all (fun k => decide (k ∈ b)) && b.all (fun k => decide (k ∈ a))

theorem same_signed_keys_sound {a b : List Key} (h : sameSignedKeys a b = true) : a.Perm b := by
  simp only [sameSignedKeys,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
  obtain ⟨⟨⟨hna,hnb⟩,hab⟩,hba⟩ := h
  apply List.perm_iff_count.mpr
  intro k
  by_cases hk : k ∈ a
  · rw [hna.count,hnb.count,if_pos hk,if_pos (hab k hk)]
  · rw [hna.count,hnb.count,if_neg hk,if_neg (fun hb => hk (hba k hb))]

/-- The archival order and the later shortlist priority are distinct orders on the same keys. -/
theorem priority_seam : NativeEarly.live3056.Perm NativeData.initial :=
  same_signed_keys_sound (by decide +kernel)

theorem early_partition :
    NativeEarly.original74.Perm (retiredAll NativeEarly.stages ++ NativeData.initial) :=
  (ledger_partition early_checked).trans (priority_seam.append_left (retiredAll NativeEarly.stages))

def allStages : List Stage := NativeEarly.stages ++ FrontierChecks.through3144

/-- Both histories are accounted for without pretending their seam had the same order. -/
theorem original_partition :
    NativeEarly.original74.Perm (retiredAll allStages ++ NativeFourToTwo.output) := by
  have h := (ledger_partition FrontierChecks.native_prefix_join).append_left (retiredAll NativeEarly.stages)
  simpa only [allStages,retiredAll,List.flatMap_append,List.append_assoc] using early_partition.trans h

theorem original_accounting :
    (retiredAll allStages ++ NativeFourToTwo.output).Nodup ∧
    (retiredAll allStages).length = 72 ∧ NativeFourToTwo.output = [(17,.seventeen),(1,.one)] := by
  exact ⟨original_partition.nodup_iff.mp (by decide +kernel),by decide +kernel,by decide +kernel⟩

theorem native_sign_and_count_only :
    ((1,.one) : Key) ∈ NativeEarly.live3021 ∧ ((1,.seventeen) : Key) ∉ NativeEarly.live3021 ∧
    ((55777,.one) : Key) ∈ NativeEarly.live3021 ∧ ((55777,.seventeen) : Key) ∈ NativeEarly.projectionEmpty ∧
    ((951473,.one) : Key) ∈ NativeEarly.live3035 ∧ ((951473,.seventeen) : Key) ∈ NativeEarly.live3035 ∧
    ((951473,.one) : Key) ∉ NativeEarly.live3038 ∧ ((951473,.seventeen) : Key) ∉ NativeEarly.live3038 :=
  by decide +kernel

private def wrong3016 : Stage :=
  { NativeEarly.stage3016 with
    retired := [(1,.one)]
    output := remaining NativeEarly.original74 [(1,.one)] }

theorem native_adverse_controls :
    checkStage NativeData.scope NativeEarly.original74 wrong3016 = true ∧
    checkSealedStage NativeEarly.stage3016 wrong3016 = false ∧
    checkSealedStage NativeEarly.stage3027
      { NativeEarly.stage3027 with
        receiptSHA := "b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21" } = false ∧
    checkTail NativeData.scope NativeEarly.live3056 [] NativeData.initial = false :=
  by decide +kernel

/-- Any candidate in the fixed 74 reaches the two keys if both archives provide sound evidence. -/
theorem original_witness_reaches_two
    {cert : Scope → String → Key → Prop} {W : Type} {candidate : Scope → Key → W → Prop}
    (hEarly : Certified cert NativeEarly.stages)
    (hLater : Certified cert FrontierChecks.through3144)
    (sound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w)
    {k : Key} (hk : k ∈ NativeEarly.original74) {w : W} (hw : candidate NativeData.scope k w) :
    k ∈ NativeFourToTwo.output := by
  have hOrig := witness_survives early_checked hEarly sound hk hw
  exact witness_survives FrontierChecks.native_prefix_join hLater sound (priority_seam.mem_iff.mp hOrig) hw

/-- The actual source must independently supply this coverage map for the chosen fixed-U sector. -/
def SourceCoverage {W : Type} (eligible : W → Prop) (candidate : Scope → Key → W → Prop) : Prop :=
  ∀ w, eligible w → ∃ k ∈ NativeEarly.original74, candidate NativeData.scope k w

theorem eligible_witness_reaches_two
    {cert : Scope → String → Key → Prop} {W : Type}
    {eligible : W → Prop} {candidate : Scope → Key → W → Prop}
    (coverage : SourceCoverage eligible candidate)
    (hEarly : Certified cert NativeEarly.stages)
    (hLater : Certified cert FrontierChecks.through3144)
    (sound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w) {w : W} (hw : eligible w) :
    ∃ k ∈ NativeFourToTwo.output, candidate NativeData.scope k w := by
  obtain ⟨k,hk,hc⟩ := coverage w hw
  exact ⟨k,original_witness_reaches_two hEarly hLater sound hk hc,hc⟩

end StockLedger.Original74Checks

#print axioms StockLedger.Original74Checks.exact_original_scope
#print axioms StockLedger.Original74Checks.early_checked
#print axioms StockLedger.Original74Checks.native_sizes
#print axioms StockLedger.Original74Checks.same_signed_keys_sound
#print axioms StockLedger.Original74Checks.priority_seam
#print axioms StockLedger.Original74Checks.early_partition
#print axioms StockLedger.Original74Checks.original_partition
#print axioms StockLedger.Original74Checks.original_accounting
#print axioms StockLedger.Original74Checks.native_sign_and_count_only
#print axioms StockLedger.Original74Checks.native_adverse_controls
#print axioms StockLedger.Original74Checks.original_witness_reaches_two
#print axioms StockLedger.Original74Checks.eligible_witness_reaches_two
