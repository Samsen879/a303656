import A303656Sparse

namespace ShiftRehydration

open A303656Menu A303656Sparse

def shiftKey (a : Assignment) : Nat := shift a.label

private def sameShift (a b : Assignment) : Bool := decide (shiftKey a=shiftKey b)

private theorem dedup_spec (raw : List Assignment) :
    let table := raw.eraseDupsBy sameShift
    (∀ a ∈ table, a ∈ raw) ∧
      (∀ s : Nat, (∃ a ∈ table, shiftKey a=s) ↔ ∃ a ∈ raw, shiftKey a=s) ∧
      table.Pairwise (fun a b => shiftKey a≠shiftKey b) := by
  let n := raw.length
  have hn : raw.length=n := rfl
  clear_value n
  induction n using Nat.strongRecOn generalizing raw with
  | ind n ih =>
    cases raw with
    | nil => simp
    | cons a as =>
      let rest := as.filter (fun b => sameShift b a=false)
      let kept := rest.eraseDupsBy sameShift
      have hlt : rest.length<n := by
        have hle := List.length_filter_le (fun b => sameShift b a=false) as
        change rest.length≤as.length at hle
        simp only [List.length_cons] at hn
        omega
      obtain ⟨hsub,hkeys,hpair⟩ := ih rest.length hlt rest rfl
      simp only [List.eraseDupsBy_cons]
      change (∀ b ∈ a::kept, b∈a::as) ∧
        (∀ s : Nat, (∃ b ∈ a::kept, shiftKey b=s) ↔ ∃ b ∈ a::as, shiftKey b=s) ∧
        (a::kept).Pairwise (fun x y => shiftKey x≠shiftKey y)
      have rest_mem (b : Assignment) : b∈rest ↔ b∈as ∧ shiftKey b≠shiftKey a := by
        simp [rest,sameShift]
      have sub (b : Assignment) (hb : b∈a::kept) : b∈a::as := by
        rcases List.mem_cons.mp hb with h | h
        · exact List.mem_cons.mpr (Or.inl h)
        · exact List.mem_cons.mpr (Or.inr ((rest_mem b).mp (hsub b h)).1)
      refine ⟨sub,?_,List.pairwise_cons.mpr ⟨?_,hpair⟩⟩
      · intro val
        constructor
        · rintro ⟨b,hb,hs⟩
          exact ⟨b,sub b hb,hs⟩
        · rintro ⟨b,hb,hs⟩
          by_cases he : shiftKey a=val
          · exact ⟨a,List.mem_cons_self,he⟩
          have hba : shiftKey b≠shiftKey a := fun h => he (h.symm.trans hs)
          have htail : b∈as := (List.mem_cons.mp hb).resolve_left (fun h => hba (congrArg shiftKey h))
          obtain ⟨c,hc,hd⟩ := (hkeys val).mpr ⟨b,(rest_mem b).mpr ⟨htail,hba⟩,hs⟩
          exact ⟨c,List.mem_cons.mpr (Or.inr hc),hd⟩
      · intro b hb
        exact ((rest_mem b).mp (hsub b hb)).2.symm

def relabel (cd : Label) (a : Assignment) : Assignment :=
  {a with label := cd}

/-- The original key check stays literal. Only the arithmetic proof crosses
    an equality of the numerical shifts, by equality of signed residuals. -/
theorem relabel_valid {n : Int} {cd : Label} {a : Assignment}
    (he : shiftKey a=shift cd) (hv : Valid n a.label a) :
    Valid n cd (relabel cd a) := by
  have hr : signedResidual n a.label=signedResidual n cd := by
    simp [signedResidual,show shift a.label=shift cd from he]
  rcases hv with ⟨_,hp,hi,ho,hprime,hd⟩
  exact ⟨rfl,hr ▸ hp,hi,ho,hprime,hr ▸ hd⟩

/-- Validate the original assignments before retaining one per shift.
    A malformed first assignment cannot hide a valid later one. -/
def certifiedTable (n : Int) (offered : List Assignment) : List Assignment :=
  (offered.filter (fun a => verify n a.label a)).eraseDupsBy sameShift

theorem table_distinct (n : Int) (offered : List Assignment) :
    (certifiedTable n offered).Pairwise (fun a b => shiftKey a≠shiftKey b) :=
  (dedup_spec (offered.filter (fun a => verify n a.label a))).2.2

theorem table_entry {n : Int} {offered : List Assignment} {a : Assignment}
    (h : a∈certifiedTable n offered) : a∈offered ∧ Valid n a.label a := by
  have hf := (dedup_spec (offered.filter (fun a => verify n a.label a))).1 a h
  simpa only [List.mem_filter,verify_correct] using hf

theorem table_shifts (n : Int) (offered : List Assignment) (s : Nat) :
    (∃ a∈certifiedTable n offered, shiftKey a=s) ↔
      ∃ a∈offered, shiftKey a=s ∧ Valid n a.label a := by
  rw [certifiedTable,(dedup_spec (offered.filter (fun a => verify n a.label a))).2.1 s]
  simp only [List.mem_filter,verify_correct]
  constructor
  · rintro ⟨a,⟨hm,hv⟩,hs⟩
    exact ⟨a,hm,hs,hv⟩
  · rintro ⟨a,hm,hs,hv⟩
    exact ⟨a,⟨hm,hv⟩,hs⟩

def lookup (table : List Assignment) (cd : Label) : Option Assignment :=
  (table.find? (fun a => decide (shiftKey a=shift cd))).map (relabel cd)

theorem lookup_sound {n : Int} {offered : List Assignment} {cd : Label} {b : Assignment}
    (h : lookup (certifiedTable n offered) cd=some b) :
    Valid n cd b ∧ ∃ a∈offered, shiftKey a=shift cd ∧ Valid n a.label a ∧ relabel cd a=b := by
  obtain ⟨a,ha,he⟩ := Option.map_eq_some_iff.mp h
  have hm := table_entry (List.mem_of_find?_eq_some ha)
  have hmatch := List.find?_some ha
  have hs : shiftKey a=shift cd := of_decide_eq_true hmatch
  exact ⟨he ▸ relabel_valid hs hm.2,a,hm.1,hs,hm.2,he⟩

theorem lookup_original_row {n : Nat} {offered : List Assignment} {cd : Label} {a : Assignment}
    (h : lookup (certifiedTable (n:Int) offered) cd=some a) :
    cd∈menu n ∧ rowPass n cd=false :=
  ⟨valid_on_menu (lookup_sound h).1,valid_rejects_row (lookup_sound h).1⟩

theorem lookup_none_of_nonpositive {n : Int} {offered : List Assignment} {cd : Label}
    (h : signedResidual n cd≤0) : lookup (certifiedTable n offered) cd=none := by
  cases ha : lookup (certifiedTable n offered) cd with
  | none => rfl
  | some a =>
    have hp := (lookup_sound ha).1.2.1
    omega

theorem lookup_complete (n : Int) (offered : List Assignment) (cd : Label) :
    (lookup (certifiedTable n offered) cd).isSome ↔
      ∃ a∈offered, shiftKey a=shift cd ∧ Valid n a.label a := by
  simp only [lookup,Option.isSome_map,List.find?_isSome,decide_eq_true_eq,table_shifts]

/-- Produce one report entry per requested label occurrence. An absent
    reason is represented by none, so unsuccessful labels remain visible. -/
def rehydrate (n : Int) (rows : List Label) (offered : List Assignment) :
    List (Label × Option Assignment) :=
  let table := certifiedTable n offered
  rows.map (fun cd => (cd,lookup table cd))

theorem rehydrate_keys (n : Int) (rows : List Label) (offered : List Assignment) :
    (rehydrate n rows offered).map Prod.fst=rows := by
  simp [rehydrate,List.map_map,Function.comp_def]

def hydratedAssignments (n : Int) (rows : List Label) (offered : List Assignment) :
    List Assignment :=
  (rehydrate n rows offered).filterMap Prod.snd

def batch (n : Int) (rows : List Label) (offered : List Assignment) : Bool :=
  (rehydrate n rows offered).all (fun row => row.2.isSome)

theorem batch_correct (n : Int) (rows : List Label) (offered : List Assignment) :
    batch n rows offered=true ↔
      ∀ cd∈rows, ∃ a∈offered, shiftKey a=shift cd ∧ Valid n a.label a := by
  simp only [batch,rehydrate,List.all_map,List.all_eq_true,Function.comp_apply,lookup_complete]

theorem batch_rehydrates {n : Int} {rows : List Label} {offered : List Assignment}
    (h : batch n rows offered=true) :
    verifyRows n rows (hydratedAssignments n rows offered)=true := by
  apply (verifyRows_correct n rows (hydratedAssignments n rows offered)).mpr
  intro cd hcd
  obtain ⟨b,hb⟩ := Option.isSome_iff_exists.mp
    ((lookup_complete n offered cd).mpr ((batch_correct n rows offered).mp h cd hcd))
  have hm : (cd,some b)∈rehydrate n rows offered := by
    apply List.mem_map.mpr
    exact ⟨cd,hcd,by rw [hb]⟩
  exact ⟨b,List.mem_filterMap.mpr ⟨(cd,some b),hm,rfl⟩,(lookup_sound hb).1⟩

/-- A coverage witness uses the literal legal inequality for every label. -/
def Covers (n : Nat) (rows : List Label) : Prop :=
  ∀ cd, shift cd≤n → cd∈rows

theorem with_coverage_rejects {n : Nat} {rows : List Label} {offered : List Assignment}
    (cover : Covers n rows) (h : batch (n:Int) rows offered=true) : ¬ Represents n :=
  no_representation_if_covered n rows (hydratedAssignments (n:Int) rows offered)
    cover (batch_rehydrates h)

/-- Optional exhaustive coverage verification for finite menus small enough
    to enumerate. The sparse batch and proof-witness interface do not use it. -/
def coverageCheck (n : Nat) (rows : List Label) : Bool :=
  (menu n).all (fun cd => rows.contains cd)

theorem coverageCheck_correct (n : Nat) (rows : List Label) :
    coverageCheck n rows=true ↔ Covers n rows := by
  simp [coverageCheck,Covers,mem_menu]

def fullVerdict (n : Nat) (rows : List Label) (offered : List Assignment) : Bool :=
  batch (n:Int) rows offered && coverageCheck n rows

theorem fullVerdict_correct (n : Nat) (rows : List Label) (offered : List Assignment) :
    fullVerdict n rows offered=true ↔
      Covers n rows ∧ ∀ cd∈rows, ∃ a∈offered, shiftKey a=shift cd ∧ Valid (n:Int) a.label a := by
  simp only [fullVerdict,Bool.and_eq_true,coverageCheck_correct,batch_correct,and_comm]

theorem fullVerdict_sound {n : Nat} {rows : List Label} {offered : List Assignment}
    (h : fullVerdict n rows offered=true) : ¬ Represents n := by
  obtain ⟨hc,hr⟩ := (fullVerdict_correct n rows offered).mp h
  exact with_coverage_rejects hc ((batch_correct (n:Int) rows offered).mpr hr)

/-- A legal zero-residual label blocks every full negative verdict. -/
theorem zero_prevents_fullVerdict {n : Nat} {cd : Label} (he : shift cd=n)
    (rows : List Label) (offered : List Assignment) : fullVerdict n rows offered=false := by
  have hrep : Represents n := ⟨0,0,cd.1,cd.2,by simpa [shift,Nat.add_assoc] using he.symm⟩
  cases h : fullVerdict n rows offered with
  | false => rfl
  | true => exact (fullVerdict_sound h hrep).elim

end ShiftRehydration

#print axioms ShiftRehydration.relabel_valid
#print axioms ShiftRehydration.table_distinct
#print axioms ShiftRehydration.table_shifts
#print axioms ShiftRehydration.lookup_sound
#print axioms ShiftRehydration.lookup_original_row
#print axioms ShiftRehydration.lookup_none_of_nonpositive
#print axioms ShiftRehydration.rehydrate_keys
#print axioms ShiftRehydration.batch_correct
#print axioms ShiftRehydration.batch_rehydrates
#print axioms ShiftRehydration.with_coverage_rejects
#print axioms ShiftRehydration.coverageCheck_correct
#print axioms ShiftRehydration.fullVerdict_correct
#print axioms ShiftRehydration.fullVerdict_sound
#print axioms ShiftRehydration.zero_prevents_fullVerdict
