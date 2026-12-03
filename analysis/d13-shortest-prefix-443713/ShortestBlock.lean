import Std

namespace ShortestBlock

variable {α : Type} [DecidableEq α]

/-- State lists are supplied in visitation order. A walk records the selected
state at each successive layer. -/
inductive Walk (edge : α → α → Bool) : α → List (List α) → List α → Prop where
  | stop : Walk edge a [] []
  | next : b ∈ allowed → edge a b = true → Walk edge b layers path →
      Walk edge a (allowed::layers) (b::path)

def Admits (edge : α → α → Bool) (start : List α) (layers : List (List α)) : Prop :=
  ∃ a ∈ start, ∃ path, Walk edge a layers path

private def checkRest (edge : α → α → Bool) : α → List (List α) → List α → Bool
  | _, [], [] => true
  | a, allowed::layers, b::path =>
      decide (b ∈ allowed) && edge a b && checkRest edge b layers path
  | _, _, _ => false

def checkPath (edge : α → α → Bool) (start : List α) (layers : List (List α)) :
    List α → Bool
  | [] => false
  | a::path => decide (a ∈ start) && checkRest edge a layers path

private theorem rest_iff (edge : α → α → Bool) (a : α)
    (layers : List (List α)) (path : List α) :
    checkRest edge a layers path = true ↔ Walk edge a layers path := by
  induction layers generalizing a path with
  | nil =>
    cases path with
    | nil => exact ⟨fun _ => .stop,fun _ => rfl⟩
    | cons b ps =>
      constructor
      · intro h
        cases h
      · intro h
        cases h
  | cons layer tail ih =>
    cases path with
    | nil =>
      constructor
      · intro h
        cases h
      · intro h
        cases h
    | cons b ps =>
      simp only [checkRest,Bool.and_eq_true,decide_eq_true_eq,ih]
      exact ⟨fun ⟨⟨hm,he⟩,hp⟩ => .next hm he hp,
        fun h => by cases h with | next hm he hp => exact ⟨⟨hm,he⟩,hp⟩⟩

theorem checked_path {edge : α → α → Bool} {start : List α}
    {layers : List (List α)} {path : List α}
    (h : checkPath edge start layers path = true) : Admits edge start layers := by
  cases path with
  | nil => cases h
  | cons a path =>
    simp only [checkPath,Bool.and_eq_true,decide_eq_true_eq,rest_iff] at h
    exact ⟨a,h.1,path,h.2⟩

/-- A cut may overestimate the reachable states. Every outgoing edge to an
allowed next state must stay inside the next cut. The terminal cut is empty. -/
private def checkCuts (edge : α → α → Bool) : List (List α) → List (List α) → Bool
  | [], [cut] => cut.isEmpty
  | allowed::rest, cut::next::cuts =>
      cut.all (fun a => allowed.all (fun b => !edge a b || decide (b ∈ next))) &&
      checkCuts edge rest (next::cuts)
  | _, _ => false

def checkBlock (edge : α → α → Bool) (start : List α) (layers cuts : List (List α)) : Bool :=
  match cuts with
  | [] => false
  | cut::_ => start.all (fun a => decide (a ∈ cut)) && checkCuts edge layers cuts

private theorem cuts_sound {edge : α → α → Bool} {start : α}
    {layers : List (List α)} {path : List α} (walk : Walk edge start layers path) :
    ∀ {cut : List α} {cuts : List (List α)}, checkCuts edge layers (cut::cuts) = true →
      start ∈ cut → False := by
  induction walk with
  | stop =>
    intro cut cuts h ha
    cases cuts with
    | nil =>
      have ht : cut = [] := by simpa [checkCuts] using h
      exact List.not_mem_nil (ht ▸ ha)
    | cons a rest => simp [checkCuts] at h
  | next hb he _ ih =>
    intro cut cuts hc ha
    cases cuts with
    | nil => simp [checkCuts] at hc
    | cons row rest =>
      simp only [checkCuts,Bool.and_eq_true,List.all_eq_true,Bool.or_eq_true,
        Bool.not_eq_true',decide_eq_true_eq] at hc
      have ht := hc.1 _ ha _ hb
      rw [he] at ht
      exact ih hc.2 (ht.resolve_left Bool.noConfusion)

theorem checked_block {edge : α → α → Bool} {start : List α}
    {layers cuts : List (List α)} (h : checkBlock edge start layers cuts = true) :
    ¬ Admits edge start layers := by
  rintro ⟨a,ha,path,hw⟩
  cases cuts with
  | nil => cases h
  | cons cut cuts =>
    simp only [checkBlock,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq] at h
    exact cuts_sound hw h.2 (h.1 _ ha)

omit [DecidableEq α] in
private theorem admits_take {edge : α → α → Bool} {start : List α} {layers : List (List α)}
    (h : Admits edge start layers) (n : Nat) : Admits edge start (layers.take n) := by
  obtain ⟨a,ha,path,w⟩ := h
  refine ⟨a,ha,path.take n,?_⟩
  clear ha
  induction w generalizing n with
  | stop => simp; exact .stop
  | next hb he _ ih =>
    cases n with
    | zero => exact .stop
    | succ n => exact .next hb he (ih n)

structure Certificate (α : Type) where
  cuts : List (List α)
  priorPath : List α
  deriving Repr, DecidableEq

def Certificate.horizon (cert : Certificate α) : Nat := cert.cuts.length-1

def check (edge : α → α → Bool) (start : List α) (layers : List (List α))
    (cert : Certificate α) : Bool :=
  let n := cert.horizon
  decide (n ≤ layers.length) && checkBlock edge start (layers.take n) cert.cuts &&
    (if n = 0 then true else checkPath edge start (layers.take (n-1)) cert.priorPath)

/-- Independently check a first failing prefix. A single positive path at
the preceding depth is enough to prove all shorter prefixes feasible. -/
theorem check_sound {edge : α → α → Bool} {start : List α} {layers : List (List α)}
    {cert : Certificate α} (h : check edge start layers cert = true) :
    cert.horizon ≤ layers.length ∧
      (¬ Admits edge start (layers.take cert.horizon)) ∧
      ∀ j < cert.horizon, Admits edge start (layers.take j) := by
  simp only [check,Bool.and_eq_true,decide_eq_true_eq] at h
  refine ⟨h.1.1,checked_block h.1.2,?_⟩
  intro j hj
  have hn : cert.horizon ≠ 0 := by omega
  have hPrev := checked_path (by simpa only [if_neg hn] using h.2)
  have hlen : j ≤ cert.horizon-1 := by omega
  simpa only [List.take_take,Nat.min_eq_left hlen] using admits_take hPrev j

theorem check_excludes_full {edge : α → α → Bool} {start : List α}
    {layers : List (List α)} {cert : Certificate α}
    (h : check edge start layers cert = true) : ¬ Admits edge start layers :=
  fun all => (check_sound h).2.1 (admits_take all cert.horizon)

/-- One path per live state is enough to extract a shortest-prefix
certificate. The order of a layer breaks ties between predecessors. -/
def advance (edge : α → α → Bool) (live : List (α × List α)) (allowed : List α) :
    List (α × List α) :=
  allowed.filterMap fun b =>
    (live.find? fun row => edge row.1 b).map fun row => (b,b::row.2)

omit [DecidableEq α] in
theorem advance_size (edge : α → α → Bool) (live : List (α × List α))
    (allowed : List α) : (advance edge live allowed).length ≤ allowed.length :=
  List.length_filterMap_le _ _

omit [DecidableEq α] in
theorem advance_states (edge : α → α → Bool) (live : List (α × List α))
    (allowed : List α) (b : α) :
    b ∈ (advance edge live allowed).map Prod.fst ↔
      b ∈ allowed ∧ ∃ row ∈ live, edge row.1 b = true := by
  have eq (ys : List α) : (advance edge live ys).map Prod.fst =
      ys.filter (fun y => (live.find? (fun row => edge row.1 y)).isSome) := by
    induction ys with
    | nil => rfl
    | cons y ys ih =>
      cases h : live.find? (fun row => edge row.1 y) <;>
        simp only [advance,List.filterMap_cons,h,Option.map_none,Option.map_some,
          List.map_cons,List.filter_cons,Option.isSome_none,Option.isSome_some,
          Bool.false_eq_true,if_false,if_true] at *
      · exact ih
      · rw [ih]
  rw [eq,List.mem_filter,List.find?_isSome]

private def forward (edge : α → α → Bool) (live : List (α × List α))
    (revCuts : List (List α)) (priorPath : List α) :
    List (List α) → Option (Certificate α)
  | [] =>
      if live.isEmpty then some ⟨([]::revCuts).reverse,priorPath⟩ else none
  | allowed::rest =>
      match live with
      | [] => some ⟨([]::revCuts).reverse,priorPath⟩
      | row::tail =>
          forward edge (advance edge (row::tail) allowed)
            (((row::tail).map Prod.fst)::revCuts) row.2.reverse rest

/-- An extractor is separate from the independent verifier `check`.
Its output stores only the cuts and one positive path. -/
def extract (edge : α → α → Bool) (start : List α) (layers : List (List α)) :
    Option (Certificate α) :=
  forward edge (start.map fun a => (a,[a])) [] [] layers

theorem altered_cut_rejected :
    let edge : Nat → Nat → Bool := fun a b => decide (a = b)
    let layers : List (List Nat) := [[1,3],[3]]
    check edge [1,3] layers ⟨[[1,3],[1],[]],[1,1]⟩ = false ∧
    checkPath edge [1,3] layers [3,3,3] = true := by decide

theorem empty_start_control :
    let edge : Nat → Nat → Bool := fun a b => decide (a = b)
    check edge [] [[1]] ⟨[[]],[]⟩ = true := by decide

end ShortestBlock

#print axioms ShortestBlock.checked_path
#print axioms ShortestBlock.checked_block
#print axioms ShortestBlock.check_sound
#print axioms ShortestBlock.altered_cut_rejected
#print axioms ShortestBlock.empty_start_control
#print axioms ShortestBlock.advance_size
#print axioms ShortestBlock.check_excludes_full
#print axioms ShortestBlock.advance_states
