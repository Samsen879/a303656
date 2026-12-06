import ConditioningSelection

open ConditioningSelection

namespace FiniteRefinement

structure Atom where
  weight : Nat
  hit : Bool
  positive : 0 < weight
  deriving Repr

def rawMass (xs : List (Nat × Bool)) : Nat :=
  xs.foldr (fun x n => x.1+n) 0

def rawHits (xs : List (Nat × Bool)) : Nat :=
  xs.foldr (fun x n => (if x.2 then x.1 else 0)+n) 0

def atomMass (xs : List Atom) : Nat := xs.foldr (fun x n => x.weight+n) 0

def atomHits (xs : List Atom) : Nat :=
  xs.foldr (fun x n => (if x.hit then x.weight else 0)+n) 0

def positiveAtoms (xs : List (Nat × Bool)) : List Atom :=
  xs.filterMap (fun x => if h : 0 < x.1 then some ⟨x.1,x.2,h⟩ else none)

theorem positiveAtoms_exact (xs : List (Nat × Bool)) :
    atomMass (positiveAtoms xs) = rawMass xs ∧ atomHits (positiveAtoms xs) = rawHits xs := by
  induction xs with
  | nil => exact ⟨rfl,rfl⟩
  | cons x xs ih =>
    by_cases hp : 0 < x.1
    · have h : positiveAtoms (x::xs) = ⟨x.1,x.2,hp⟩ :: positiveAtoms xs := by
        simp [positiveAtoms, hp]
      rw [h]
      change x.1+atomMass (positiveAtoms xs) = x.1+rawMass xs ∧
        (if x.2 then x.1 else 0)+atomHits (positiveAtoms xs) =
          (if x.2 then x.1 else 0)+rawHits xs
      rw [ih.1, ih.2]
      exact ⟨rfl,rfl⟩
    · have h : positiveAtoms (x::xs) = positiveAtoms xs := by simp [positiveAtoms, hp]
      have hz : x.1 = 0 := by omega
      rw [h]
      change atomMass (positiveAtoms xs) = x.1+rawMass xs ∧
        atomHits (positiveAtoms xs) = (if x.2 then x.1 else 0)+rawHits xs
      rw [hz]
      simpa only [ite_self, Nat.zero_add] using ih

private theorem rawHits_le (xs : List (Nat × Bool)) : rawHits xs ≤ rawMass xs := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    change (if x.2 then x.1 else 0)+rawHits xs ≤ x.1+rawMass xs
    cases x.2 <;> simp <;> omega

theorem atomHits_le (xs : List Atom) : atomHits xs ≤ atomMass xs := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    change (if x.hit then x.weight else 0)+atomHits xs ≤ x.weight+atomMass xs
    cases x.hit <;> simp <;> omega

/-- A branch's exact identifying data, including its untouched reserve. -/
structure Answer where
  key : Nat
  num : Nat
  den : Nat
  reserve : Mass
  deriving Repr, DecidableEq

def Answer.score (a : Answer) : Rat := (a.num : Rat)/(a.den : Rat)

structure Job where
  key : Nat
  seen : Nat
  hits : Nat
  seenOk : hits ≤ seen
  pending : List Atom
  reserve : Mass
  deriving Repr

def seed (key : Nat) (seen pending : List (Nat × Bool)) (r : Mass) : Job :=
  ⟨key,rawMass seen,rawHits seen,rawHits_le seen,positiveAtoms pending,r⟩

def Job.answer (j : Job) : Answer :=
  ⟨j.key,j.hits+atomHits j.pending,j.seen+atomMass j.pending,j.reserve⟩

def Job.eligible (j : Job) : Bool := decide (0 < j.answer.den)

def Job.score (j : Job) : Rat := j.answer.score

def Job.box (j : Job) : Box :=
  ⟨⟨(j.hits : Rat), ((j.hits+atomMass j.pending : Nat) : Rat)⟩,
   ⟨(j.answer.den : Rat),(j.answer.den : Rat)⟩⟩

def Job.interval (j : Job) : Interval := j.box.score

theorem Job.interval_sound (j : Job) (eligible : j.eligible) :
    j.interval.Contains j.score := by
  have hpos : 0 < j.answer.den := of_decide_eq_true eligible
  have valid : j.box.Valid ⟨(j.answer.num : Rat),(j.answer.den : Rat)⟩ := by
    refine ⟨Rat.natCast_nonneg, ⟨Rat.natCast_le_natCast.mpr (Nat.le_add_right _ _), ?_⟩,
      Rat.natCast_pos.mpr hpos, ⟨Rat.le_refl,Rat.le_refl⟩⟩
    exact Rat.natCast_le_natCast.mpr (Nat.add_le_add_left (atomHits_le _) _)
  exact Box.score_sound valid

theorem Job.exact_of_empty (j : Job) (h : j.pending = []) :
    j.interval = ⟨j.score,j.score⟩ := by
  simp [Job.interval, Job.box, Box.score, Job.score, Answer.score, Job.answer, h, atomHits, atomMass]

theorem Job.zero_ineligible (j : Job) (h : j.answer.den = 0) : j.eligible = false := by
  simp [Job.eligible, h]

theorem Job.zero_unresolved (j : Job) (h : j.answer.den = 0) : atomMass j.pending = 0 := by
  change j.seen+atomMass j.pending = 0 at h
  omega

def unresolved (jobs : List Job) : Nat :=
  jobs.foldr (fun j n => atomMass j.pending+n) 0

def keep (jobs : List Job) (j : Job) : Bool :=
  j.eligible && jobs.all (fun other => !other.eligible || decide (other.interval.lo ≤ j.interval.hi))

def prune (jobs : List Job) : List Job := jobs.filter (keep jobs)
def lost (jobs : List Job) : Nat := unresolved (jobs.filter (fun j => !(keep jobs j)))

theorem pruneSpec (jobs : List Job) (j : Job) :
    j ∈ prune jobs ↔ j ∈ jobs ∧ j.eligible ∧
      ∀ c ∈ jobs, c.eligible → c.interval.lo ≤ j.interval.hi := by
  simp only [prune, List.mem_filter, keep, Bool.and_eq_true, List.all_eq_true,
    Bool.or_eq_true, Bool.not_eq_true', decide_eq_true_eq]
  constructor
  · rintro ⟨mem, hel, hall⟩
    refine ⟨mem, hel, fun c hc ce => ?_⟩
    rcases hall c hc with hf | ho
    · rw [ce] at hf
      contradiction
    · exact ho
  · rintro ⟨mem, hel, hall⟩
    refine ⟨mem, hel, fun c hc => ?_⟩
    cases he : c.eligible
    · exact Or.inl rfl
    · exact Or.inr (hall c hc he)

/-- Strict upper-versus-lower pruning is valid for every assignment
consistent with the intervals, independently of the actual hit data. -/
theorem prunePossibleMax (jobs : List Job) (j : Job) (values : Job → Rat)
    (mem : j ∈ jobs) (eligible : j.eligible)
    (enclosed : ∀ a ∈ jobs, a.eligible → a.interval.Contains (values a))
    (maximal : ∀ a ∈ jobs, a.eligible → values a ≤ values j) :
    j ∈ prune jobs := by
  apply (pruneSpec jobs j).mpr
  exact ⟨mem, eligible, fun a ha ea =>
    Rat.le_trans (enclosed a ha ea).1 (Rat.le_trans (maximal a ha ea) (enclosed j mem eligible).2)⟩

theorem tiesCannotSeparate (a b : Job) (ha : a.eligible) (hb : b.eligible)
    (tie : a.score = b.score) :
    ¬ a.interval.hi < b.interval.lo ∧ ¬ b.interval.hi < a.interval.lo := by
  have av := a.interval_sound ha
  have bv := b.interval_sound hb
  rw [tie] at av
  exact ⟨Rat.not_lt.mpr (Rat.le_trans bv.1 av.2), Rat.not_lt.mpr (Rat.le_trans av.1 bv.2)⟩

theorem retainedOverlap (jobs : List Job) (a b : Job) (ha : a ∈ prune jobs) (hb : b ∈ prune jobs) :
    a.interval.overlap b.interval = true := by
  have h₁ := (pruneSpec _ _).mp ha
  have h₂ := (pruneSpec _ _).mp hb
  exact (Interval.overlap_iff _ _).mpr ⟨h₂.2.2 a h₁.1 h₁.2.1,h₁.2.2 b h₂.1 h₂.2.1⟩

private theorem filterMass (jobs : List Job) (test : Job → Bool) :
    unresolved jobs = unresolved (jobs.filter test) + unresolved (jobs.filter (fun j => !(test j))) := by
  induction jobs with
  | nil => rfl
  | cons x xs ih =>
    cases h : test x <;> simp [unresolved, h, Nat.add_assoc] at * <;> omega

theorem pruneMass (jobs : List Job) : unresolved jobs = unresolved (prune jobs) + lost jobs :=
  filterMass jobs (keep jobs)

def Job.see (j : Job) (a : Atom) (rest : List Atom) : Job :=
  ⟨j.key,j.seen+a.weight,j.hits+(if a.hit then a.weight else 0),
    Nat.add_le_add j.seenOk (by split <;> omega),rest,j.reserve⟩

theorem see_answer (j : Job) (a : Atom) (rest : List Atom) (head : j.pending = a::rest) :
    (j.see a rest).answer = j.answer := by
  simp [Job.see, Job.answer, head, atomMass, atomHits, Nat.add_assoc]

/-- A reveal narrows the interval on both sides while keeping the same denominator. -/
theorem see_nested (j : Job) (a : Atom) (rest : List Atom)
    (head : j.pending = a :: rest) (eligible : j.eligible) :
    j.interval.lo ≤ (j.see a rest).interval.lo ∧
      (j.see a rest).interval.hi ≤ j.interval.hi := by
  have den : (j.see a rest).answer.den = j.answer.den :=
    congrArg Answer.den (see_answer j a rest head)
  have hp : 0 < (j.answer.den : Rat) :=
    Rat.natCast_pos.mpr (of_decide_eq_true eligible)
  let hit := if a.hit then a.weight else 0
  have hh : hit ≤ a.weight := by dsimp [hit]; split <;> omega
  have h₁ : j.hits ≤ j.hits + hit := Nat.le_add_right _ _
  have h₂ : (j.hits + hit) + atomMass rest ≤ j.hits + atomMass j.pending := by
    rw [head]
    change (j.hits + hit) + atomMass rest ≤ j.hits + (a.weight + atomMass rest)
    omega
  change (j.hits : Rat)/(j.answer.den : Rat) ≤
      ((j.hits + hit : Nat) : Rat)/((j.see a rest).answer.den : Rat) ∧
    (((j.hits + hit) + atomMass rest : Nat) : Rat)/((j.see a rest).answer.den : Rat) ≤
      ((j.hits + atomMass j.pending : Nat) : Rat)/(j.answer.den : Rat)
  rw [den]
  simp only [Rat.div_def]
  exact ⟨Rat.mul_le_mul_of_nonneg_right (Rat.natCast_le_natCast.mpr h₁)
      (Rat.le_of_lt (Rat.inv_pos.mpr hp)),
    Rat.mul_le_mul_of_nonneg_right (Rat.natCast_le_natCast.mpr h₂)
      (Rat.le_of_lt (Rat.inv_pos.mpr hp))⟩

structure Update where
  after : List Job
  spent : Nat

/-- Refine the first unresolved contender. All retained branches overlap. -/
def revealFirst : List Job → Option Update
  | [] => none
  | j::js =>
    match j.pending with
    | a::rest => some ⟨j.see a rest :: js,a.weight⟩
    | [] => (revealFirst js).map (fun u => ⟨j::u.after,u.spent⟩)

theorem revealFacts {jobs : List Job} {u : Update} (h : revealFirst jobs = some u) :
    0 < u.spent ∧ unresolved jobs = unresolved u.after + u.spent ∧
      u.after.map Job.answer = jobs.map Job.answer := by
  induction jobs generalizing u with
  | nil => simp [revealFirst] at h
  | cons j js ih =>
    cases head : j.pending with
    | nil =>
      cases tail : revealFirst js with
      | none => simp [revealFirst, head, tail] at h
      | some v =>
        simp only [revealFirst, head, tail, Option.map_some, Option.some.injEq] at h
        subst u
        obtain ⟨hp, hm, ha⟩ := ih tail
        exact ⟨hp, by simpa [unresolved, head, atomMass] using hm, by simp only [List.map_cons, ha]⟩
    | cons a rest =>
      simp only [revealFirst, head, Option.some.injEq] at h
      subst u
      refine ⟨a.positive, ?_, ?_⟩
      · simp [unresolved, head, atomMass, Job.see]
        omega
      · simp only [List.map_cons, see_answer j a rest head]

/-- A successful reveal updates an actual pending atom in the retained list. -/
theorem revealSource {jobs : List Job} {u : Update} (h : revealFirst jobs = some u) :
    ∃ j ∈ jobs, ∃ a rest, j.pending = a :: rest ∧
      j.see a rest ∈ u.after ∧ u.spent = a.weight := by
  induction jobs generalizing u with
  | nil => simp [revealFirst] at h
  | cons j js ih =>
    cases head : j.pending with
    | nil =>
      cases tail : revealFirst js with
      | none => simp [revealFirst, head, tail] at h
      | some v =>
        simp only [revealFirst, head, tail, Option.map_some, Option.some.injEq] at h
        subst u
        obtain ⟨k,hk,a,rest,hs,hm,hw⟩ := ih tail
        exact ⟨k,List.mem_cons_of_mem _ hk,a,rest,hs,List.mem_cons_of_mem _ hm,hw⟩
    | cons a rest =>
      simp only [revealFirst, head, Option.some.injEq] at h
      subst u
      exact ⟨j,List.mem_cons_self,a,rest,head,List.mem_cons_self,rfl⟩

theorem stepChoosesOverlap {jobs : List Job} {u : Update}
    (h : revealFirst (prune jobs) = some u) :
    ∃ j ∈ prune jobs, ∃ a rest, j.pending = a :: rest ∧ j.see a rest ∈ u.after ∧
      (∀ rival ∈ prune jobs, j.interval.overlap rival.interval = true) ∧
      j.interval.lo ≤ (j.see a rest).interval.lo ∧
      (j.see a rest).interval.hi ≤ j.interval.hi := by
  obtain ⟨j,hj,a,rest,hs,hm,_⟩ := revealSource h
  exact ⟨j,hj,a,rest,hs,hm,fun r hr => retainedOverlap jobs j r hj hr,
    see_nested j a rest hs ((pruneSpec jobs j).mp hj).2.1⟩

theorem noRevealPending {jobs : List Job} (h : revealFirst jobs = none) :
    ∀ j ∈ jobs, j.pending = [] := by
  induction jobs with
  | nil => simp
  | cons a tail ih =>
    cases ha : a.pending with
    | cons x xs => simp [revealFirst, ha] at h
    | nil =>
      have ht : revealFirst tail = none := by
        cases hr : revealFirst tail with
        | none => rfl
        | some v => simp [revealFirst, ha, hr] at h
      intro j hj
      rcases List.mem_cons.mp hj with rfl | hj
      · exact ha
      · exact ih ht j hj

theorem unresolvedZero (jobs : List Job) (h : ∀ j ∈ jobs, j.pending = []) :
    unresolved jobs = 0 := by
  induction jobs with
  | nil => rfl
  | cons j js ih =>
    have hj := h j List.mem_cons_self
    have ht := ih (fun a ha => h a (List.mem_cons_of_mem _ ha))
    simp [unresolved, hj, atomMass] at *
    exact ht

theorem stepProgress {jobs : List Job} {u : Update} (h : revealFirst (prune jobs) = some u) :
    0 < u.spent ∧ unresolved jobs = unresolved u.after + u.spent + lost jobs ∧
      unresolved u.after < unresolved jobs := by
  have ⟨hp, hm, _⟩ := revealFacts h
  have balance := pruneMass jobs
  exact ⟨hp, balance.trans (congrArg (· + lost jobs) hm), by omega⟩

end FiniteRefinement
