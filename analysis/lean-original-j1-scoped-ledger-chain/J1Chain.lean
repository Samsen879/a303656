import CertificateLedger
import J1Published

namespace J1Chain

open CertificateLedger J1Published

/-- Open classes and native arms are metadata for the whole-key ledger. -/
def keepsKey {K : Type} (c : ClassNote K) : Bool :=
  !c.classesLeft.isEmpty || decide (0 < c.otherArms)

def wholeRetirements {K : Type} (notes : List (ClassNote K)) : List K :=
  (notes.filter (fun n => !(keepsKey n))).map ClassNote.key

def applyClass {K : Type} [DecidableEq K] (p : Partition K)
    (notes : List (ClassNote K)) : Partition K :=
  let closed := wholeRetirements notes
  promote p closed (p.residual.filter (fun x => !closed.contains x))

/-- When every touched key keeps a component, the class update preserves
the entire whole-key ledger, including all three counts. -/
theorem class_only_identity {K : Type} [DecidableEq K] (p : Partition K)
    {notes : List (ClassNote K)} (h : notes.all keepsKey = true) :
    applyClass p notes = p := by
  have hn : notes.filter (fun n => !(keepsKey n)) = [] := by
    apply List.filter_eq_nil_iff.2
    intro n hm
    have hkeep := List.all_eq_true.1 h n hm
    simp [hkeep]
  have hb : wholeRetirements notes = [] := by simp [wholeRetirements,hn]
  cases p
  simp [applyClass,hb,promote]

def start : Partition Key := ⟨inherited,[],before3296⟩

def retire (p : Partition Key) (k : Key) : Partition Key :=
  promote p [k] (p.residual.filter (fun x => decide (x ≠ k)))

def stage3296 : Partition Key := retire start whole3296
def stage3300 : Partition Key := retire stage3296 whole3300
def stage3314 : Partition Key := applyClass stage3300 classNotes
def stage3318 : Partition Key := retire stage3314 whole3318
def stage3323 : Partition Key := retire stage3318 whole3323

set_option maxRecDepth 4096 in
theorem source_accepted : check native start = true := by decide

theorem atlas_anchor : stage3300.residual = atlasOpen := by decide

theorem class_support :
    classNotes.length = 24 ∧ (classNotes.map ClassNote.key).Nodup ∧
    classNotes.all (fun x => atlasOpen.contains x.key) = true ∧
    classNotes.all keepsKey = true := by decide

theorem class_whole_unchanged : stage3314 = stage3300 :=
  class_only_identity stage3300 class_support.2.2.2

theorem class_target_control :
    ((classNotes.filter (fun x => x.key == classTarget)).map
      (fun x => (x.cleared,x.classesLeft.length,x.otherArms))) = [([62017],11,0)] ∧
    classTarget ∈ stage3314.residual := by decide

set_option maxRecDepth 4096 in
theorem exact_promotions :
    check start.residual ⟨[],[whole3296],stage3296.residual⟩ = true ∧
    check stage3296.residual ⟨[],[whole3300],stage3300.residual⟩ = true ∧
    check stage3314.residual ⟨[],[whole3318],stage3318.residual⟩ = true ∧
    check stage3318.residual ⟨[],[whole3323],stage3323.residual⟩ = true := by decide

theorem final_accepted : check native stage3323 = true := by
  have h3296 := (promote_iff source_accepted [whole3296] stage3296.residual).2 exact_promotions.1
  have h3300 := (promote_iff h3296 [whole3300] stage3300.residual).2 exact_promotions.2.1
  have h3314 : check native stage3314 = true := by rw [class_whole_unchanged]; exact h3300
  have h3318 := (promote_iff h3314 [whole3318] stage3318.residual).2 exact_promotions.2.2.1
  exact (promote_iff h3318 [whole3323] stage3323.residual).2 exact_promotions.2.2.2

theorem exact_timeline :
    native.length = 74 ∧ start.inherited.length = 25 ∧ emptyBase.length = 5 ∧
    [start.residual.length,stage3296.residual.length,stage3300.residual.length,
      stage3314.residual.length,stage3318.residual.length,stage3323.residual.length] =
      [49,48,47,47,46,45] ∧
    stage3323.residual = after3323 ∧
    stage3323.proved = [whole3296,whole3300,whole3318,whole3323] := by decide

/-- Both mutations keep the declared residual and the declared count.
The first switches to the sign already retired by #3300. The second
keeps the signed row but changes the phase. -/
theorem scope_mutations :
    check stage3314.residual
       ⟨[],[{whole3318 with tag := 1}],stage3318.residual⟩ = false ∧
    check stage3314.residual
       ⟨[],[{whole3318 with j := 2}],stage3318.residual⟩ = false := by decide

/-- The four native exclusion proofs and the inherited exclusions are
the mathematical premises. The ledger supplies the exact key linkage. -/
theorem every_witness_is_remaining {Witness : Key → Prop}
    (hOld : Excludes Witness inherited)
    (h3296 : ¬ Witness whole3296) (h3300 : ¬ Witness whole3300)
    (h3318 : ¬ Witness whole3318) (h3323 : ¬ Witness whole3323)
    {k : Key} (hk : k ∈ native) (hw : Witness k) : k ∈ after3323 := by
  rw [← exact_timeline.2.2.2.2.1]
  apply witness_residual final_accepted hOld _ hk hw
  intro x hx
  rw [exact_timeline.2.2.2.2.2] at hx
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hx
  rcases hx with rfl | rfl | rfl | rfl
  · exact h3296
  · exact h3300
  · exact h3318
  · exact h3323

end J1Chain

#print axioms J1Chain.class_only_identity
#print axioms J1Chain.source_accepted
#print axioms J1Chain.atlas_anchor
#print axioms J1Chain.class_support
#print axioms J1Chain.class_whole_unchanged
#print axioms J1Chain.class_target_control
#print axioms J1Chain.exact_promotions
#print axioms J1Chain.final_accepted
#print axioms J1Chain.exact_timeline
#print axioms J1Chain.scope_mutations
#print axioms J1Chain.every_witness_is_remaining
