import ConditionalTree

open ConditionalBounds

namespace ConditioningSelection

structure Interval where
  lo : Rat
  hi : Rat
  deriving Repr, DecidableEq

def Interval.Contains (i : Interval) (x : Rat) : Prop := i.lo ≤ x ∧ x ≤ i.hi

def Interval.overlap (a b : Interval) : Bool := decide (a.lo ≤ b.hi ∧ b.lo ≤ a.hi)

theorem Interval.overlap_iff (a b : Interval) :
    a.overlap b = true ↔ a.lo ≤ b.hi ∧ b.lo ≤ a.hi := by
  simp only [Interval.overlap, decide_eq_true_eq]

structure Mass where
  num : Rat
  den : Rat
  deriving Repr, DecidableEq

def masses (M : Model α) (B : Branch α) : Mass :=
  ⟨M.mass B.survives, M.mass B.eligible⟩

def Mass.plus (a b : Mass) : Mass := ⟨a.num+b.num, a.den+b.den⟩

def reserve (M : Model α) (parent : Branch α) (pick : α → Bool) : Mass :=
  masses M (restrict parent (fun a => !(pick a)))

theorem preserveIneligible (M : Model α) (parent : Branch α) (pick : α → Bool) :
    (masses M (restrict parent pick)).plus (reserve M parent pick) = masses M parent := by
  change Mass.mk (M.mass (restrict parent pick).survives +
      M.mass (restrict parent (fun a => !(pick a))).survives)
    (M.mass (restrict parent pick).eligible + M.mass (restrict parent (fun a => !(pick a))).eligible) =
      Mass.mk (M.mass parent.survives) (M.mass parent.eligible)
  rw [← splitSurviving M parent pick, ← splitEligible M parent pick]

theorem nestedPreservesIneligible (M : Model α) (parent : Branch α) (pick split : α → Bool) :
    ((masses M (restrict (restrict parent pick) split)).plus
      (reserve M (restrict parent pick) split)).plus (reserve M parent pick) = masses M parent := by
  rw [preserveIneligible M (restrict parent pick) split, preserveIneligible M parent pick]

theorem massNonnegative (M : Model α) (hn : M.Nonnegative) (test : α → Bool) :
    0 ≤ M.mass test := by
  cases M with
  | mk atoms w =>
    induction atoms with
    | nil => exact Rat.le_refl
    | cons a as ih =>
      have hwa := hn a (List.mem_cons_self)
      have ht : (Model.mk as w).Nonnegative := fun b hb => hn b (List.mem_cons_of_mem _ hb)
      change 0 ≤ (if test a then w a else 0) + (Model.mk as w).mass test
      apply Rat.add_nonneg _ (ih ht)
      split
      · exact hwa
      · exact Rat.le_refl

structure Box where
  num : Interval
  den : Interval
  deriving Repr, DecidableEq

def Box.Valid (b : Box) (m : Mass) : Prop :=
  0 ≤ b.num.lo ∧ b.num.Contains m.num ∧ 0 < b.den.lo ∧ b.den.Contains m.den

instance (b : Box) (m : Mass) : Decidable (b.Valid m) := by
  unfold Box.Valid Interval.Contains
  infer_instance

def Box.score (b : Box) : Interval := ⟨b.num.lo/b.den.hi, b.num.hi/b.den.lo⟩

private theorem ltThenLe {x y z : Rat} (a : x < y) (b : y ≤ z) : x < z :=
  Rat.not_le.mp (fun h => (Rat.not_le.mpr a) (Rat.le_trans b h))

private theorem leThenLt {x y z : Rat} (a : x ≤ y) (b : y < z) : x < z :=
  Rat.not_le.mp (fun h => (Rat.not_le.mpr b) (Rat.le_trans h a))

private theorem leDiv {x y z : Rat} (hz : 0 < z) : x ≤ y/z ↔ x*z ≤ y := by
  rw [← Rat.not_lt, Rat.div_lt_iff hz, Rat.not_lt]

private theorem divLe {x y z : Rat} (hy : 0 < y) : x/y ≤ z ↔ x ≤ z*y := by
  rw [← Rat.not_lt, Rat.lt_div_iff hy, Rat.not_lt]

private theorem divNonnegative {x y : Rat} (hx : 0 ≤ x) (hy : 0 < y) : 0 ≤ x/y := by
  rw [Rat.div_def]
  exact Rat.mul_nonneg hx (Rat.le_of_lt (Rat.inv_pos.mpr hy))

theorem Box.ordered {b : Box} {m : Mass} (h : b.Valid m) :
    b.num.lo ≤ b.num.hi ∧ 0 < b.den.lo ∧ b.den.lo ≤ b.den.hi :=
  ⟨Rat.le_trans h.2.1.1 h.2.1.2, h.2.2.1, Rat.le_trans h.2.2.2.1 h.2.2.2.2⟩

/-- The ratio's lower endpoint uses the upper denominator and vice versa. -/
theorem Box.score_sound {b : Box} {m : Mass} (h : b.Valid m) :
    b.score.Contains (m.num/m.den) := by
  obtain ⟨h0, ⟨hnl,hnu⟩, hdp, ⟨hdl,hdu⟩⟩ := h
  have hm := ltThenLe hdp hdl
  have hdu0 := ltThenLe hm hdu
  have hnu0 := Rat.le_trans (Rat.le_trans h0 hnl) hnu
  constructor
  · apply (leDiv hm).mpr
    have step := Rat.mul_le_mul_of_nonneg_left hdu (divNonnegative h0 hdu0)
    rw [Rat.div_mul_cancel (Rat.ne_of_gt hdu0)] at step
    exact Rat.le_trans step hnl
  · apply (divLe hm).mpr
    have step := Rat.mul_le_mul_of_nonneg_left hdl (divNonnegative hnu0 hdp)
    rw [Rat.div_mul_cancel (Rat.ne_of_gt hdp)] at step
    exact Rat.le_trans hnu step

theorem Box.score_ordered {b : Box} {m : Mass} (h : b.Valid m) : b.score.lo ≤ b.score.hi :=
  Rat.le_trans (Box.score_sound h).1 (Box.score_sound h).2

def Interval.shift (i : Interval) (x : Rat) : Interval := ⟨i.lo+x,i.hi+x⟩

theorem Interval.shiftContains {i : Interval} {x : Rat} (h : i.Contains x) (r : Rat) :
    (i.shift r).Contains (x+r) :=
  ⟨(Rat.add_le_add_right).mpr h.1,(Rat.add_le_add_right).mpr h.2⟩

def Box.withReserve (b : Box) (m : Mass) : Box := ⟨b.num.shift m.num,b.den.shift m.den⟩

theorem Box.withReserve_valid {b : Box} {m r : Mass}
    (h : b.Valid m) (nr : 0 ≤ r.num) (dr : 0 ≤ r.den) : (b.withReserve r).Valid (m.plus r) := by
  have incl : b.den.lo ≤ b.den.lo+r.den := by
    simpa only [Rat.add_zero] using (Rat.add_le_add_left (c := b.den.lo)).mpr dr
  exact ⟨Rat.add_nonneg h.1 nr, Interval.shiftContains h.2.1 r.num,
    ltThenLe h.2.2.1 incl, Interval.shiftContains h.2.2.2 r.den⟩

private def larger (a b : Rat) : Rat := if a≤b then b else a
private def smaller (a b : Rat) : Rat := if a≤b then a else b

def Interval.meet (a b : Interval) : Interval := ⟨larger a.lo b.lo,smaller a.hi b.hi⟩

theorem Interval.meet_contains {a b : Interval} {x : Rat}
    (h₁ : a.Contains x) (h₂ : b.Contains x) : (a.meet b).Contains x := by
  constructor
  · change larger a.lo b.lo ≤ x
    unfold larger
    split
    · exact h₂.1
    · exact h₁.1
  · change x ≤ smaller a.hi b.hi
    unfold smaller
    split
    · exact h₁.2
    · exact h₂.2

def Box.meet (a b : Box) : Box := ⟨a.num.meet b.num,a.den.meet b.den⟩

theorem Box.meet_valid {a b : Box} {m : Mass} (ha : a.Valid m) (hb : b.Valid m) :
    (a.meet b).Valid m := by
  refine ⟨?_, Interval.meet_contains ha.2.1 hb.2.1, ?_, Interval.meet_contains ha.2.2.2 hb.2.2.2⟩
  · change 0 ≤ larger a.num.lo b.num.lo
    unfold larger
    split
    · exact hb.1
    · exact ha.1
  · change 0 < larger a.den.lo b.den.lo
    unfold larger
    split
    · exact hb.2.2.1
    · exact ha.2.2.1

/-- Refine on the eligible part and carry the exact ineligible numerator
and denominator without any reallocation. -/
theorem refineKeepingIneligible (M : Model α) (B : Branch α) (pick : α → Bool)
    (nonnegative : M.Nonnegative) (old new : Box)
    (old_ok : old.Valid (masses M (restrict B pick)))
    (new_ok : new.Valid (masses M (restrict B pick))) :
    (old.meet new).Valid (masses M (restrict B pick)) ∧
      ((old.meet new).withReserve (reserve M B pick)).Valid (masses M B) := by
  have h := Box.meet_valid old_ok new_ok
  refine ⟨h, ?_⟩
  rw [← preserveIneligible M B pick]
  exact Box.withReserve_valid h (massNonnegative M nonnegative _) (massNonnegative M nonnegative _)

structure Proposal (α : Type u) where
  key : Nat
  pick : α → Bool
  box : Box

def Proposal.Valid (p : Proposal α) (M : Model α) (parent : Branch α) : Prop :=
  p.box.Valid (masses M (restrict parent p.pick))

instance (p : Proposal α) (M : Model α) (B : Branch α) : Decidable (p.Valid M B) := by
  unfold Proposal.Valid
  infer_instance

inductive Decision (α : Type u) where
  | separated
  | refine (next : Proposal α) (ineligible : Mass)

def ready (M : Model α) (parent : Branch α) (anchor : Proposal α) (rivals : List (Proposal α)) : Bool :=
  M.checkNonnegative && decide ((anchor.key :: rivals.map Proposal.key).Nodup) &&
  decide (anchor.Valid M parent) && rivals.all (fun p => decide (p.Valid M parent)) &&
  rivals.all (fun p => decide (p.box.score.lo ≤ anchor.box.score.lo))

theorem ready_iff (M : Model α) (parent : Branch α) (anchor : Proposal α) (rivals : List (Proposal α)) :
    ready M parent anchor rivals = true ↔
      M.Nonnegative ∧ (anchor.key :: rivals.map Proposal.key).Nodup ∧ anchor.Valid M parent ∧
      (∀ p ∈ rivals, p.Valid M parent) ∧ (∀ p ∈ rivals, p.box.score.lo ≤ anchor.box.score.lo) := by
  simp only [ready, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    Model.checkNonnegative_iff, and_assoc]

/-- Use a checked readiness proof without rerunning the validation. The
proof is erased and only the selected branch's reserve is computed. -/
def certifiedPlan (M : Model α) (parent : Branch α) (anchor : Proposal α)
    (rivals : List (Proposal α)) (_ : ready M parent anchor rivals = true) : Decision α :=
  match rivals.find? (fun p => anchor.box.score.overlap p.box.score) with
  | some next => .refine next (reserve M parent next.pick)
  | none => .separated

/-- The anchor must have a greatest certified lower endpoint. Refine the first
overlapping rival in caller-supplied order, or report strict separation. -/
def plan (M : Model α) (parent : Branch α) (anchor : Proposal α)
    (rivals : List (Proposal α)) : Option (Decision α) :=
  if h : ready M parent anchor rivals = true then
    some (certifiedPlan M parent anchor rivals h)
  else none

theorem plan_eq_certified (M : Model α) (parent : Branch α) (anchor : Proposal α)
    (rivals : List (Proposal α)) (h : ready M parent anchor rivals = true) :
    plan M parent anchor rivals = some (certifiedPlan M parent anchor rivals h) := by
  simp [plan, h]

theorem plan_refine_sound (M : Model α) (parent : Branch α) (anchor : Proposal α)
    (rivals : List (Proposal α)) (next : Proposal α) (carried : Mass)
    (h : plan M parent anchor rivals = some (.refine next carried)) :
    next ∈ rivals ∧
    (∃ before after, rivals = before ++ next :: after ∧
      ∀ p ∈ before, !(anchor.box.score.overlap p.box.score)) ∧
    anchor.box.score.Contains (conditional M (restrict parent anchor.pick)) ∧
    next.box.score.Contains (conditional M (restrict parent next.pick)) ∧
    anchor.box.score.Contains anchor.box.score.lo ∧
    next.box.score.Contains anchor.box.score.lo ∧
    carried = reserve M parent next.pick ∧
    (masses M (restrict parent next.pick)).plus carried = masses M parent := by
  by_cases hd : ready M parent anchor rivals = true
  · cases hf : rivals.find? (fun p => anchor.box.score.overlap p.box.score) with
    | none => simp [plan, hd, certifiedPlan, hf] at h
    | some found =>
      simp only [plan, dif_pos hd, certifiedPlan, hf, Option.some.injEq, Decision.refine.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      obtain ⟨_, _, av, rv, best⟩ := (ready_iff _ _ _ _).mp hd
      have mem := List.mem_of_find?_eq_some hf
      have overlap := List.find?_some (p := fun p : Proposal α => anchor.box.score.overlap p.box.score)
        (a := found) hf
      have shared := (Interval.overlap_iff _ _).mp overlap
      have first := (List.find?_eq_some_iff_append).mp hf
      exact ⟨mem, first.2, Box.score_sound av, Box.score_sound (rv _ mem),
        ⟨Rat.le_refl, Box.score_ordered av⟩, ⟨best _ mem, shared.1⟩,
        rfl, preserveIneligible M parent _⟩
  · simp [plan, hd] at h

theorem plan_separated_sound (M : Model α) (parent : Branch α) (anchor : Proposal α)
    (rivals : List (Proposal α)) (h : plan M parent anchor rivals = some .separated) :
    ∀ p ∈ rivals, conditional M (restrict parent p.pick) < conditional M (restrict parent anchor.pick) := by
  intro p hp
  by_cases hd : ready M parent anchor rivals = true
  · cases hf : rivals.find? (fun p => anchor.box.score.overlap p.box.score) with
    | some found => simp [plan, hd, certifiedPlan, hf] at h
    | none =>
      obtain ⟨_, _, av, rv, best⟩ := (ready_iff _ _ _ _).mp hd
      have miss := List.find?_eq_none.mp hf p hp
      have hlt : p.box.score.hi < anchor.box.score.lo := by
        apply Rat.not_le.mp
        intro hle
        exact miss ((Interval.overlap_iff _ _).mpr
          ⟨hle, Rat.le_trans (best p hp) (Box.score_ordered av)⟩)
      exact ltThenLe (leThenLt (Box.score_sound (rv p hp)).2 hlt) (Box.score_sound av).1
  · simp [plan, hd] at h

end ConditioningSelection
