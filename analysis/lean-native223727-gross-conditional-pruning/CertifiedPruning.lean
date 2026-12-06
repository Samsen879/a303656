import RefinementState

open ConditioningSelection

namespace CertifiedPruning

def keep (eligible : α → Bool) (band : α → Interval) (rows : List α) (row : α) : Bool :=
  eligible row && rows.all (fun rival => !eligible rival || decide ((band rival).lo ≤ (band row).hi))

def prune (eligible : α → Bool) (band : α → Interval) (rows : List α) : List α :=
  rows.filter (keep eligible band rows)

theorem mem_prune {eligible : α → Bool} {band : α → Interval} {rows : List α} {row : α} :
    row ∈ prune eligible band rows ↔ row ∈ rows ∧ eligible row ∧
      ∀ rival ∈ rows, eligible rival → (band rival).lo ≤ (band row).hi := by
  simp only [prune, List.mem_filter, keep, Bool.and_eq_true, List.all_eq_true, Bool.or_eq_true,
    Bool.not_eq_true', decide_eq_true_eq]
  constructor
  · rintro ⟨mem, h, all⟩
    refine ⟨mem,h,fun r hr he => ?_⟩
    rcases all r hr with no | yes
    · rw [he] at no
      contradiction
    · exact yes
  · rintro ⟨mem,h,all⟩
    refine ⟨mem,h,fun r hr => ?_⟩
    cases he : eligible r
    · exact Or.inl rfl
    · exact Or.inr (all r hr he)

theorem strictWitness {eligible : α → Bool} {band : α → Interval} {rows : List α}
    {row : α} (mem : row ∈ rows) (he : eligible row)
    (dropped : row ∉ prune eligible band rows) :
    ∃ rival ∈ rows, eligible rival ∧ (band row).hi < (band rival).lo := by
  classical
  by_cases witness : ∃ rival ∈ rows, eligible rival ∧ (band row).hi < (band rival).lo
  · exact witness
  · exact False.elim (dropped (mem_prune.mpr ⟨mem,he,fun rival hr er =>
      Rat.not_lt.mp (fun hs => witness ⟨rival,hr,er,hs⟩)⟩))

/-- The general rule specializes definitionally to the finite refinement step. -/
theorem refinementSpecializes (rows : List FiniteRefinement.Job) :
    prune FiniteRefinement.Job.eligible FiniteRefinement.Job.interval rows =
      FiniteRefinement.prune rows := rfl

theorem preservesPossibleMax {eligible : α → Bool} {band : α → Interval} {rows : List α}
    (values : α → Rat) (enclosed : ∀ a ∈ rows, eligible a → (band a).Contains (values a))
    {row : α} (mem : row ∈ rows) (he : eligible row)
    (maximal : ∀ a ∈ rows, eligible a → values a ≤ values row) :
    row ∈ prune eligible band rows := by
  exact mem_prune.mpr ⟨mem,he,fun r hr er =>
    Rat.le_trans (enclosed r hr er).1 (Rat.le_trans (maximal r hr er) (enclosed row mem he).2)⟩

theorem tieCannotSeparate {left right : Interval} {x : Rat}
    (hl : left.Contains x) (hr : right.Contains x) :
    ¬ left.hi < right.lo ∧ ¬ right.hi < left.lo :=
  ⟨Rat.not_lt.mpr (Rat.le_trans hr.1 hl.2),Rat.not_lt.mpr (Rat.le_trans hl.1 hr.2)⟩

end CertifiedPruning
