import Std

namespace BoundaryKey

variable {α κ β : Type}

structure Layer (α κ : Type) where
  rows : List α
  key : α → κ
  edge : α → α → Bool

def Successor (g : Layer α κ) (a : α) (k : κ) : Prop :=
  ∃ b ∈ g.rows, g.edge a b = true ∧ g.key b = k

/-- A retained source key is sufficient if each fiber has the same set
of observable successor keys. Each representative may realize a key
using a different concrete target. -/
def Stable (read : α → β) (g : Layer α κ) : Prop :=
  ∀ a b, read a = read b → ∀ k, Successor g a k ↔ Successor g b k

def Valid (read : α → κ) : List (Layer α κ) → Prop
  | [] => True
  | g::rest => Stable read g ∧ Valid g.key rest

def Trace (a : α) : List (Layer α κ) → List κ → Prop
  | [], [] => True
  | g::rest, k::ks =>
      ∃ b ∈ g.rows, g.edge a b = true ∧ g.key b = k ∧ Trace b rest ks
  | _, _ => False

/-- Quotient step using any representative of the current source key. -/
def KeyTrace (read : α → κ) (a : κ) : List (Layer α κ) → List κ → Prop
  | [], [] => True
  | g::rest, k::ks =>
      (∃ b, read b = a ∧ Successor g b k) ∧ KeyTrace g.key k rest ks
  | _, _ => False

theorem trace_iff {gs : List (Layer α κ)} {read : α → κ}
    (h : Valid read gs) (a : α) (ks : List κ) :
    Trace a gs ks ↔ KeyTrace read (read a) gs ks := by
  induction gs generalizing a read ks with
  | nil => cases ks <;> rfl
  | cons g rest ih =>
    cases ks with
    | nil => rfl
    | cons k ks =>
      obtain ⟨stable,tail⟩ := h
      constructor
      · rintro ⟨b,hb,he,hk,ht⟩
        refine ⟨⟨a,rfl,b,hb,he,hk⟩,?_⟩
        rw [← hk]
        exact (ih tail b ks).mp ht
      · rintro ⟨⟨other,hkey,ht⟩,hs⟩
        obtain ⟨b,hb,he,hk⟩ := (stable other a hkey k).mp ht
        refine ⟨b,hb,he,hk,(ih tail b ks).mpr ?_⟩
        rwa [hk]

theorem frontier_trace_iff {gs : List (Layer α κ)} {read : α → κ}
    (h : Valid read gs) (start : List α) (ks : List κ) :
    (∃ a ∈ start, Trace a gs ks) ↔
      ∃ k ∈ start.map read, KeyTrace read k gs ks := by
  constructor
  · rintro ⟨a,ha,ht⟩
    exact ⟨read a,List.mem_map.mpr ⟨a,ha,rfl⟩,(trace_iff h a ks).mp ht⟩
  · rintro ⟨k,hk,ht⟩
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hk
    exact ⟨a,ha,(trace_iff h a ks).mpr ht⟩

theorem valid_take {gs : List (Layer α κ)} {read : α → κ}
    (h : Valid read gs) (n : Nat) : Valid read (gs.take n) := by
  induction gs generalizing n read with
  | nil => simpa using h
  | cons g rest ih =>
    cases n with
    | zero => trivial
    | succ j => exact ⟨h.1,ih h.2 j⟩

/-- Every prefix has the same possible key traces. In particular the
empty prefixes and the first empty prefix are preserved. -/
theorem prefix_iff {gs : List (Layer α κ)} {read : α → κ}
    (h : Valid read gs) (start : List α) (n : Nat) :
    (∃ a ∈ start, ∃ ks, Trace a (gs.take n) ks) ↔
      ∃ k ∈ start.map read, ∃ ks, KeyTrace read k (gs.take n) ks := by
  have aux := valid_take h n
  constructor
  · rintro ⟨a,ha,ks,ht⟩
    exact ⟨read a,List.mem_map.mpr ⟨a,ha,rfl⟩,ks,(trace_iff aux a ks).mp ht⟩
  · rintro ⟨k,hk,ks,ht⟩
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hk
    exact ⟨a,ha,ks,(trace_iff aux a ks).mpr ht⟩

/-- Stable keys can drop an unobserved coordinate: the check is about
possible next keys, rather than about equality of concrete successors. -/
theorem stable_of_read {g : Layer α κ} {read : α → β}
    (h : ∀ a b, read a = read b → ∀ s ∈ g.rows, g.edge a s = g.edge b s) :
    Stable read g := by
  intro a b hab k
  constructor
  · rintro ⟨s,hs,he,hk⟩
    exact ⟨s,hs,(h a b hab s hs).symm.trans he,hk⟩
  · rintro ⟨s,hs,he,hk⟩
    exact ⟨s,hs,(h a b hab s hs).trans he,hk⟩

section Signature
variable [DecidableEq κ]

def sees (g : Layer α κ) (a : α) (k : κ) : Bool :=
  g.rows.any fun b => g.edge a b && decide (g.key b = k)

theorem sees_iff {g : Layer α κ} {a : α} {k : κ} :
    sees g a k = true ↔ Successor g a k := by
  simp [sees,Successor,List.any_eq_true,Bool.and_eq_true]

/-- One bit per offered target key, in the fixed row order. Duplicate
columns are harmless and may be removed before using the signature. -/
def signature (g : Layer α κ) (a : α) : List Bool :=
  (g.rows.map g.key).map (sees g a)

theorem signature_iff {g : Layer α κ} {a b : α} :
    signature g a = signature g b ↔
      ∀ k, Successor g a k ↔ Successor g b k := by
  rw [signature,signature,List.map_inj_left]
  constructor
  · intro h k
    constructor
    · rintro ⟨x,hx,he,hk⟩
      have keyMem : k ∈ g.rows.map g.key := List.mem_map.mpr ⟨x,hx,hk⟩
      exact sees_iff.mp ((h k keyMem).symm.trans (sees_iff.mpr ⟨x,hx,he,hk⟩))
    · rintro ⟨x,hx,he,hk⟩
      have keyMem : k ∈ g.rows.map g.key := List.mem_map.mpr ⟨x,hx,hk⟩
      exact sees_iff.mp ((h k keyMem).trans (sees_iff.mpr ⟨x,hx,he,hk⟩))
  · intro h k _
    have hb : (sees g a k = true) ↔ (sees g b k = true) :=
      sees_iff.trans ((h k).trans sees_iff.symm)
    cases ha : sees g a k <;> cases hc : sees g b k <;> simp_all

/-- A query chooses any subset of observable successor keys. This
characterizes the coarsest boundary equivalence that works for all such
queries. In particular singleton queries witness every unsafe merge. -/
theorem coarsest_queries {g : Layer α κ} {a b : α} :
    signature g a = signature g b ↔
      ∀ Q : κ → Prop,
        (∃ k, Successor g a k ∧ Q k) ↔ (∃ k, Successor g b k ∧ Q k) := by
  rw [signature_iff]
  constructor
  · intro h Q
    exact ⟨fun ⟨k,hk,hQ⟩ => ⟨k,(h k).mp hk,hQ⟩,
      fun ⟨k,hk,hQ⟩ => ⟨k,(h k).mpr hk,hQ⟩⟩
  · intro h k
    have hh := h (fun q => q = k)
    simpa using hh

/-- Under stable downstream reads, this boundary signature is also the
coarsest equivalence preserving the observable language of every prefix.
The one-step prefix separates any two different signatures. -/
theorem coarsest_prefixes {g : Layer α κ} {rest : List (Layer α κ)} {a b : α}
    (hTail : Valid g.key rest) :
    signature g a = signature g b ↔
      ∀ n ks, Trace a ((g::rest).take n) ks ↔ Trace b ((g::rest).take n) ks := by
  rw [signature_iff]
  constructor
  · intro h n ks
    cases n with
    | zero => cases ks <;> rfl
    | succ n =>
      cases ks with
      | nil => rfl
      | cons k ks =>
        have valid := valid_take hTail n
        have hop {x y : α} (hx : g.key x = k) (hy : g.key y = k)
            (hpath : Trace x (rest.take n) ks) : Trace y (rest.take n) ks := by
          apply (trace_iff valid y ks).mpr
          rw [hy,← hx]
          exact (trace_iff valid x ks).mp hpath
        constructor
        · rintro ⟨x,hx,he,hkey,hpath⟩
          obtain ⟨y,hy,he',hkey'⟩ := (h k).mp ⟨x,hx,he,hkey⟩
          exact ⟨y,hy,he',hkey',hop hkey hkey' hpath⟩
        · rintro ⟨y,hy,he',hkey',hpath⟩
          obtain ⟨x,hx,he,hkey⟩ := (h k).mpr ⟨y,hy,he',hkey'⟩
          exact ⟨x,hx,he,hkey,hop hkey' hkey hpath⟩
  · intro h k
    have one (x : α) : Trace x ((g::rest).take 1) [k] ↔ Successor g x k := by
      simp [Trace,Successor]
    exact (one a).symm.trans ((h 1 [k]).trans (one b))

theorem factors_through_key {g : Layer α κ} {read : α → β} :
    Stable read g ↔ ∀ a b, read a = read b → signature g a = signature g b := by
  constructor
  · exact fun h a b hk => signature_iff.mpr (h a b hk)
  · exact fun h a b hk => signature_iff.mp (h a b hk)

theorem signature_stable (g : Layer α κ) : Stable (signature g) g :=
  factors_through_key.mpr (fun _ _ h => h)

theorem covers_step_iff {g : Layer α κ} {read : α → β}
    (h : Stable read g) {a : α} {k : κ} {pool : List α}
    (cover : ∃ b ∈ pool, read b = read a) :
    Successor g a k ↔ ∃ b ∈ pool, read b = read a ∧ sees g b k = true := by
  constructor
  · intro ha
    obtain ⟨b,hb,hkey⟩ := cover
    exact ⟨b,hb,hkey,sees_iff.mpr ((h b a hkey k).mpr ha)⟩
  · rintro ⟨b,_,hkey,hb⟩
    exact (h b a hkey k).mp (sees_iff.mp hb)

end Signature

private def alternateRows : Layer Nat Nat :=
  ⟨[10,12],fun _ => 7,fun a b => if a%4<2 then decide (b = 10) else decide (b = 12)⟩

theorem different_concrete_successors_same_boundary :
    Stable (fun _ : Nat => 0) alternateRows ∧
      alternateRows.edge 0 10 = true ∧ alternateRows.edge 2 10 = false := by
  have onlyKey (a k : Nat) : Successor alternateRows a k ↔ k = 7 := by
    constructor
    · rintro ⟨b,_,_,hk⟩
      exact hk.symm
    · rintro rfl
      by_cases ha : a%4<2
      · exact ⟨10,by decide,by simp [alternateRows,ha],rfl⟩
      · exact ⟨12,by decide,by simp [alternateRows,ha],rfl⟩
  exact ⟨fun a b _ k => (onlyKey a k).trans (onlyKey b k).symm,by decide,by decide⟩

end BoundaryKey

#print axioms BoundaryKey.trace_iff
#print axioms BoundaryKey.frontier_trace_iff
#print axioms BoundaryKey.valid_take
#print axioms BoundaryKey.prefix_iff
#print axioms BoundaryKey.stable_of_read
#print axioms BoundaryKey.sees_iff
#print axioms BoundaryKey.signature_iff
#print axioms BoundaryKey.coarsest_queries
#print axioms BoundaryKey.factors_through_key
#print axioms BoundaryKey.signature_stable
#print axioms BoundaryKey.covers_step_iff
#print axioms BoundaryKey.different_concrete_successors_same_boundary
#print axioms BoundaryKey.coarsest_prefixes
