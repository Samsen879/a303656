import RefinementState

open ConditioningSelection

namespace FiniteRefinement

def IsMax (j : Job) (jobs : List Job) : Prop :=
  j ∈ jobs ∧ j.eligible ∧ ∀ a ∈ jobs, a.eligible → a.score ≤ j.score

theorem maxSurvivesPrune {j : Job} {jobs : List Job} (h : IsMax j jobs) :
    IsMax j (prune jobs) := by
  have mem := prunePossibleMax jobs j Job.score h.1 h.2.1
    (fun a _ eligible => a.interval_sound eligible) h.2.2
  exact ⟨mem,h.2.1,fun a ha ea => h.2.2 a ((pruneSpec _ _).mp ha).1 ea⟩

private theorem answerTransfer {xs ys : List Job} (same : xs.map Job.answer = ys.map Job.answer)
    {x : Job} (mem : x ∈ xs) : ∃ y ∈ ys, y.answer = x.answer := by
  have h : x.answer ∈ xs.map Job.answer := List.mem_map.mpr ⟨x,mem,rfl⟩
  rw [same] at h
  exact List.mem_map.mp h

private theorem eligibleByAnswer {a b : Job} (eq : a.answer = b.answer) :
    a.eligible = b.eligible := by
  unfold Job.eligible
  rw [eq]

private theorem scoreByAnswer {a b : Job} (eq : a.answer = b.answer) : a.score = b.score :=
  congrArg Answer.score eq

private theorem moveMax {xs ys : List Job} (same : xs.map Job.answer = ys.map Job.answer)
    {x : Job} (maximal : IsMax x xs) : ∃ y, IsMax y ys ∧ y.answer = x.answer := by
  obtain ⟨y,hy,eq⟩ := answerTransfer same maximal.1
  refine ⟨y,⟨hy,?_,?_⟩,eq⟩
  · rw [eligibleByAnswer eq]
    exact maximal.2.1
  · intro t ht te
    obtain ⟨s,hs,es⟩ := answerTransfer same.symm ht
    have he : s.eligible := by rw [eligibleByAnswer es]; exact te
    have bound := maximal.2.2 s hs he
    rwa [scoreByAnswer es, ← scoreByAnswer eq] at bound

structure Report where
  remaining : List Job
  reveals : Nat
  spent : Nat
  discarded : Nat
  deriving Repr

def finish (jobs : List Job) : Report := ⟨prune jobs,0,0,lost jobs⟩

def continueAfter (jobs : List Job) (u : Update) (r : Report) : Report :=
  ⟨r.remaining,r.reveals+1,r.spent+u.spent,r.discarded+lost jobs⟩

/-- The recursion budget is measured in mass quanta, not iterations guessed by a caller. -/
def runBudget : Nat → List Job → Report
  | 0,jobs => finish jobs
  | n+1,jobs =>
    match revealFirst (prune jobs) with
    | none => finish jobs
    | some u => continueAfter jobs u (runBudget n u.after)

def run (jobs : List Job) : Report := runBudget (unresolved jobs) jobs

structure Complete (jobs : List Job) (r : Report) : Prop where
  balance : unresolved jobs = r.spent+r.discarded
  revealBound : r.reveals ≤ r.spent
  exactRows : ∀ j ∈ r.remaining, j.eligible ∧ j.pending = []
  origins : ∀ j ∈ r.remaining, ∃ initial ∈ jobs, j.answer = initial.answer
  maxSurvives : ∀ j, IsMax j jobs → ∃ final ∈ r.remaining, final.answer = j.answer
  equalScores : ∀ a ∈ r.remaining, ∀ b ∈ r.remaining, a.score = b.score

private theorem finishComplete (jobs : List Job) (h : revealFirst (prune jobs) = none) :
    Complete jobs (finish jobs) := by
  have pending := noRevealPending h
  refine ⟨?_,Nat.le_refl _,?_,?_,?_,?_⟩
  · have balance := pruneMass jobs
    rw [unresolvedZero _ pending, Nat.zero_add] at balance
    simpa [finish] using balance
  · intro j hj
    exact ⟨((pruneSpec _ _).mp hj).2.1,pending j hj⟩
  · intro j hj
    exact ⟨j,((pruneSpec _ _).mp hj).1,rfl⟩
  · intro j hj
    exact ⟨j,(maxSurvivesPrune hj).1,rfl⟩
  · intro a ha b hb
    have both := (Interval.overlap_iff _ _).mp (retainedOverlap jobs a b ha hb)
    rw [Job.exact_of_empty a (pending a ha), Job.exact_of_empty b (pending b hb)] at both
    exact Rat.le_antisymm both.1 both.2

private theorem continueComplete {jobs : List Job} {u : Update} {r : Report}
    (h : revealFirst (prune jobs) = some u) (next : Complete u.after r) :
    Complete jobs (continueAfter jobs u r) := by
  obtain ⟨positive,hbalance,_⟩ := stepProgress h
  have same := (revealFacts h).2.2
  have childBalance := next.balance
  have childBound := next.revealBound
  refine ⟨?_,?_,next.exactRows,?_,?_,next.equalScores⟩
  · change unresolved jobs = r.spent+u.spent+(r.discarded+lost jobs)
    omega
  · change r.reveals+1 ≤ r.spent+u.spent
    omega
  · intro j hj
    obtain ⟨a,ha,eq⟩ := next.origins j hj
    obtain ⟨b,hb,eb⟩ := answerTransfer same ha
    exact ⟨b,((pruneSpec _ _).mp hb).1,eq.trans eb.symm⟩
  · intro j hj
    obtain ⟨middle,hm,em⟩ := moveMax same.symm (maxSurvivesPrune hj)
    obtain ⟨final,hf,ef⟩ := next.maxSurvives middle hm
    exact ⟨final,hf,ef.trans em⟩

theorem runBudgetComplete (fuel : Nat) (jobs : List Job) (enough : unresolved jobs ≤ fuel) :
    Complete jobs (runBudget fuel jobs) := by
  induction fuel generalizing jobs with
  | zero =>
    have hn : revealFirst (prune jobs) = none := by
      cases h : revealFirst (prune jobs) with
      | none => rfl
      | some u =>
        have ht := (stepProgress h).2.2
        omega
    exact finishComplete jobs hn
  | succ fuel ih =>
    cases h : revealFirst (prune jobs) with
    | none => simpa only [runBudget, h] using finishComplete jobs h
    | some u =>
      have smaller := (stepProgress h).2.2
      have hr := ih u.after (by omega)
      simpa only [runBudget, h] using continueComplete h hr

theorem runComplete (jobs : List Job) : Complete jobs (run jobs) :=
  runBudgetComplete _ _ (Nat.le_refl _)

theorem refinementCountBound (jobs : List Job) :
    (run jobs).reveals ≤ unresolved jobs := by
  have h := (runComplete jobs).balance
  have hs := (runComplete jobs).revealBound
  omega

theorem exactMaximizersRetained (jobs : List Job) (j : Job) (hj : IsMax j jobs) :
    ∃ r ∈ (run jobs).remaining, r.answer = j.answer :=
  (runComplete jobs).maxSurvives _ hj

private theorem maximumExists (jobs : List Job) (someEligible : ∃ j ∈ jobs, j.eligible) :
    ∃ j, IsMax j jobs := by
  induction jobs with
  | nil => simp at someEligible
  | cons a tail ih =>
    by_cases ht : ∃ j ∈ tail, j.eligible
    · obtain ⟨b,hb⟩ := ih ht
      obtain ⟨bmem,bel,best⟩ := hb
      by_cases ha : a.eligible = true
      · rcases (Rat.le_total : b.score ≤ a.score ∨ a.score ≤ b.score) with hba | hab
        · refine ⟨a,List.mem_cons_self,ha,?_⟩
          intro t ht te
          rcases List.mem_cons.mp ht with rfl | hm
          · exact Rat.le_refl
          · exact Rat.le_trans (best t hm te) hba
        · refine ⟨b,List.mem_cons_of_mem _ bmem,bel,?_⟩
          intro t ht te
          rcases List.mem_cons.mp ht with rfl | hm
          · exact hab
          · exact best t hm te
      · refine ⟨b,List.mem_cons_of_mem _ bmem,bel,?_⟩
        intro t ht te
        rcases List.mem_cons.mp ht with rfl | hm
        · exact False.elim (ha te)
        · exact best t hm te
    · obtain ⟨j,hj,je⟩ := someEligible
      rcases List.mem_cons.mp hj with rfl | htail
      · refine ⟨j,List.mem_cons_self,je,?_⟩
        intro y hy ye
        rcases List.mem_cons.mp hy with rfl | hrest
        · exact Rat.le_refl
        · exact False.elim (ht ⟨y,hrest,ye⟩)
      · exact False.elim (ht ⟨j,htail,je⟩)

theorem returnedScoresMaximal (jobs : List Job) (j : Job) (mem : j ∈ (run jobs).remaining) :
    ∀ a ∈ jobs, a.eligible → a.score ≤ j.score := by
  intro a ha ae
  obtain ⟨best,hbest⟩ := maximumExists jobs ⟨a,ha,ae⟩
  obtain ⟨out,hout,eq⟩ := exactMaximizersRetained jobs best hbest
  have he := (runComplete jobs).equalScores out hout j mem
  have score := scoreByAnswer eq
  have bound := hbest.2.2 a ha ae
  rwa [← score, he] at bound

/-- Every original eligible maximizer has exactly its original answer in
the result, and every returned answer comes from an original maximizer. -/
theorem resultExactlyMax (jobs : List Job) (j : Job) (mem : j ∈ jobs) (eligible : j.eligible) :
    (∃ out ∈ (run jobs).remaining, out.answer = j.answer) ↔ IsMax j jobs := by
  constructor
  · rintro ⟨out,hout,eq⟩
    refine ⟨mem,eligible,?_⟩
    intro a ha ae
    have h := returnedScoresMaximal jobs out hout a ha ae
    rwa [scoreByAnswer eq] at h
  · exact exactMaximizersRetained jobs j

theorem allZeroNoResult (jobs : List Job) (zero : ∀ j ∈ jobs, j.answer.den = 0) :
    (run jobs).remaining = [] := by
  cases h : (run jobs).remaining with
  | nil => rfl
  | cons out more =>
    have hm : out ∈ (run jobs).remaining := by rw [h]; exact List.mem_cons_self
    obtain ⟨orig,mem,eq⟩ := (runComplete jobs).origins out hm
    have he := ((runComplete jobs).exactRows out hm).1
    rw [eligibleByAnswer eq, orig.zero_ineligible (zero orig mem)] at he
    contradiction

end FiniteRefinement
