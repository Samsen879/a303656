import Std

namespace StockLedger

inductive Tag where
  | one
  | seventeen
  deriving DecidableEq

abbrev Key := Nat × Tag

structure Scope where
  phase : Nat
  dividendSHA : String
  lowerHeight : Nat
  upperHeight : Nat
  stride : Nat
  deriving DecidableEq

structure Stage where
  scope : Scope
  receiptSHA : String
  input : List Key
  retired : List Key
  output : List Key

def remaining (live retired : List Key) : List Key :=
  live.filter (fun k => !(decide (k ∈ retired)))

theorem remaining_mem {live retired : List Key} {k : Key} :
    k ∈ remaining live retired ↔ k ∈ live ∧ k ∉ retired := by
  simp [remaining]

theorem other_tag_preserved (live : List Key) (n : Nat) {a b : Tag} (h : a ≠ b) :
    (n,b) ∈ remaining live [(n,a)] ↔ (n,b) ∈ live := by
  have hKey : ((n,b) : Key) ≠ (n,a) := fun he => h (congrArg Prod.snd he).symm
  simp [remaining_mem,hKey]

def checkStage (scope : Scope) (live : List Key) (s : Stage) : Bool :=
  decide (s.scope = scope) && decide (s.input = live) && decide s.retired.Nodup &&
    s.retired.all (fun k => decide (k ∈ live)) &&
    decide (s.output = remaining live s.retired)

structure ValidStage (scope : Scope) (live : List Key) (s : Stage) : Prop where
  sameScope : s.scope = scope
  sameInput : s.input = live
  unique : s.retired.Nodup
  within : ∀ k ∈ s.retired, k ∈ live
  exactOutput : s.output = remaining live s.retired

theorem check_stage_sound {scope : Scope} {live : List Key} {s : Stage}
    (h : checkStage scope live s = true) : ValidStage scope live s := by
  simp only [checkStage,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
  exact ⟨h.1.1.1.1,h.1.1.1.2,h.1.1.2,h.1.2,h.2⟩

def retiredAll (stages : List Stage) : List Key := stages.flatMap Stage.retired

def checkTail (scope : Scope) (live : List Key) : List Stage → List Key → Bool
  | [], final => decide (live = final)
  | s::ss, final => checkStage scope live s && checkTail scope s.output ss final

def checkLedger (scope : Scope) (initial : List Key) (stages : List Stage) (final : List Key) : Bool :=
  decide initial.Nodup && checkTail scope initial stages final

private theorem perm_of_distinct_members {a b : List Key} (ha : a.Nodup) (hb : b.Nodup)
    (h : ∀ k, k ∈ a ↔ k ∈ b) : a.Perm b := by
  apply List.perm_iff_count.mpr
  intro k
  by_cases hk : k ∈ a
  · rw [ha.count,hb.count,if_pos hk,if_pos ((h k).mp hk)]
  · rw [ha.count,hb.count,if_neg hk,if_neg (fun hkb => hk ((h k).mpr hkb))]

theorem stage_partition {scope : Scope} {live : List Key} {s : Stage}
    (hLive : live.Nodup) (h : ValidStage scope live s) :
    live.Perm (s.retired ++ s.output) := by
  rw [h.exactOutput]
  apply perm_of_distinct_members hLive
  · apply List.nodup_append.mpr
    refine ⟨h.unique,hLive.sublist List.filter_sublist,?_⟩
    intro a ha b hb hab
    subst b
    exact (remaining_mem.mp hb).2 ha
  · intro k
    rw [List.mem_append,remaining_mem]
    constructor
    · intro hk
      by_cases hr : k ∈ s.retired
      · exact Or.inl hr
      · exact Or.inr ⟨hk,hr⟩
    · rintro (hr | hk)
      · exact h.within k hr
      · exact hk.1

private theorem tail_partition {scope : Scope} {live final : List Key} {stages : List Stage}
    (hLive : live.Nodup) (h : checkTail scope live stages final = true) :
    live.Perm (retiredAll stages ++ final) := by
  induction stages generalizing live with
  | nil =>
    have he : live = final := of_decide_eq_true h
    subst final
    exact List.Perm.refl _
  | cons s ss ih =>
    obtain ⟨hs,ht⟩ := Bool.and_eq_true_iff.mp h
    have hv := check_stage_sound hs
    have hp := stage_partition hLive hv
    have hNext : s.output.Nodup := by
      rw [hv.exactOutput]
      exact hLive.sublist List.filter_sublist
    have hRest := (ih hNext ht).append_left s.retired
    simpa only [retiredAll,List.flatMap_cons,List.append_assoc] using hp.trans hRest

/-- Every original key occurs exactly once in the union of retirements and survivors. -/
theorem ledger_partition {scope : Scope} {initial final : List Key} {stages : List Stage}
    (h : checkLedger scope initial stages final = true) :
    initial.Perm (retiredAll stages ++ final) :=
  tail_partition (of_decide_eq_true (Bool.and_eq_true_iff.mp h).1) (Bool.and_eq_true_iff.mp h).2

theorem ledger_unique {scope : Scope} {initial final : List Key} {stages : List Stage}
    (h : checkLedger scope initial stages final = true) :
    (retiredAll stages ++ final).Nodup :=
  (ledger_partition h).nodup_iff.mp (of_decide_eq_true (Bool.and_eq_true_iff.mp h).1)

theorem ledger_membership {scope : Scope} {initial final : List Key} {stages : List Stage}
    (h : checkLedger scope initial stages final = true) (k : Key) :
    k ∈ initial ↔ k ∈ retiredAll stages ∨ k ∈ final := by
  rw [(ledger_partition h).mem_iff,List.mem_append]

private theorem tail_same_scope {scope : Scope} {live final : List Key} {stages : List Stage}
    (h : checkTail scope live stages final = true) :
    ∀ s ∈ stages, s.scope = scope := by
  induction stages generalizing live with
  | nil => simp
  | cons s ss ih =>
    obtain ⟨hs,ht⟩ := Bool.and_eq_true_iff.mp h
    intro t hm
    rcases List.mem_cons.mp hm with rfl | hm
    · exact (check_stage_sound hs).sameScope
    · exact ih ht t hm

theorem ledger_same_scope {scope : Scope} {initial final : List Key} {stages : List Stage}
    (h : checkLedger scope initial stages final = true) :
    ∀ s ∈ stages, s.scope = scope :=
  tail_same_scope (Bool.and_eq_true_iff.mp h).2

/-- Independent certification is indexed by scope, receipt identity, and the entire signed key. -/
def Certified (cert : Scope → String → Key → Prop) (stages : List Stage) : Prop :=
  ∀ s ∈ stages, ∀ k ∈ s.retired, cert s.scope s.receiptSHA k

theorem retired_excludes {scope : Scope} {initial final : List Key} {stages : List Stage}
    {cert : Scope → String → Key → Prop} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (h : checkLedger scope initial stages final = true) (hc : Certified cert stages)
    (sound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w)
    {k : Key} (hk : k ∈ retiredAll stages) (w : Witness) : ¬ candidate scope k w := by
  obtain ⟨s,hs,hk⟩ := List.mem_flatMap.mp hk
  have he := sound s.scope s.receiptSHA k (hc s hs k hk) w
  rwa [ledger_same_scope h s hs] at he

theorem witness_survives {scope : Scope} {initial final : List Key} {stages : List Stage}
    {cert : Scope → String → Key → Prop} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (h : checkLedger scope initial stages final = true) (hc : Certified cert stages)
    (sound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w)
    {k : Key} (hk : k ∈ initial) {w : Witness} (hw : candidate scope k w) : k ∈ final := by
  rcases (ledger_membership h k).mp hk with hr | hf
  · exact False.elim ((retired_excludes h hc sound hr w) hw)
  · exact hf

theorem closed_excludes {scope : Scope} {initial : List Key} {stages : List Stage}
    {cert : Scope → String → Key → Prop} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (h : checkLedger scope initial stages [] = true) (hc : Certified cert stages)
    (sound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w) :
    ∀ k ∈ initial, ∀ w, ¬ candidate scope k w := by
  intro k hk w hw
  have he := witness_survives h hc sound hk hw
  exact List.not_mem_nil he

/-- Closing a ledger additionally requires an independent check for each full key. -/
def closeCheck (test : Scope → String → Key → Bool) (scope : Scope) (initial : List Key)
    (stages : List Stage) : Bool :=
  checkLedger scope initial stages [] &&
    stages.all (fun s => s.retired.all (test s.scope s.receiptSHA))

theorem close_check_sound {test : Scope → String → Key → Bool} {scope : Scope}
    {initial : List Key} {stages : List Stage} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (h : closeCheck test scope initial stages = true)
    (sound : ∀ q doc k, test q doc k = true → ∀ w, ¬ candidate q k w) :
    ∀ k ∈ initial, ∀ w, ¬ candidate scope k w := by
  obtain ⟨hl,ht⟩ := Bool.and_eq_true_iff.mp h
  apply closed_excludes (cert := fun q doc k => test q doc k = true) hl _ sound
  intro s hs k hk
  exact List.all_eq_true.mp (List.all_eq_true.mp ht s hs) k hk

end StockLedger
