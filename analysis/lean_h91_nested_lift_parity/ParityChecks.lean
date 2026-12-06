import Padded823

namespace NestedParity.Checks

private def root2 : Class := ⟨0,2⟩
private def child2 : Class := ⟨0,8⟩
private def root0 : Class := ⟨0,7⟩
private def root5 : Class := ⟨2,7⟩
private def b2 : Branch := ⟨2,3,root2,[child2]⟩
private def b3 : Branch := ⟨3,3,root0,[]⟩
private def b5 : Branch := ⟨5,4,root5,[]⟩
private def b7 : Branch := ⟨7,4,root0,[]⟩
private def branches : List Branch := [b2,b3,b5,b7]
private def primes : List Nat := [2,3,5,7]
private def optimistic : List Int := [-2,-1,0,1,2]

/-- The two possible completions only differ on one terminal depth. -/
private def val (oddAtZero : Bool) (p : Nat) (x : Int) : Nat :=
  if p = 2 then
    if child2.contains x then 4 else if root2.contains x then 3 else 0
  else if p = 3 then
    if root0.contains x then (if oddAtZero then 3 else 4) else 0
  else if p = 5 then
    if root5.contains x then 4 else 0
  else if root0.contains x then 4 else 0

private theorem faithful (oddAtZero : Bool) : Faithful (val oddAtZero) primes branches := by
  intro b hb
  simp only [branches,List.mem_cons,List.not_mem_nil,or_false] at hb
  rcases hb with rfl | rfl | rfl | rfl
  · refine ⟨by decide, ?_, ?_, ?_⟩
    · intro x hx
      change root2.contains x at hx
      by_cases h : child2.contains x
      · simp [b2,val,h]
      · simp [b2,val,h,hx]
    · intro x hx
      change root2.contains x at hx
      by_cases h : child2.contains x
      · simp [b2,val,h]
      · simp [b2,val,h,hx]
    · intro x hx
      change child2.contains x at hx
      simp [b2,val,hx]
  · refine ⟨by decide,?_⟩
    intro x hx
    change root0.contains x at hx
    cases oddAtZero <;> simp [b3,val,hx]
  · refine ⟨by decide,?_⟩
    intro x hx
    change root5.contains x at hx
    simp [b5,val,hx]
  · refine ⟨by decide,?_⟩
    intro x hx
    change root0.contains x at hx
    simp [b7,val,hx]

private def seen (x : Int) (p : Nat) : Bool :=
  branches.any (fun b => decide (b.prime = p) && decide (b.root.contains x))

private theorem covered (oddAtZero : Bool) :
    CoversOdd optimistic (val oddAtZero) primes branches := by
  have hh : optimistic.all (fun x =>
      primes.all (fun p => !(val oddAtZero p x%2 == 1) || seen x p)) = true := by
    cases oddAtZero <;> decide +kernel
  intro x hx p hp hv
  have he := List.all_eq_true.mp (List.all_eq_true.mp hh x hx) p hp
  simp only [beq_iff_eq.mpr hv,Bool.not_true,Bool.false_or] at he
  obtain ⟨b,hb,hx⟩ := List.any_eq_true.mp he
  obtain ⟨he,hroot⟩ := Bool.and_eq_true_iff.mp hx
  exact ⟨b,hb,of_decide_eq_true he,of_decide_eq_true hroot⟩

theorem overlap_fixture :
    oddUnion optimistic branches = [-2,2] ∧ unresolvedUnion optimistic branches = [0,2] ∧
    unresolvedOnly optimistic branches = [0] ∧
    (branches.map (fun b => (optimistic.filter b.stuck).length)).sum = 4 := by
  decide +kernel

theorem both_bounds_sharp :
    (optimistic.filter (literal (val true) primes)).length = 2 ∧
    (optimistic.filter (literal (val false) primes)).length = 3 ∧
    ∀ choose, 2 ≤ (optimistic.filter (literal (val choose) primes)).length ∧
      (optimistic.filter (literal (val choose) primes)).length ≤ 3 := by
  refine ⟨by decide +kernel, by decide +kernel, ?_⟩
  intro choose
  have h := literal_count_bounds (faithful choose) (covered choose)
  rw [overlap_fixture.1, overlap_fixture.2.2.1] at h
  exact h

private theorem crossing {b : Branch} (h : b ∈ branches) :
    Nested b.root b.children ∧ ∃ c ∈ b.root::b.children, (2 : Int)-(-2) < c.period := by
  simp only [branches,List.mem_cons,List.not_mem_nil,or_false] at h
  rcases h with rfl | rfl | rfl | rfl
  · refine ⟨by decide +kernel, child2, ?_, by decide⟩
    exact List.mem_cons_of_mem root2 List.mem_cons_self
  · exact ⟨by decide +kernel, root0, List.mem_cons_self, by decide⟩
  · exact ⟨by decide +kernel, root5, List.mem_cons_self, by decide⟩
  · exact ⟨by decide +kernel, root0, List.mem_cons_self, by decide⟩

theorem fixture_union_budget : (unresolvedUnion optimistic branches).length ≤ branches.length :=
  unresolved_union_le_branches (by decide) (L := -2) (U := 2) (fun x hx => by
    simp only [optimistic,List.mem_cons,List.not_mem_nil,or_false] at hx
    rcases hx with rfl | rfl | rfl | rfl | rfl <;> unfold InWindow <;> decide) (fun _ h => crossing h)

/-- Period equal to the diameter does not exclude both inclusive endpoints. -/
theorem endpoint_and_bad_refinement :
    let c : Class := ⟨-4,8⟩
    c.contains (-4) ∧ c.contains 4 ∧ (4 : Int)-(-4) = c.period ∧
    ¬ Refines root2 ⟨1,8⟩ := by
  decide +kernel

end NestedParity.Checks

#print axioms NestedParity.refines_subset
#print axioms NestedParity.nested_period_pos
#print axioms NestedParity.monotone_to_terminal
#print axioms NestedParity.terminal_subset
#print axioms NestedParity.shell_exact
#print axioms NestedParity.verdict_correct
#print axioms NestedParity.unresolved_iff_terminal
#print axioms NestedParity.crossed_unresolved_unique
#print axioms NestedParity.literal_excludes_knownOdd
#print axioms NestedParity.failure_detected
#print axioms NestedParity.literal_count_bounds
#print axioms NestedParity.literal_count_after_filter
#print axioms NestedParity.exact_when_resolved
#print axioms NestedParity.unresolved_union_le_sum
#print axioms NestedParity.branch_unresolved_le_one
#print axioms NestedParity.unresolved_union_le_branches
#print axioms NestedParity.unresolved_only_le_branches
#print axioms NestedParity.literal_count_from_branch_budget
#print axioms NestedParity.Padded823.geometry
#print axioms NestedParity.Padded823.child_misses_padded
#print axioms NestedParity.Padded823.no_unresolved_in_padded
#print axioms NestedParity.Padded823.calibrated
#print axioms NestedParity.Padded823.archived_depth_three
#print axioms NestedParity.Checks.overlap_fixture
#print axioms NestedParity.Checks.both_bounds_sharp
#print axioms NestedParity.Checks.fixture_union_budget
#print axioms NestedParity.Checks.endpoint_and_bad_refinement
