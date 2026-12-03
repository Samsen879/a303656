import Std

namespace CertificateLedger

structure Partition (Key : Type) where
  inherited : List Key
  proved : List Key
  residual : List Key

def Partition.all {Key : Type} (p : Partition Key) : List Key :=
  p.inherited ++ (p.proved ++ p.residual)

/-- Exact keys include whatever scope, tag and namespace the caller supplies. -/
def check {Key : Type} [DecidableEq Key] (native : List Key) (p : Partition Key) : Bool :=
  decide (native.Nodup ∧ native.Perm p.all)

variable {Key : Type} [DecidableEq Key]

theorem check_iff {native : List Key} {p : Partition Key} :
    check native p = true ↔ native.Nodup ∧ native.Perm p.all := by
  simp [check]

theorem checked_nodup {native : List Key} {p : Partition Key}
    (h : check native p = true) : p.all.Nodup :=
  (check_iff.1 h).2.nodup (check_iff.1 h).1

theorem exact_membership {native : List Key} {p : Partition Key}
    (h : check native p = true) (k : Key) :
    k ∈ native ↔ k ∈ p.inherited ∨ k ∈ p.proved ∨ k ∈ p.residual := by
  simpa only [Partition.all,List.mem_append] using ((check_iff.1 h).2.mem_iff (a := k))

def Disjoint (xs ys : List Key) : Prop :=
  ∀ k ∈ xs, k ∉ ys

theorem separation {native : List Key} {p : Partition Key}
    (h : check native p = true) :
    Disjoint p.inherited p.proved ∧ Disjoint p.inherited p.residual ∧
      Disjoint p.proved p.residual := by
  have hn : (p.inherited ++ (p.proved ++ p.residual)).Pairwise (· ≠ ·) := checked_nodup h
  obtain ⟨_,hpr,hcross⟩ := List.pairwise_append.1 hn
  obtain ⟨_,_,hp⟩ := List.pairwise_append.1 hpr
  constructor
  · intro k hi hP
    exact hcross k hi k (List.mem_append.2 (Or.inl hP)) rfl
  · constructor
    · intro k hi hr
      exact hcross k hi k (List.mem_append.2 (Or.inr hr)) rfl
    · intro k hP hr
      exact hp k hP k hr rfl

theorem exact_accounting {native : List Key} {p : Partition Key} (h : check native p = true) :
    native.length = p.inherited.length+p.proved.length+p.residual.length ∧
    native.length-p.inherited.length-p.proved.length = p.residual.length := by
  have hh := (check_iff.1 h).2.length_eq
  simp only [Partition.all,List.length_append] at hh
  omega

def weight (w : Key → Nat) (xs : List Key) : Nat := (xs.map w).sum

theorem weighted_accounting {native : List Key} {p : Partition Key}
    (h : check native p = true) (w : Key → Nat) :
    weight w native = weight w p.inherited+weight w p.proved+weight w p.residual := by
  have hh := ((check_iff.1 h).2.map w).sum_nat
  simpa only [weight,Partition.all,List.map_append,List.sum_append_nat,Nat.add_assoc] using hh

theorem duplicate_reject {native : List Key} {p : Partition Key}
    (hn : ¬p.all.Nodup) : check native p = false :=
  Bool.eq_false_iff.2 (fun h => hn (checked_nodup h))

theorem foreign_reject {native : List Key} {p : Partition Key}
    {k : Key} (hk : k ∈ p.all) (hf : k ∉ native) : check native p = false :=
  Bool.eq_false_iff.2 (fun h => hf ((check_iff.1 h).2.symm.subset hk))

theorem omission_reject {native : List Key} {p : Partition Key}
    {k : Key} (hk : k ∈ native) (hm : k ∉ p.all) : check native p = false :=
  Bool.eq_false_iff.2 (fun h => hm ((check_iff.1 h).2.subset hk))

/-- A handoff leaves the inherited list in place and appends fresh proofs
to the already proved list. It replaces the residual list. -/
def promote (p : Partition Key) (fresh next : List Key) : Partition Key :=
  ⟨p.inherited,p.proved++fresh,next⟩

/-- The proposed global handoff is valid exactly when the proposed split
of the previous residual list is valid. -/
theorem promote_iff {native : List Key} {p : Partition Key}
    (before : check native p = true) (fresh next : List Key) :
    check native (promote p fresh next) = true ↔
      check p.residual ⟨[],fresh,next⟩ = true := by
  have h := check_iff.1 before
  have hn : p.residual.Nodup := by
    have h0 : (p.inherited ++ (p.proved ++ p.residual)).Pairwise (· ≠ ·) := checked_nodup before
    exact (List.pairwise_append.1 (List.pairwise_append.1 h0).2.1).2.1
  rw [check_iff,check_iff]
  constructor
  · rintro ⟨_,hp⟩
    have hh : List.Perm ((p.inherited++p.proved)++p.residual)
        ((p.inherited++p.proved)++(fresh++next)) := by
      simpa only [Partition.all,promote,List.append_assoc] using h.2.symm.trans hp
    exact ⟨hn,(List.perm_append_left_iff (p.inherited++p.proved)).1 hh⟩
  · rintro ⟨_,hp⟩
    have hr : List.Perm p.residual (fresh++next) := by
      simpa only [Partition.all,List.nil_append] using hp
    have hh := hr.append_left (p.inherited++p.proved)
    exact ⟨h.1,h.2.trans (by simpa only [Partition.all,promote,List.append_assoc] using hh)⟩

theorem promote_accounting {p : Partition Key} {fresh next : List Key}
    (split : check p.residual ⟨[],fresh,next⟩ = true) :
    p.residual.length = fresh.length+next.length ∧
    (promote p fresh next).proved.length = p.proved.length+fresh.length ∧
    (promote p fresh next).residual.length = p.residual.length-fresh.length := by
  have h := (check_iff.1 split).2.length_eq
  simp only [Partition.all,List.nil_append,List.length_append] at h
  refine ⟨h,List.length_append,?_⟩
  change next.length = p.residual.length-fresh.length
  omega

/-- Checkable key provenance and external proof provenance meet here.
An inherited or proved row requires a reason for excluding its own key. -/
def Excludes (Witness : Key → Prop) (xs : List Key) : Prop :=
  ∀ k ∈ xs, ¬ Witness k

theorem witness_residual {native : List Key} {p : Partition Key} {Witness : Key → Prop}
    (h : check native p = true)
    (inherited : Excludes Witness p.inherited) (proved : Excludes Witness p.proved)
    {k : Key} (hk : k ∈ native) (hw : Witness k) : k ∈ p.residual := by
  rcases (exact_membership h k).1 hk with hi | hp | hr
  · exact False.elim (inherited k hi hw)
  · exact False.elim (proved k hp hw)
  · exact hr


theorem exhausted {native : List Key} {p : Partition Key} {Witness : Key → Prop}
    (h : check native p = true) (hr : p.residual = [])
    (inherited : Excludes Witness p.inherited) (proved : Excludes Witness p.proved) :
    Excludes Witness native := by
  intro k hk hw
  have hm := witness_residual h inherited proved hk hw
  simp [hr] at hm

theorem witness_after_promotion {native : List Key} {p : Partition Key} {fresh next : List Key}
    {Witness : Key → Prop} (before : check native p = true)
    (split : check p.residual ⟨[],fresh,next⟩ = true)
    (inherited : Excludes Witness p.inherited) (proved : Excludes Witness p.proved)
    (certs : Excludes Witness fresh)
    {k : Key} (hk : k ∈ native) (hw : Witness k) : k ∈ next := by
  have after := (promote_iff before fresh next).2 split
  apply witness_residual after inherited _ hk hw
  intro j hj
  rcases List.mem_append.1 hj with ho | hn
  · exact proved j ho
  · exact certs j hn

namespace Examples

structure NativeKey where
  scope : Nat × Nat
  signedTag : Nat
  row : Nat
  deriving DecidableEq

def a : NativeKey := ⟨(1,2),1,10⟩
def b : NativeKey := ⟨(1,2),17,10⟩
def c : NativeKey := ⟨(1,2),1,11⟩
def d : NativeKey := ⟨(1,2),17,11⟩
def foreignD : NativeKey := ⟨(2,1),17,11⟩

def native : List NativeKey := [a,b,c,d]
def initial : Partition NativeKey := ⟨[a],[b],[c,d]⟩
def duplicate : Partition NativeKey := ⟨[a],[b],[c,a]⟩
def foreign : Partition NativeKey := ⟨[a],[b],[c,foreignD]⟩

def ScopeLE (x y : Nat × Nat) : Prop := x.1 ≤ y.1 ∧ x.2 ≤ y.2

theorem valid_advance :
    check native initial = true ∧
    check initial.residual ⟨[],[c],[d]⟩ = true ∧
    check native (promote initial [c] [d]) = true ∧
    (promote initial [c] [d]).proved.length = 2 ∧
    (promote initial [c] [d]).residual.length = 1 := by decide

theorem duplicate_control :
    duplicate.all.length = native.length ∧ check native duplicate = false ∧
    check [a,a] ⟨[a],[],[a]⟩ = false ∧
    check initial.residual ⟨[],[a],[d]⟩ = false := by decide

theorem incomparable_scope_control :
    d.signedTag = foreignD.signedTag ∧ d.row = foreignD.row ∧
    ¬ ScopeLE d.scope foreignD.scope ∧ ¬ ScopeLE foreignD.scope d.scope ∧
    foreign.all.length = native.length ∧ check native foreign = false := by
  simp only [ScopeLE]
  decide

end Examples
end CertificateLedger

#print axioms CertificateLedger.check_iff
#print axioms CertificateLedger.checked_nodup
#print axioms CertificateLedger.exact_membership
#print axioms CertificateLedger.separation
#print axioms CertificateLedger.exact_accounting
#print axioms CertificateLedger.weighted_accounting
#print axioms CertificateLedger.duplicate_reject
#print axioms CertificateLedger.foreign_reject
#print axioms CertificateLedger.omission_reject
#print axioms CertificateLedger.promote_iff
#print axioms CertificateLedger.promote_accounting
#print axioms CertificateLedger.witness_residual
#print axioms CertificateLedger.exhausted
#print axioms CertificateLedger.witness_after_promotion
#print axioms CertificateLedger.Examples.valid_advance
#print axioms CertificateLedger.Examples.duplicate_control
#print axioms CertificateLedger.Examples.incomparable_scope_control
