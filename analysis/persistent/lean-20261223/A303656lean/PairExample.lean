module

public import A303656lean.Panel

/-! A check with two disjoint matchings whose trace product has positive mean.
They occupy different fresh points over a common nontrivial lower quotient. -/

@[expose] public noncomputable section

namespace AC.Lines

open Grid Finset

abbrev M : Grid := ⟨15, 15, by decide, by decide⟩

def k : M.Ix := ⟨5, mem_primes.mpr ⟨by decide, by decide⟩⟩

def shift (i : Bool) : ℕ := if i then 3 else 0

def F (i : Bool) (z : M.Torus) : Prop := z.2 = z.1 + (shift i : ZMod 15)

theorem lines_match (i : Bool) : Matching (F i) := by
  constructor
  · exact fun _ _ _ h h' => h.trans h'.symm
  · exact fun _ _ _ h h' => add_right_cancel (h.symm.trans h')

theorem disjoint (z : M.Torus) : ¬(F false z ∧ F true z) := by
  rintro ⟨h₁,h₂⟩
  have h : ((shift false : ℕ) : ZMod 15) = (shift true : ℕ) := add_left_cancel (h₁.symm.trans h₂)
  exact (by decide : ¬((shift false : ℕ) : ZMod 15) = (shift true : ℕ)) h

theorem primes15 : M.primes = {3,5} := by
  rw [primes_eq]
  have he : Nat.primeFactors 15 = {3,5} := by
    rw [show 15 = 3 * 5 by rfl, Nat.primeFactors_mul (by decide) (by decide),
      (by decide : Nat.Prime 3).primeFactors, (by decide : Nat.Prime 5).primeFactors]
    decide
  change Nat.primeFactors 15 ∪ Nat.primeFactors 15 = _
  rw [union_self, he]

theorem top15 : M.top = 5 := by
  rw [top, primes15]
  decide

theorem fac15 : Nat.factorization 15 5 = 1 := by
  have e (i : ℕ) := (by decide : Nat.Prime 5).pow_dvd_iff_le_factorization (k := i) (by decide : 15 ≠ 0)
  have hl : 1 ≤ Nat.factorization 15 5 := (e 1).mp (by decide)
  have hu : ¬2 ≤ Nat.factorization 15 5 := mt (e 2).mpr (by decide)
  omega

theorem low15 : M.low 5 = ⟨3,3,by decide,by decide⟩ := by
  simp [low, fac15]

theorem primary15 : M.primary 5 = ⟨5,5,by decide,by decide⟩ := by
  simp [primary, fac15]

theorem price15 : M.C M 5 (1 / 15) (1 / 15) = 1 / 75 := by
  rw [C, shared, low15]
  norm_num [pairCap, M, common, size, quotientH, min_def]

theorem lower15 : M.lower 5 = {3} := by
  rw [lower, primes15]
  decide

theorem psi15 :
    Psi (fun _ : Bool => M) univ (fun _ => 1 / 2) (fun _ => 1 / 15) k.val = 8 / 75 := by
  change Psi _ _ _ _ 5 = _
  rw [Psi, psi]
  have hr : roundAt (fun _ : Bool => M) univ 5 = univ := by simp [roundAt, top15]
  rw [hr, Fintype.sum_bool, Fintype.sum_bool]
  have e1 : (univ : Finset Bool).erase true = {false} := by decide
  have e2 : (univ : Finset Bool).erase false = {true} := by decide
  rw [e1, e2, sum_singleton, sum_singleton, lower15, price15, primary15]
  norm_num [infl, H]

theorem count_pos (i : Bool) (h : (M.shared M 5).Fits M) :
    0 < hits h.proj (F i) 0 := by
  let z : M.Torus := ((0 : ℕ), shift i)
  have hz : F i z := by simp [F, z]
  have he : h.proj z = 0 := by
    dsimp [z]
    rw [proj_nat, Nat.cast_zero]
    have hc : (M.shared M 5).g ∣ shift i := by
      rw [shared, low15]
      cases i <;> decide
    exact Prod.ext rfl ((ZMod.natCast_eq_zero_iff ..).mpr hc)
  change 0 < (hitSet h.proj (F i) 0).card
  exact card_pos.mpr ⟨z, mem_hitSet.mpr ⟨he,hz⟩⟩

def tracePair : ℝ := avg (fun x => (fits_self M).tau k (F false) x *
    (fits_self M).tau k (F true) x)

theorem linesEquation :
    (∀ z, ¬(F false z ∧ F true z)) ∧ (M.shared M 5).size = 9 ∧
    0 < tracePair ∧ tracePair ≤ 1 / 75 := by
  have hd : (M.shared M 5).size = 9 := by rw [shared, low15]; decide
  refine ⟨disjoint, hd, ?_, ?_⟩
  · have eq := (pair_identity (fits_self M) (fits_self M) k (F false) (F true)).2
    unfold tracePair
    rw [eq]
    apply mul_pos
    · exact div_pos (Nat.cast_pos.mpr (M.shared M k.val).size_pos)
        (mul_pos (Nat.cast_pos.mpr M.size_pos) (Nat.cast_pos.mpr M.size_pos))
    · refine sum_pos' (fun _ _ => by positivity) ⟨0, mem_univ _, ?_⟩
      exact mul_pos (Nat.cast_pos.mpr (count_pos false _)) (Nat.cast_pos.mpr (count_pos true _))
  · have hw (i) : avg (fun z => bit (F i z)) ≤ 1 / 15 := by
      simpa [H] using grid_density (A := M) (lines_match i)
    have h := pair_le (fits_self M) (fits_self M) k (lines_match false) (lines_match true)
      (hw false) (hw true)
    exact h.trans_eq price15

def twoEvents := badSets M (fun _ : Bool => M) univ F

theorem linesMoment :
    (∀ i, Matching (F i)) ∧
    Psi (fun _ : Bool => M) univ (fun _ => 1 / 2) (fun _ => 1 / 15) k.val = 8 / 75 ∧
    E twoEvents (onGrid M (fun _ => 1 / 2)) (past k) (fun x => alpha twoEvents k x ^ 2) ≤
      8 / 75 := by
  refine ⟨lines_match, psi15, ?_⟩
  rw [← psi15]
  refine second_le_psi (F := F) ?_ (fun _ _ => fits_self M) (fun i _ => lines_match i) ?_ k
  · intro j
    norm_num [onGrid]
  · intro i _
    simpa [H] using grid_density (A := M) (lines_match i)

end AC.Lines
