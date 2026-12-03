import Std

namespace BackwardLedger

variable {α ν κ : Type}

structure Layer (α ν : Type) where
  observe : α → ν
  rows : List α
  edge : α → α → Bool

def Reach (g : Layer α ν) (read : α → κ) (a : α) (k : κ) : Prop :=
  ∃ c ∈ g.rows, g.edge a c = true ∧ read c = k

def Agree (g : Layer α ν) (read : α → κ) (a b : α) : Prop :=
  ∀ k, Reach g read a k ↔ Reach g read b k

def mask [DecidableEq κ] (g : Layer α ν) (read : α → κ) (a : α) : List Bool :=
  (g.rows.map read).map (fun k => g.rows.any (fun c => g.edge a c && decide (read c = k)))

private theorem any_reach [DecidableEq κ] {g : Layer α ν} {read : α → κ} {a : α} {k : κ} :
    (g.rows.any (fun c => g.edge a c && decide (read c = k))) = true ↔ Reach g read a k := by
  simp [Reach,List.any_eq_true,Bool.and_eq_true]

theorem mask_iff [DecidableEq κ] {g : Layer α ν} {read : α → κ} {a b : α} :
    mask g read a = mask g read b ↔ Agree g read a b := by
  rw [mask,mask,List.map_inj_left]
  constructor
  · intro h k
    constructor
    · rintro ⟨c,hc,he,hk⟩
      have hk' := List.mem_map.mpr ⟨c,hc,hk⟩
      exact any_reach.mp ((h k hk').symm.trans (any_reach.mpr ⟨c,hc,he,hk⟩))
    · rintro ⟨c,hc,he,hk⟩
      have hk' := List.mem_map.mpr ⟨c,hc,hk⟩
      exact any_reach.mp ((h k hk').trans (any_reach.mpr ⟨c,hc,he,hk⟩))
  · intro h k _
    have he := any_reach.trans ((h k).trans any_reach.symm)
    cases ha : g.rows.any (fun c => g.edge a c && decide (read c = k)) <;>
      cases hb : g.rows.any (fun c => g.edge b c && decide (read c = k)) <;> simp_all

inductive Key (ν : Type) where
  | terminal (obs : ν)
  | step (obs : ν) (reached : List Bool)
  deriving DecidableEq, Repr

/-- Work backward. Each stage groups by its observation and the set
of reachable blocks of the already-refined next stage. -/
def refined [DecidableEq ν] (terminal : α → ν) : List (Layer α ν) → α → Key ν
  | [], a => .terminal (terminal a)
  | g::gs, a => .step (g.observe a) (mask g (refined terminal gs) a)

theorem refine_step_iff [DecidableEq ν] {terminal : α → ν}
    {g : Layer α ν} {gs : List (Layer α ν)} {a b : α} :
    refined terminal (g::gs) a = refined terminal (g::gs) b ↔
      g.observe a = g.observe b ∧ Agree g (refined terminal gs) a b := by
  simp only [refined,Key.step.injEq,mask_iff]

/-- The model assigns a key function at each suffix. Every key determines
the designated observation and exactly which next blocks are reachable. -/
def Sufficient (terminal : α → ν) (tag : List (Layer α ν) → α → κ) :
    List α → List (Layer α ν) → Prop
  | front, [] => ∀ a ∈ front, ∀ b ∈ front, tag [] a = tag [] b → terminal a = terminal b
  | front, g::gs =>
    (∀ a ∈ front, ∀ b ∈ front,
      tag (g::gs) a = tag (g::gs) b → g.observe a = g.observe b ∧ Agree g (tag gs) a b) ∧
    Sufficient terminal tag g.rows gs

theorem refined_sufficient [DecidableEq ν] (terminal : α → ν)
    (front : List α) (gs : List (Layer α ν)) :
    Sufficient terminal (refined terminal) front gs := by
  induction gs generalizing front with
  | nil => intro a _ b _ h; exact Key.terminal.inj h
  | cons g gs ih => exact ⟨fun _ _ _ _ h => refine_step_iff.mp h,ih g.rows⟩

private theorem agree_of_factor {g : Layer α ν} {read : α → κ} {read' : α → Key ν}
    {a b : α} (h : Agree g read a b)
    (factors : ∀ c ∈ g.rows, ∀ d ∈ g.rows, read c = read d → read' c = read' d) :
    Agree g read' a b := by
  intro k
  constructor
  · rintro ⟨c,hc,he,hk⟩
    obtain ⟨d,hd,he',hkd⟩ := (h (read c)).mp ⟨c,hc,he,rfl⟩
    exact ⟨d,hd,he',(factors d hd c hc hkd).trans hk⟩
  · rintro ⟨c,hc,he,hk⟩
    obtain ⟨d,hd,he',hkd⟩ := (h (read c)).mpr ⟨c,hc,he,rfl⟩
    exact ⟨d,hd,he',(factors d hd c hc hkd).trans hk⟩

/-- Every sufficient successor ledger on the supplied rows refines the
backward ledger. The comparison preserves exact next-block sets. -/
theorem refined_coarsest [DecidableEq ν] {terminal : α → ν}
    {tag : List (Layer α ν) → α → κ} {gs : List (Layer α ν)} {front : List α}
    (h : Sufficient terminal tag front gs) :
    ∀ a ∈ front, ∀ b ∈ front, tag gs a = tag gs b →
      refined terminal gs a = refined terminal gs b := by
  induction gs generalizing front with
  | nil => exact fun a ha b hb he => congrArg Key.terminal (h a ha b hb he)
  | cons g gs ih =>
    intro a ha b hb he
    obtain ⟨sameObs,sameNext⟩ := h.1 a ha b hb he
    exact refine_step_iff.mpr ⟨sameObs,agree_of_factor sameNext (ih h.2)⟩

/-- Full observable traces, including the observation of the current and
terminal states. Branch choices yielding the same word are identified. -/
def Trace (terminal : α → ν) (a : α) : List (Layer α ν) → List ν → Prop
  | [], word => word = [terminal a]
  | g::gs, head::word =>
    head = g.observe a ∧ ∃ c ∈ g.rows, g.edge a c = true ∧ Trace terminal c gs word
  | _::_, [] => False

theorem refined_preserves_trace [DecidableEq ν] {terminal : α → ν}
    {gs : List (Layer α ν)} {a b : α} (h : refined terminal gs a = refined terminal gs b)
    (word : List ν) : Trace terminal a gs word ↔ Trace terminal b gs word := by
  induction gs generalizing a b word with
  | nil =>
    change Key.terminal (terminal a) = Key.terminal (terminal b) at h
    simp [Trace,Key.terminal.inj h]
  | cons g gs ih =>
    cases word with
    | nil => rfl
    | cons head word =>
      obtain ⟨obs,reach⟩ := refine_step_iff.mp h
      constructor
      · rintro ⟨ho,c,hc,he,ht⟩
        obtain ⟨d,hd,he',hk⟩ := (reach (refined terminal gs c)).mp ⟨c,hc,he,rfl⟩
        exact ⟨ho.trans obs,d,hd,he',(ih hk word).mpr ht⟩
      · rintro ⟨ho,c,hc,he,ht⟩
        obtain ⟨d,hd,he',hk⟩ := (reach (refined terminal gs c)).mpr ⟨c,hc,he,rfl⟩
        exact ⟨ho.trans obs.symm,d,hd,he',(ih hk word).mpr ht⟩

def words (terminal : α → ν) (a : α) : List (Layer α ν) → List (List ν)
  | [] => [[terminal a]]
  | g::gs => (g.rows.filter (g.edge a)).flatMap
    (fun c => (words terminal c gs).map (List.cons (g.observe a)))

theorem mem_words_iff {terminal : α → ν} {a : α}
    {gs : List (Layer α ν)} {word : List ν} :
    word ∈ words terminal a gs ↔ Trace terminal a gs word := by
  induction gs generalizing a word with
  | nil => simp [words,Trace]
  | cons g gs ih =>
    simp only [words,List.mem_flatMap,List.mem_filter,List.mem_map,ih]
    cases word with
    | nil => simp [Trace]
    | cons head word =>
      simp only [List.cons.injEq,Trace]
      constructor
      · rintro ⟨c,⟨hc,he⟩,tail,ht,hhead,rfl⟩
        exact ⟨hhead.symm,c,hc,he,ht⟩
      · rintro ⟨hhead,c,hc,he,ht⟩
        exact ⟨c,⟨hc,he⟩,word,ht,hhead.symm,rfl⟩

private def example₁ : Layer Nat Nat :=
  ⟨fun _ => 0,[2,3,4],fun a c => decide ((a = 0 ∧ (c = 2 ∨ c = 3)) ∨ (a = 1 ∧ c = 4))⟩

private def example₂ : Layer Nat Nat :=
  ⟨fun _ => 1,[5,6],fun a c => decide ((a = 2 ∧ c = 5) ∨ (a = 3 ∧ c = 6) ∨ a = 4)⟩

theorem same_traces_different_ledger :
    (∀ word, Trace id 0 [example₁,example₂] word ↔ Trace id 1 [example₁,example₂] word) ∧
    refined id [example₁,example₂] 0 ≠ refined id [example₁,example₂] 1 := by
  refine ⟨?_,by decide⟩
  intro word
  rcases word with _ | ⟨a,_ | ⟨b,cs⟩⟩ <;>
    simp [Trace,example₁,example₂] <;> grind

end BackwardLedger

#print axioms BackwardLedger.mask_iff
#print axioms BackwardLedger.refine_step_iff
#print axioms BackwardLedger.refined_sufficient
#print axioms BackwardLedger.refined_coarsest
#print axioms BackwardLedger.refined_preserves_trace
#print axioms BackwardLedger.same_traces_different_ledger
#print axioms BackwardLedger.mem_words_iff
