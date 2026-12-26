module

public import A303656lean.Coin
public import A303656lean.Lemma32

/-! A genuinely history-dependent second event, and two different schedule entries. -/

@[expose] public noncomputable section

namespace AC.Coin

open Finset Function

def δ : Bool → ℝ := fun k => if k then 1 / 2 else 1 / 4

theorem schedule : Schedule δ := by
  intro i
  cases i <;> norm_num [δ]

theorem half (k : Bool) (x : Point G) : alpha bad k x = 1 / 2 := by
  cases k
  · simp [alpha, avg, bad, G, bit]
  · cases h : x false <;> simp [alpha, avg, bad, G, bit, h, update_of_ne]

theorem exactCost :
    (∑ k, E bad δ (past k) (fun x => alpha bad k x ^ 2) / (4 * δ k * (1 - δ k))) =
      7 / 12 := by
  simp_rw [half, E_const adapted schedule]
  norm_num [Fintype.sum_bool, δ]

theorem realCost :
    mass bad δ (through false) (bad false) = 1 / 3 ∧
    mass bad δ (through true) (bad true) = 0 := by
  simp_rw [mass_eq adapted schedule, half, E_const adapted schedule]
  norm_num [δ, charge, max_def]

theorem twoCoins :
    Schedule δ ∧ Adapted bad ∧
    (∑ k, E bad δ (past k) (fun x => alpha bad k x ^ 2) / (4 * δ k * (1 - δ k))) = 7 / 12 ∧
    mass bad δ (through false) (bad false) = 1 / 3 ∧
    mass bad δ (through true) (bad true) = 0 ∧
    2 / 3 ≤ mass bad δ univ (uncovered bad) ∧
    (∃ x : Point G, ∀ k, ¬bad k x) ∧ (∃ x : Point G, bad false x ∧ bad true x) := by
  refine ⟨schedule, adapted, exactCost, realCost.1, realCost.2, ?_, ?_,
    ⟨fun _ => true, rfl, rfl⟩⟩
  · have hu := (lemma32 adapted schedule).2.1
    rw [Fintype.sum_bool, realCost.1, realCost.2] at hu
    exact le_trans (by norm_num) hu
  · apply exists_uncovered adapted schedule
    rw [exactCost]
    norm_num

theorem coinAtom :
    P bad δ (through false) (fun i => i) = 2 / 3 ∧
    P bad δ (through true) (fun i => i) = 2 / 3 ∧
    (∑ y : G true, P bad δ (through true) (update (fun i => i) true y)) = 2 / 3 ∧
    mass bad δ (through true) (fun x => ∀ i ∈ through true, x i = i) = 2 / 3 := by
  have h0 : past false = ∅ := by ext i; cases i <;> simp [past]
  have h1 : past true = through false := by ext i; cases i <;> decide
  have s0 := P_step adapted δ false (fun i => i) false
  have s1 := P_step adapted δ true (fun i => i) true
  have e0 : update (fun i => i) false false = (fun i => i) := update_eq_self _ _
  have e1 : update (fun i => i) true true = (fun i => i) := update_eq_self _ _
  rw [e0, h0, P_empty, half] at s0
  rw [e1, h1, half, s0] at s1
  rw [P_marginal adapted schedule, h1, prefix_atom adapted, s0, s1]
  norm_num [G, r, goodFactor, bad, δ]

end AC.Coin
