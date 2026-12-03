import StockLedger

namespace StockLedger

theorem checked_tail_append {scope : Scope} {initial middle final : List Key}
    {prior suffix : List Stage}
    (hp : checkTail scope initial prior middle = true)
    (hs : checkTail scope middle suffix final = true) :
    checkTail scope initial (prior ++ suffix) final = true := by
  induction prior generalizing initial with
  | nil =>
    have he : initial = middle := of_decide_eq_true hp
    subst initial
    exact hs
  | cons s rest ih =>
    obtain ⟨hStage,hRest⟩ := Bool.and_eq_true_iff.mp hp
    exact Bool.and_eq_true_iff.mpr ⟨hStage,ih hRest⟩

theorem checked_ledger_append {scope : Scope} {initial middle final : List Key}
    {prior suffix : List Stage}
    (hp : checkLedger scope initial prior middle = true)
    (hs : checkTail scope middle suffix final = true) :
    checkLedger scope initial (prior ++ suffix) final = true := by
  obtain ⟨hUnique,hTail⟩ := Bool.and_eq_true_iff.mp hp
  exact Bool.and_eq_true_iff.mpr ⟨hUnique,checked_tail_append hTail hs⟩

theorem checked_tail_unique {scope : Scope} {initial first last : List Key}
    {prior : List Stage}
    (ha : checkTail scope initial prior first = true)
    (hb : checkTail scope initial prior last = true) : first = last := by
  induction prior generalizing initial with
  | nil =>
    have he : initial = first := of_decide_eq_true ha
    exact he.symm.trans (of_decide_eq_true hb)
  | cons s rest ih =>
    exact ih (Bool.and_eq_true_iff.mp ha).2 (Bool.and_eq_true_iff.mp hb).2

/-- Resolve all proposed stages in order. A blank fails the whole continuation. -/
def resolveStages : List (Option Stage) → Option (List Stage)
  | [] => some []
  | none::_ => none
  | some s::rest => (resolveStages rest).map (s::·)

theorem resolve_exact {draft : List (Option Stage)} {stages : List Stage}
    (h : resolveStages draft = some stages) : draft = stages.map some := by
  induction draft generalizing stages with
  | nil =>
    have he : [] = stages := Option.some.inj h
    simp [← he]
  | cons item rest ih =>
    cases item with
    | none => contradiction
    | some s =>
      cases ht : resolveStages rest with
      | none => simp [resolveStages,ht] at h
      | some more =>
        have he : s::more = stages := by simpa [resolveStages,ht] using h
        subst stages
        simp only [List.map_cons,ih ht]

def closeDraft (test : Scope → String → Key → Bool) (scope : Scope) (live : List Key)
    (draft : List (Option Stage)) : Bool :=
  match resolveStages draft with
  | none => false
  | some stages => closeCheck test scope live stages

theorem closed_draft_complete {test : Scope → String → Key → Bool} {scope : Scope}
    {live : List Key} {draft : List (Option Stage)} (h : closeDraft test scope live draft = true) :
    ∃ stages, draft = stages.map some ∧ closeCheck test scope live stages = true := by
  cases hResolved : resolveStages draft with
  | none => simp [closeDraft,hResolved] at h
  | some stages =>
    exact ⟨stages,resolve_exact hResolved,by simpa [closeDraft,hResolved] using h⟩

theorem close_draft_rejects_blank (test : Scope → String → Key → Bool) (scope : Scope)
    (live : List Key) (draft : List (Option Stage)) (hBlank : none ∈ draft) :
    closeDraft test scope live draft = false := by
  cases h : closeDraft test scope live draft
  · rfl
  · obtain ⟨stages,he,_⟩ := closed_draft_complete h
    rw [he] at hBlank
    obtain ⟨s,_,hs⟩ := List.mem_map.mp hBlank
    cases hs

/-- Extend a certified prior only after an exact, independently certified empty suffix. -/
theorem close_from_prefix {scope : Scope} {initial live : List Key} {prior : List Stage}
    {draft : List (Option Stage)} {test : Scope → String → Key → Bool}
    {cert : Scope → String → Key → Prop} {Witness : Type}
    {candidate : Scope → Key → Witness → Prop}
    (hPrefix : checkLedger scope initial prior live = true)
    (hCert : Certified cert prior)
    (prefixSound : ∀ q doc k, cert q doc k → ∀ w, ¬ candidate q k w)
    (hSuffix : closeDraft test scope live draft = true)
    (suffixSound : ∀ q doc k, test q doc k = true → ∀ w, ¬ candidate q k w) :
    ∀ k ∈ initial, ∀ w, ¬ candidate scope k w := by
  obtain ⟨_,_,hClosed⟩ := closed_draft_complete hSuffix
  intro k hk w hw
  have hl := witness_survives hPrefix hCert prefixSound hk hw
  exact close_check_sound hClosed suffixSound k hl w hw

end StockLedger
