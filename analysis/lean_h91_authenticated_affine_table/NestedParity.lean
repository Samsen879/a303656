import AffineCycle

namespace NestedParity

open AffineCycle

structure Class where
  residue : Int
  period : Int

def Class.contains (c : Class) (x : Int) : Prop := Congr c.period x c.residue

instance (c : Class) (x : Int) : Decidable (c.contains x) :=
  inferInstanceAs (Decidable (Congr c.period x c.residue))

/-- A child period is a multiple of the parent period, and the residues agree modulo the parent. -/
def Refines (parent child : Class) : Prop :=
  0 < parent.period ∧ parent.period ∣ child.period ∧ parent.contains child.residue

theorem refines_subset {parent child : Class} (h : Refines parent child) {x : Int}
    (hx : child.contains x) : parent.contains x := by
  have hd := Int.dvd_trans h.2.1 (congr_iff_dvd.mp hx)
  have hr := congr_iff_dvd.mp h.2.2
  apply congr_iff_dvd.mpr
  rw [show x-parent.residue = (x-child.residue)+(child.residue-parent.residue) by omega]
  exact Int.dvd_add hd hr

def Nested (root : Class) : List Class → Prop
  | [] => 0 < root.period
  | child::rest => Refines root child ∧ Nested child rest

instance (a b : Class) : Decidable (Refines a b) :=
  inferInstanceAs (Decidable (0 < a.period ∧ a.period ∣ b.period ∧ a.contains b.residue))

private def nestedDecidable (root : Class) : (children : List Class) → Decidable (Nested root children)
  | [] => inferInstanceAs (Decidable (0 < root.period))
  | child::rest =>
    letI := nestedDecidable child rest
    inferInstanceAs (Decidable (Refines root child ∧ Nested child rest))

instance (root : Class) (children : List Class) : Decidable (Nested root children) :=
  nestedDecidable root children

def terminal (root : Class) : List Class → Class
  | [] => root
  | child::rest => terminal child rest

theorem nested_period_pos {root : Class} {children : List Class} (h : Nested root children) :
    0 < root.period := by
  cases children with
  | nil => exact h
  | cons _ _ => exact h.1.1

private theorem period_le_of_refines {a b : Class} (h : Refines a b) (hb : 0 < b.period) :
    a.period ≤ b.period := Int.le_of_dvd hb h.2.1

/-- The terminal period is at least every period certified on its branch. -/
theorem monotone_to_terminal {root c : Class} {children : List Class} (h : Nested root children)
    (hm : c ∈ root::children) : c.period ≤ (terminal root children).period := by
  induction children generalizing root c with
  | nil =>
    obtain rfl : c = root := by simpa using hm
    exact Int.le_refl _
  | cons child rest ih =>
    obtain ⟨hl,hn⟩ := h
    rcases List.mem_cons.mp hm with rfl | ht
    · exact Int.le_trans (period_le_of_refines hl (nested_period_pos hn))
        (ih hn (List.mem_cons_self))
    · exact ih hn ht

theorem terminal_subset {root : Class} {children : List Class} (h : Nested root children)
    {x : Int} (hx : (terminal root children).contains x) : root.contains x := by
  induction children generalizing root with
  | nil => exact hx
  | cons child rest ih => exact refines_subset h.1 (ih h.2 hx)

/-- The exact source contract is local to the parent class. -/
def Calibrated (v : Int → Nat) (depth : Nat) (root : Class) : List Class → Prop
  | [] => ∀ x, root.contains x → depth ≤ v x
  | child::rest =>
    (∀ x, root.contains x → depth ≤ v x) ∧
    (∀ x, root.contains x → (child.contains x ↔ depth+1 ≤ v x)) ∧
    Calibrated v (depth+1) child rest

theorem shell_exact {v : Int → Nat} {depth : Nat} {root child : Class} {rest : List Class}
    (hc : Calibrated v depth root (child::rest)) {x : Int}
    (hx : root.contains x) (hNot : ¬ child.contains x) : v x = depth := by
  have hl := hc.1 x hx
  have hn : ¬ depth+1 ≤ v x := fun h => hNot ((hc.2.1 x hx).mpr h)
  omega

inductive Verdict where
  | outside
  | exact (depth : Nat)
  | unresolved
  deriving DecidableEq

def classify (depth : Nat) (root : Class) : List Class → Int → Verdict
  | [], x => if root.contains x then .unresolved else .outside
  | child::rest, x =>
    if root.contains x then
      if child.contains x then classify (depth+1) child rest x else .exact depth
    else .outside

/-- Sound exact shells, with a valuation lower bound on the terminal shell. -/
theorem verdict_correct {v : Int → Nat} {depth : Nat} {root : Class} {children : List Class} {x : Int}
    (hc : Calibrated v depth root children) :
    let r := classify depth root children x
    (r = .outside ↔ ¬ root.contains x) ∧
      (∀ d, r = .exact d → v x = d) ∧
      (r = .unresolved → depth+children.length ≤ v x) := by
  induction children generalizing root depth with
  | nil =>
    by_cases hR : root.contains x
    · simpa [classify,hR] using hc x hR
    · simp [classify,hR]
  | cons child rest ih =>
    by_cases hR : root.contains x
    · by_cases hC : child.contains x
      · have h := ih (root := child) (depth := depth+1) hc.2.2
        have hDepth : depth+(child::rest).length = depth+1+rest.length := by
          simp only [List.length_cons]
          omega
        simpa only [classify,if_pos hR,if_pos hC,hDepth,hR,hC,not_true_eq_false] using h
      · simpa [classify,hR,hC] using shell_exact hc hR hC
    · simp [classify,hR]

/-- Exactly the terminal class remains unresolved after the supplied children. -/
theorem unresolved_iff_terminal {root : Class} {children : List Class} {depth : Nat} {x : Int}
    (h : Nested root children) :
    classify depth root children x = .unresolved ↔ (terminal root children).contains x := by
  induction children generalizing root depth with
  | nil =>
    by_cases hr : root.contains x <;> simp [classify,terminal,hr]
  | cons child rest ih =>
    by_cases hr : root.contains x
    · by_cases hc : child.contains x
      · simpa only [classify,if_pos hr,if_pos hc,terminal] using ih (depth := depth+1) h.2
      · have hleaf : ¬ (terminal child rest).contains x := fun hh => hc (terminal_subset h.2 hh)
        simp [classify,terminal,hr,hc,hleaf]
    · have hleaf : ¬ (terminal child rest).contains x :=
        fun hh => hr (refines_subset h.1 (terminal_subset h.2 hh))
      simp [classify,terminal,hr,hleaf]

def InWindow (L U x : Int) : Prop := L ≤ x ∧ x ≤ U

private theorem same_class_unique {c : Class} {L U x y : Int}
    (hWide : U-L < c.period)
    (hx : InWindow L U x) (hy : InWindow L U y)
    (hc : c.contains x) (hc' : c.contains y) : x = y := by
  have ordered (a b : Int) (ha : InWindow L U a) (hb : InWindow L U b)
      (hab : a < b) (ha' : c.contains a) (hb' : c.contains b) : False := by
    have hd := congr_iff_dvd.mp (hb'.trans ha'.symm)
    have hle := Int.le_of_dvd (show 0 < b-a by omega) hd
    exact (Int.not_le_of_gt hWide) (Int.le_trans hle (Int.sub_le_sub hb.2 ha.1))
  rcases Int.lt_trichotomy x y with h | h | h
  · exact (ordered x y hx hy h hc hc').elim
  · exact h
  · exact (ordered y x hy hx h hc' hc).elim

/-- Once any checked period exceeds U-L, a branch leaves at most one unresolved physical index. -/
theorem crossed_unresolved_unique {root c : Class} {children : List Class} {depth : Nat}
    {L U x y : Int} (h : Nested root children) (hm : c ∈ root::children)
    (hWide : U-L < c.period) (hx : InWindow L U x) (hy : InWindow L U y)
    (hux : classify depth root children x = .unresolved)
    (huy : classify depth root children y = .unresolved) : x = y := by
  have hTerminal := Int.lt_of_lt_of_le hWide (monotone_to_terminal h hm)
  exact same_class_unique hTerminal hx hy ((unresolved_iff_terminal h).mp hux)
    ((unresolved_iff_terminal h).mp huy)

structure Branch where
  prime : Nat
  depth : Nat
  root : Class
  children : List Class

def Branch.verdict (b : Branch) (x : Int) : Verdict := classify b.depth b.root b.children x

def isOdd : Verdict → Bool
  | .exact d => d%2 == 1
  | _ => false

def Branch.stuck (b : Branch) (x : Int) : Bool := decide (b.verdict x = .unresolved)

def knownOdd (branches : List Branch) (x : Int) : Bool :=
  branches.any (fun b => isOdd (b.verdict x))

def unresolved (branches : List Branch) (x : Int) : Bool :=
  branches.any (fun b => b.stuck x)

def literal (v : Nat → Int → Nat) (primes : List Nat) (x : Int) : Bool :=
  primes.all (fun p => v p x%2 == 0)

def Faithful (v : Nat → Int → Nat) (primes : List Nat) (branches : List Branch) : Prop :=
  ∀ b ∈ branches, b.prime ∈ primes ∧ Calibrated (v b.prime) b.depth b.root b.children

/-- Every odd prime valuation left by the optimistic filter must have a covering branch. -/
def CoversOdd (optimistic : List Int) (v : Nat → Int → Nat) (primes : List Nat)
    (branches : List Branch) : Prop :=
  ∀ x ∈ optimistic, ∀ p ∈ primes, v p x%2 = 1 →
    ∃ b ∈ branches, b.prime = p ∧ b.root.contains x

theorem literal_excludes_knownOdd {v : Nat → Int → Nat} {primes : List Nat} {branches : List Branch}
    (hf : Faithful v primes branches) {x : Int}
    (hPass : literal v primes x = true) : knownOdd branches x = false := by
  cases he : knownOdd branches x
  · rfl
  · obtain ⟨b,hb,hOdd⟩ := List.any_eq_true.mp he
    obtain ⟨hp,hv⟩ := hf b hb
    have hEven := beq_iff_eq.mp (List.all_eq_true.mp hPass b.prime hp)
    cases hV : b.verdict x with
    | outside => simp [hV,isOdd] at hOdd
    | unresolved => simp [hV,isOdd] at hOdd
    | exact d =>
      have hDepth := (verdict_correct hv (x := x)).2.1 d hV
      rw [hV,isOdd,beq_iff_eq] at hOdd
      omega

theorem failure_detected {v : Nat → Int → Nat} {primes : List Nat} {branches : List Branch}
    {optimistic : List Int} (hf : Faithful v primes branches)
    (hc : CoversOdd optimistic v primes branches) {x : Int} (hx : x ∈ optimistic)
    (hFail : literal v primes x = false) :
    knownOdd branches x = true ∨ unresolved branches x = true := by
  have hOdd : ∃ p ∈ primes, v p x%2 = 1 := by
    by_cases h : ∃ p ∈ primes, v p x%2 = 1
    · exact h
    · have hPass : literal v primes x = true := List.all_eq_true.mpr (fun p hp => by
        apply beq_iff_eq.mpr
        have hmod := Nat.mod_lt (v p x) (by decide : 0 < 2)
        have hn : v p x%2 ≠ 1 := fun he => h ⟨p,hp,he⟩
        omega)
      rw [hPass] at hFail
      contradiction
  obtain ⟨p,hp,hpOdd⟩ := hOdd
  obtain ⟨b,hb,hr,hRoot⟩ := hc x hx p hp hpOdd
  have hOK := verdict_correct (hf b hb).2 (x := x)
  cases hV : b.verdict x with
  | outside => exact ((hOK.1.mp hV) hRoot).elim
  | unresolved =>
    exact Or.inr (List.any_eq_true.mpr ⟨b,hb,decide_eq_true hV⟩)
  | exact d =>
    have hd := hOK.2.1 d hV
    have hOddD : d%2 = 1 := by rw [← hd,hr]; exact hpOdd
    exact Or.inl (List.any_eq_true.mpr ⟨b,hb,by simp [hV,isOdd,hOddD]⟩)

def oddUnion (optimistic : List Int) (bs : List Branch) : List Int :=
  optimistic.filter (knownOdd bs)

def withoutOdd (optimistic : List Int) (bs : List Branch) : List Int :=
  optimistic.filter (fun x => !knownOdd bs x)

def unresolvedUnion (optimistic : List Int) (bs : List Branch) : List Int :=
  optimistic.filter (unresolved bs)

def unresolvedOnly (optimistic : List Int) (bs : List Branch) : List Int :=
  unresolvedUnion (withoutOdd optimistic bs) bs

private theorem filter_mono_length {X : List Int} {p q : Int → Bool}
    (h : ∀ x ∈ X, p x = true → q x = true) :
    (X.filter p).length ≤ (X.filter q).length := by
  rw [← List.countP_eq_length_filter, ← List.countP_eq_length_filter]
  exact List.countP_mono_left h

private theorem partition_length {X : List Int} (p : Int → Bool) :
    X.length = (X.filter p).length + (X.filter (fun x => !p x)).length := by
  have h := List.length_eq_countP_add_countP (l := X) p
  have he : (fun x : Int => decide (¬ p x = true)) = (fun x => !p x) := by
    funext x
    cases p x <;> decide
  rw [he] at h
  simpa only [List.countP_eq_length_filter] using h

/-- The effective uncertainty excludes addresses already counted in the known odd union. -/
theorem literal_count_bounds {v : Nat → Int → Nat} {primes : List Nat} {bs : List Branch}
    {optimistic : List Int} (hf : Faithful v primes bs) (hc : CoversOdd optimistic v primes bs) :
    optimistic.length-(oddUnion optimistic bs).length-(unresolvedOnly optimistic bs).length ≤
      (optimistic.filter (literal v primes)).length ∧
    (optimistic.filter (literal v primes)).length ≤ optimistic.length-(oddUnion optimistic bs).length := by
  let clean := withoutOdd optimistic bs
  let safe := clean.filter (fun x => !unresolved bs x)
  have hKnown : optimistic.length = (oddUnion optimistic bs).length + clean.length :=
    partition_length (knownOdd bs)
  have hUnresolved : clean.length = (unresolvedOnly optimistic bs).length + safe.length :=
    partition_length (unresolved bs)
  have hUpper : (optimistic.filter (literal v primes)).length ≤ clean.length :=
    filter_mono_length (fun x _ hPass => by
      simp only [literal_excludes_knownOdd hf hPass, Bool.not_false])
  have hLower : safe.length ≤ (optimistic.filter (literal v primes)).length := by
    dsimp only [safe,clean,withoutOdd]
    rw [List.filter_filter]
    apply filter_mono_length
    intro x hx hh
    obtain ⟨hu,hk⟩ := Bool.and_eq_true_iff.mp hh
    cases hPass : literal v primes x
    · rcases failure_detected hf hc hx hPass with h | h
      · rw [h] at hk
        contradiction
      · rw [h] at hu
        contradiction
    · rfl
  omega

/-- An empty effective unresolved union makes the subtraction exact. -/
theorem exact_when_resolved {v : Nat → Int → Nat} {primes : List Nat} {bs : List Branch}
    {optimistic : List Int} (hf : Faithful v primes bs) (hc : CoversOdd optimistic v primes bs)
    (he : unresolvedOnly optimistic bs = []) :
    (optimistic.filter (literal v primes)).length = optimistic.length-(oddUnion optimistic bs).length := by
  have h := literal_count_bounds hf hc
  rw [he,List.length_nil,Nat.sub_zero] at h
  exact Nat.le_antisymm h.2 h.1

/-- A sound optimistic prefilter suffices to count literal passes in the original finite domain. -/
theorem literal_count_after_filter {v : Nat → Int → Nat} {primes : List Nat} {bs : List Branch}
    {domain : List Int} {optimisticTest : Int → Bool}
    (hf : Faithful v primes bs) (hc : CoversOdd (domain.filter optimisticTest) v primes bs)
    (hOpt : ∀ x ∈ domain, literal v primes x = true → optimisticTest x = true) :
    let optimistic := domain.filter optimisticTest
    optimistic.length-(oddUnion optimistic bs).length-(unresolvedOnly optimistic bs).length ≤
      (domain.filter (literal v primes)).length ∧
    (domain.filter (literal v primes)).length ≤ optimistic.length-(oddUnion optimistic bs).length := by
  have he : (domain.filter optimisticTest).filter (literal v primes) =
      domain.filter (literal v primes) := by
    rw [List.filter_filter]
    apply List.filter_congr
    intro x hx
    cases h : literal v primes x
    · rfl
    · rw [hOpt x hx h]
      rfl
  simpa only [he] using literal_count_bounds hf hc

private theorem filter_or_le (X : List Int) (p q : Int → Bool) :
    (X.filter (fun x => p x || q x)).length ≤ (X.filter p).length + (X.filter q).length := by
  induction X with
  | nil => exact Nat.le_refl _
  | cons x rest ih =>
    cases hp : p x <;> cases hq : q x <;>
      simp [hp,hq] <;> omega

/-- Overlap can only decrease the cardinality of the physical unresolved union. -/
theorem unresolved_union_le_sum (optimistic : List Int) (bs : List Branch) :
    (unresolvedUnion optimistic bs).length ≤
      (bs.map (fun b => (optimistic.filter b.stuck).length)).sum := by
  induction bs with
  | nil => simp [unresolvedUnion,unresolved]
  | cons b rest ih =>
    change (optimistic.filter (fun x => b.stuck x || unresolved rest x)).length ≤ _
    rw [List.map_cons,List.sum_cons]
    exact Nat.le_trans (filter_or_le optimistic b.stuck (unresolved rest))
      (Nat.add_le_add_left ih _)

private theorem unique_filter_count {X : List Int} {test : Int → Bool} (hn : X.Nodup)
    (h : ∀ x ∈ X.filter test, ∀ y ∈ X.filter test, x = y) : (X.filter test).length ≤ 1 := by
  have hnd := hn.sublist (List.filter_sublist (p := test))
  cases he : X.filter test with
  | nil => simp
  | cons x tail =>
    cases tail with
    | nil => simp
    | cons y rest =>
      have hx : x ∈ X.filter test := by rw [he]; simp
      have hy : y ∈ X.filter test := by rw [he]; simp
      have hxy := h x hx y hy
      rw [he, List.nodup_cons, hxy] at hnd
      exact (hnd.1 (by simp)).elim

/-- A terminal branch above the window diameter accounts for at most one list element. -/
theorem branch_unresolved_le_one {optimistic : List Int} {b : Branch} {L U : Int}
    (hn : optimistic.Nodup) (hWin : ∀ x ∈ optimistic, InWindow L U x)
    (hNest : Nested b.root b.children)
    (hCross : ∃ c ∈ b.root::b.children, U-L < c.period) :
    (optimistic.filter b.stuck).length ≤ 1 := by
  obtain ⟨c,hc,hWidth⟩ := hCross
  apply unique_filter_count hn
  intro x hx y hy
  have h₁ := List.mem_filter.mp hx
  have h₂ := List.mem_filter.mp hy
  exact crossed_unresolved_unique hNest hc hWidth (hWin x h₁.1) (hWin y h₂.1)
    (of_decide_eq_true h₁.2) (of_decide_eq_true h₂.2)

theorem unresolved_union_le_branches {optimistic : List Int} {bs : List Branch} {L U : Int}
    (hn : optimistic.Nodup) (hWin : ∀ x ∈ optimistic, InWindow L U x)
    (hCross : ∀ b ∈ bs, Nested b.root b.children ∧ ∃ c ∈ b.root::b.children, U-L < c.period) :
    (unresolvedUnion optimistic bs).length ≤ bs.length := by
  apply Nat.le_trans (unresolved_union_le_sum optimistic bs)
  induction bs with
  | nil => exact Nat.le_refl _
  | cons b rest ih =>
    have h := hCross b List.mem_cons_self
    have hb := branch_unresolved_le_one hn hWin h.1 h.2
    have ht := ih (fun c hc => hCross c (List.mem_cons_of_mem b hc))
    simp only [List.map_cons,List.sum_cons,List.length_cons]
    omega

/-- The effective uncertainty, including any overlap with the known odd union, obeys the same cap. -/
theorem unresolved_only_le_branches {optimistic : List Int} {bs : List Branch} {L U : Int}
    (hn : optimistic.Nodup) (hWin : ∀ x ∈ optimistic, InWindow L U x)
    (hCross : ∀ b ∈ bs, Nested b.root b.children ∧ ∃ c ∈ b.root::b.children, U-L < c.period) :
    (unresolvedOnly optimistic bs).length ≤ bs.length := by
  apply Nat.le_trans _ (unresolved_union_le_branches hn hWin hCross)
  exact ((List.filter_sublist (p := fun x => !knownOdd bs x) (l := optimistic)).filter
    (unresolved bs)).length_le

/-- A coarser lower bound can use a branch count before any unresolved union is materialized. -/
theorem literal_count_from_branch_budget {v : Nat → Int → Nat} {primes : List Nat}
    {optimistic : List Int} {bs : List Branch} {L U : Int}
    (hf : Faithful v primes bs) (hc : CoversOdd optimistic v primes bs)
    (hn : optimistic.Nodup) (hWin : ∀ x ∈ optimistic, InWindow L U x)
    (hCross : ∀ b ∈ bs, Nested b.root b.children ∧ ∃ c ∈ b.root::b.children, U-L < c.period) :
    optimistic.length-(oddUnion optimistic bs).length-bs.length ≤
      (optimistic.filter (literal v primes)).length ∧
    (optimistic.filter (literal v primes)).length ≤ optimistic.length-(oddUnion optimistic bs).length := by
  obtain ⟨hl,hu⟩ := literal_count_bounds hf hc
  have hb := unresolved_only_le_branches hn hWin hCross
  exact ⟨by omega,hu⟩

end NestedParity
