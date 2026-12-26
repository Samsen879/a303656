module

public import A303656lean.Coin32
public import A303656lean.Inflation

/-! Equality in (4) on a proper subproduct after an additional dependent round. -/

@[expose] public noncomputable section

namespace AC.Coin

open Finset

def J : Finset Bool := {false}

def firstGood : Set (∀ j : J, G j) := {v | v ⟨false, by simp [J]⟩ ≠ true}

theorem coinInflation :
    J ⊂ (univ : Finset Bool) ∧
    uniformMass firstGood = 1 / 2 ∧ infl δ J = 4 / 3 ∧
    mass bad δ univ (fun x => (fun j : J => x j) ∈ firstGood) = 2 / 3 ∧
    mass bad δ univ (fun x => (fun j : J => x j) ∈ firstGood) ≤
      infl δ J * uniformMass firstGood := by
  have e (x : Point G) : bit ((fun j : J => x j) ∈ firstGood) = 1 - bit (bad false x) := by
    change bit (¬x false = true) = 1 - bit (bad false x)
    cases h : x false <;> simp [bad, h]
  refine ⟨by decide, ?_, ?_, ?_, density_inflation adapted schedule (subset_univ J) firstGood⟩
  · unfold uniformMass
    rw [← avg_projection (G := G) J (fun v => bit (v ∈ firstGood))]
    simp_rw [e]
    rw [avg_sub, avg_const, ← avg_resample (G := G) false (fun x => bit (bad false x))]
    change 1 - avg (fun x => alpha bad false x) = _
    simp_rw [half, avg_const]
    norm_num
  · norm_num [infl, J, δ]
  · unfold mass
    simp_rw [e]
    rw [E_sub, E_const adapted schedule]
    change 1 - mass bad δ univ (bad false) = _
    rw [final_mass adapted schedule, realCost.1]
    norm_num

end AC.Coin
